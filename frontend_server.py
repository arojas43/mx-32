# frontend_server.py
# Servidor web para el frontend de mx-32

from flask import Flask, render_template, jsonify, request, send_from_directory
from flask_cors import CORS
import os
import json
import requests
from datetime import datetime

app = Flask(__name__)
CORS(app)

# Configuración
POCKETBASE_URL = "http://127.0.0.1:8090/api"
FRONTEND_PORT = 3001

@app.route('/')
def index():
    """Página principal del dashboard"""
    return render_template('index.html')

@app.route('/api/estados')
def get_estados():
    """API proxy para obtener estados"""
    try:
        response = requests.get(f"{POCKETBASE_URL}/collections/estados/records")
        response.raise_for_status()
        return jsonify(response.json())
    except Exception as e:
        print(f"Error en /api/estados: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/datos/<estado_id>')
def get_datos_estado(estado_id):
    """Obtener datos de un estado específico"""
    try:
        response = requests.get(f"{POCKETBASE_URL}/collections/api_data/records?filter=estado_id='{estado_id}'&perPage=200")
        response.raise_for_status()
        return jsonify(response.json())
    except Exception as e:
        print(f"Error en /api/datos/<estado_id>: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/record/<record_id>')
def get_record_by_id(record_id):
    """Obtener un registro específico por su ID"""
    try:
        response = requests.get(f"{POCKETBASE_URL}/collections/api_data/records/{record_id}")
        response.raise_for_status()
        return jsonify(response.json())
    except Exception as e:
        print(f"Error en /api/record/<record_id>: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/info/<estado_id>')
def get_info_estado(estado_id):
    """Obtener la información de texto descriptivo para un estado."""
    try:
        response = requests.get(f"{POCKETBASE_URL}/collections/estados_info/records?filter=estado='{estado_id}'")
        response.raise_for_status()
        return jsonify(response.json())
    except Exception as e:
        print(f"Error en /api/info/<estado_id>: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/buscar')
def buscar_datos():
    """Búsqueda de datos"""
    query = request.args.get('q', '')
    estado = request.args.get('estado', '')
    
    try:
        # Construir filtro
        filters = []
        if estado:
            filters.append(f"estado_id.clave='{estado}'")
        if query:
            filters.append(f"api_name~'{query}'")
        
        filter_str = ' && '.join(filters) if filters else ''
        
        response = requests.get(f"{POCKETBASE_URL}/collections/api_data/records?filter={filter_str}&perPage=50")
        response.raise_for_status()
        return jsonify(response.json())
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/estadisticas')
def get_estadisticas():
    """Obtener estadísticas generales"""
    try:
        # Obtener conteo de estados
        estados_response = requests.get(f"{POCKETBASE_URL}/collections/estados/records")
        estados_data = estados_response.json()
        
        # Obtener conteo de APIs
        apis_response = requests.get(f"{POCKETBASE_URL}/collections/api_data/records?perPage=1")
        apis_data = apis_response.json()
        
        return jsonify({
            'total_estados': len(estados_data['items']),
            'total_apis': apis_data['totalItems'],
            'ultima_actualizacion': datetime.now().isoformat()
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    print(f"🚀 Iniciando servidor frontend mx-32...")
    print(f"📱 Dashboard: http://192.168.1.20:{FRONTEND_PORT}")
    print(f"🔗 API Backend: {POCKETBASE_URL}")
    app.run(host='0.0.0.0', port=FRONTEND_PORT, debug=True)
