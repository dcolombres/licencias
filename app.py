import os
import sqlite3
from flask import Flask, jsonify, render_template, request
import requests
from datetime import datetime, timedelta, date
import webview

app = Flask(__name__)

# --- Configuración de la Base de Datos ---
DATABASE = 'schedules.db'

def get_db_connection():
    """Crea una conexión a la base de datos."""
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """Inicializa la base de datos, crea la tabla y migra datos si es necesario."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='schedules'")
    table_exists = cursor.fetchone()

    if not table_exists:
        print("Creando la tabla 'schedules' por primera vez.")
        conn.execute('CREATE TABLE schedules ('
                     'id INTEGER PRIMARY KEY AUTOINCREMENT,'
                     'person_name TEXT NOT NULL,'
                     'schedule_type TEXT NOT NULL,'
                     'day_of_week INTEGER NOT NULL,'
                     'UNIQUE(person_name, schedule_type, day_of_week))')

        # Migrar datos antiguos si la tabla se acaba de crear
        print("Migrando datos del horario de Home Office inicial a la base de datos...")
        OLD_HOME_OFFICE_SCHEDULE = [
            {"name": "Agustina Otero", "days": [0, 2, 3, 4]}, {"name": "Branco Castia", "days": [4]},
            {"name": "Carolina Frutos", "days": [1]}, {"name": "Esteban Garbers", "days": [0, 1, 2, 3, 4]},
            {"name": "Guillermo Barret", "days": [0, 2, 3, 4]}, {"name": "Gustavo Recalde", "days": [0, 1, 3, 4]},
            {"name": "Hernan Cumbraos", "days": [0, 1, 2, 3, 4]}, {"name": "Juan Maqui", "days": [1]},
            {"name": "Juan Pablo Alarcon", "days": [0, 1, 2, 3, 4]}, {"name": "Martín Dell'Oro", "days": [0, 1, 2, 3, 4]},
            {"name": "Martin Muñoz", "days": [0, 1, 2, 3, 4]}, {"name": "Mauro Matteo", "days": [2]},
            {"name": "Maximiliano Villanueva", "days": [4]}, {"name": "Moira Morel Penco", "days": [3]},
            {"name": "Sebastian Zylberberg", "days": [0, 1, 2, 3, 4]}, {"name": "Viviana Tosorino", "days": [0]},
            {"name": "Andres Ruffolo", "days": [0]}, {"name": "Cristina Della Savia", "days": [1]},
            {"name": "Denise Friedenbach", "days": [1]}, {"name": "Diego Otero", "days": [0, 2, 3, 4]},
            {"name": "Guido Farbiarz", "days": [2]}, {"name": "Guillermo Ochoa", "days": [2]},
            {"name": "Gustavo Carrena", "days": [4]}, {"name": "Juan Ignacio Floridia", "days": [3, 4]},
            {"name": "Juan José Duran", "days": [3]}, {"name": "Karen Guardia", "days": [4]},
            {"name": "Lucas M Duran", "days": [4]}, {"name": "Mariano Medina", "days": [3]},
            {"name": "Martin Feijoo", "days": [3]}, {"name": "Misael Vita", "days": [0, 1, 2, 3, 4]},
            {"name": "Natalia Herrera", "days": [0, 3]}, {"name": "Natalia Holzer", "days": [2]},
            {"name": "Pablo Ovejero", "days": [0]}, {"name": "Pedro Tofful", "days": [0]},
            {"name": "Sebastian Garbi", "days": [2]}, {"name": "José Santorsola", "days": [4]},
        ]
        for person in OLD_HOME_OFFICE_SCHEDULE:
            for day in person["days"]:
                conn.execute('INSERT INTO schedules (person_name, schedule_type, day_of_week) VALUES (?, ?, ?)',
                             (person['name'], 'HO', day))
        conn.commit()
        print("Migración completada.")
    conn.close()


# --- Configuración de Redmine y Colores ---
REDMINE_URL = "https://redmine.produccion.gob.ar"
REDMINE_API_KEY = "d22a283e6444c1d5b1e09a4b9061c08fc6c21d06"
PROJECT_ID = "vacaciones-licencias"
ISSUES_LIMIT = 500

ACTIVE_COLOR = "#28a745"
ENDED_COLOR = "#6c757d"
NOT_STARTED_COLOR = "#007bff"
HOME_OFFICE_COLOR = "#8A2BE2"
PR_COLOR = "#E91E63"


# --- Rutas Principales de la Aplicación ---

@app.route('/')
def index():
    """Renderiza la página principal con el calendario."""
    return render_template('index.html')

@app.route('/edit')
def edit_page():
    """Renderiza la nueva página de edición."""
    return render_template('edit.html')


# --- API Endpoints ---

@app.route('/api/licencias')
def get_licencias():
    """Endpoint para obtener licencias de Redmine y horarios fijos de la DB."""
    print("\n--- Iniciando petición a /api/licencias ---")
    headers = {'X-Redmine-API-Key': REDMINE_API_KEY}
    params = {'project_id': PROJECT_ID, 'status_id': '*', 'limit': ISSUES_LIMIT}

    try:
        response = requests.get(f"{REDMINE_URL}/issues.json", headers=headers, params=params, timeout=20)
        response.raise_for_status()
        issues = response.json().get('issues', [])
        print(f"DEBUG: Se encontraron {len(issues)} issues en Redmine.")
    except requests.exceptions.RequestException as e:
        print(f"ERROR: No se pudo conectar con Redmine: {e}")
        return jsonify({"error": "No se pudo conectar con Redmine"}), 500

    events = []
    today = date.today()

    # 1. Procesar licencias desde Redmine
    for issue in issues:
        if not issue.get('start_date'): continue
        start_date_dt = datetime.strptime(issue['start_date'], '%Y-%m-%d').date()
        end_date = issue.get('due_date')
        end_date_dt = datetime.strptime(end_date, '%Y-%m-%d').date() if end_date else start_date_dt

        if end_date_dt < today: continue

        end_date_str = (end_date_dt + timedelta(days=1)).strftime('%Y-%m-%d') if end_date else issue.get('start_date')
        
        subject = issue.get('subject', 'Sin Título')
        event_color = ENDED_COLOR
        if subject.upper().startswith('HO'): event_color = HOME_OFFICE_COLOR
        elif subject.upper().startswith('PR'): event_color = PR_COLOR
        elif start_date_dt > today: event_color = NOT_STARTED_COLOR
        elif end_date_dt >= today: event_color = ACTIVE_COLOR
        
        events.append({
            'title': subject, 'start': issue.get('start_date'), 'end': end_date_str, 'color': event_color,
            'extendedProps': {
                'issue_id': issue.get('id'), 'issue_url': f"{REDMINE_URL}/issues/{issue.get('id')}",
                'assignee': issue.get('assigned_to', {}).get('name', 'No asignado'),
                'status': issue.get('status', {}).get('name', 'Sin estado'),
                'description': issue.get('description', '')
            }
        })
    
    print(f"DEBUG: Se procesaron {len(events)} eventos válidos desde Redmine (no terminados).")

    # 2. Generar eventos fijos (HO y PR) desde la base de datos
    conn = get_db_connection()
    schedules_from_db = conn.execute('SELECT * FROM schedules').fetchall()
    conn.close()
    print(f"DEBUG: Se encontraron {len(schedules_from_db)} registros de horarios fijos en la base de datos.")

    schedules = {'HO': {}, 'PR': {}}
    for row in schedules_from_db:
        stype, name, day = row['schedule_type'], row['person_name'], row['day_of_week']
        if name not in schedules[stype]: schedules[stype][name] = []
        schedules[stype][name].append(day)

    start_range, end_range = today - timedelta(days=182), today + timedelta(days=365)
    current_day = start_range
    while current_day <= end_range:
        weekday = current_day.weekday()
        
        # Consolidar HO
        ho_names = sorted([name for name, days in schedules['HO'].items() if weekday in days])
        if ho_names:
            events.append({
                'title': 'Home Office', 'start': current_day.strftime('%Y-%m-%d'), 'color': HOME_OFFICE_COLOR, 'allDay': True,
                'extendedProps': {'description': ' - '.join(ho_names), 'people': ho_names, 'source': 'DB Schedule'}
            })

        # Consolidar PR
        pr_names = sorted([name for name, days in schedules['PR'].items() if weekday in days])
        if pr_names:
            events.append({
                'title': 'PR', 'start': current_day.strftime('%Y-%m-%d'), 'color': PR_COLOR, 'allDay': True,
                'extendedProps': {'description': ' - '.join(pr_names), 'people': pr_names, 'source': 'DB Schedule'}
            })
            
        current_day += timedelta(days=1)
    
    print(f"DEBUG: Total de eventos a devolver (Redmine + Fijos): {len(events)}")
    
    # 3. Ordenar todos los eventos
    return jsonify(sorted(events, key=lambda e: e['start'], reverse=True))


@app.route('/api/schedules', methods=['GET'])
def get_schedules():
    """Obtiene todos los horarios fijos de la base de datos."""
    conn = get_db_connection()
    schedules_from_db = conn.execute('SELECT person_name, schedule_type, day_of_week FROM schedules ORDER BY person_name').fetchall()
    conn.close()
    
    # Formatear para que sea fácil de usar en el frontend
    result = {'HO': {}, 'PR': {}}
    all_people = sorted(list(set(row['person_name'] for row in schedules_from_db)))
    
    # Inicializar para tener a todas las personas en ambas listas
    for person in all_people:
        result['HO'][person] = []
        result['PR'][person] = []

    for row in schedules_from_db:
        result[row['schedule_type']][row['person_name']].append(row['day_of_week'])
        
    return jsonify(result)


@app.route('/api/schedules', methods=['POST'])
def update_schedules():
    """Actualiza los horarios en la base de datos con los datos del frontend."""
    data = request.get_json()
    if not data:
        return jsonify({"error": "Invalid data"}), 400

    conn = get_db_connection()
    cursor = conn.cursor()
    
    try:
        # Usar una transacción para asegurar la integridad de los datos
        cursor.execute("BEGIN")
        cursor.execute("DELETE FROM schedules") # Borrar todos los horarios antiguos
        
        insert_data = []
        for schedule_type, people in data.items():
            if schedule_type not in ['HO', 'PR']: continue
            for person_name, days in people.items():
                for day in days:
                    insert_data.append((person_name, schedule_type, int(day)))
        
        cursor.executemany("INSERT INTO schedules (person_name, schedule_type, day_of_week) VALUES (?, ?, ?)", insert_data)
        
        cursor.execute("COMMIT")
    except Exception as e:
        cursor.execute("ROLLBACK")
        print(f"Error al actualizar horarios: {e}")
        return jsonify({"error": "Error al guardar en la base de datos"}), 500
    finally:
        conn.close()
        
    return jsonify({"success": True, "message": "Horarios actualizados correctamente."})


# Inicializar la base de datos una vez al cargar el módulo de la aplicación.
# Esto asegura que la tabla exista antes de que se reciba cualquier petición.
init_db()


if __name__ == '__main__':
    # PyWebView se encarga de iniciar el servidor Flask y mostrarlo en una ventana.
    webview.create_window(
        'Calendario de Licencias',
        app,
        width=1280,
        height=800,
        resizable=True,
        fullscreen=False,
        min_size=(1024, 768)
    )
    webview.start(debug=False) # debug=True habilita el inspector web