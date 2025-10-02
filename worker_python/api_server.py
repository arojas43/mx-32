# api_server.py
# Servidor API optimizado para consultas externas

from flask import Flask, jsonify, request
from flask_cors import CORS
from .cache_manager import cache_manager
from .pb_client import authenticate_admin
import os

app = Flask(__name__)
CORS(app)  # Permitir CORS para acceso desde cualquier dominio

@app.route('/api/health', methods=['GET'])
def health_check():
    """Verificar estado del sistema"""
    return jsonify({
        'status': 'healthy',
        'service': 'mx-32 API Server',
        'timestamp': cache_manager.get_cache_stats()
    })

@app.route('/api/estados', methods=['GET'])
def get_estados():
    """Obtener lista de estados disponibles"""
    force_refresh = request.args.get('refresh', 'false').lower() == 'true'
    data = cache_manager.get_estados_data(force_refresh=force_refresh)
    
    if data:
        return jsonify(data)
    else:
        return jsonify({'error': 'No se pudieron obtener los estados'}), 500

@app.route('/api/estados/<estado_clave>', methods=['GET'])
def get_estado_data(estado_clave):
    """Obtener datos de un estado específico"""
    force_refresh = request.args.get('refresh', 'false').lower() == 'true'
    data = cache_manager.get_api_data_by_estado(estado_clave, force_refresh=force_refresh)
    
    if data:
        return jsonify(data)
    else:
        return jsonify({'error': f'Estado {estado_clave} no encontrado'}), 404

@app.route('/api/apis/<api_name>', methods=['GET'])
def get_api_data(api_name):
    """Obtener datos de una API específica en todos los estados"""
    try:
        from .pb_client import PB_CLIENT
        
        # Obtener todos los registros de esta API
        records = PB_CLIENT.collection('api_data').get_list(
            query_params={'filter': f'api_name = "{api_name}"'}
        )
        
        data = {
            'api_name': api_name,
            'estados': [],
            'total_estados': len(records.items),
            'last_updated': cache_manager.get_cache_stats()
        }
        
        for record in records.items:
            # Obtener nombre del estado
            estado_record = PB_CLIENT.collection('estados').get_one(record.estado_id)
            data['estados'].append({
                'estado': estado_record.clave,
                'estado_nombre': estado_record.nombre,
                'status': record.status,
                'last_updated': record.last_updated,
                'data_available': record.processed_data is not None
            })
        
        return jsonify(data)
        
    except Exception as e:
        return jsonify({'error': f'Error obteniendo datos de {api_name}: {str(e)}'}), 500

@app.route('/api/cache/stats', methods=['GET'])
def get_cache_stats():
    """Obtener estadísticas del cache"""
    return jsonify(cache_manager.get_cache_stats())

@app.route('/api/cache/clear', methods=['POST'])
def clear_cache():
    """Limpiar cache (requiere autenticación)"""
    # Verificar autenticación simple
    auth_header = request.headers.get('Authorization')
    if auth_header != 'Bearer mx32-admin-token':
        return jsonify({'error': 'No autorizado'}), 401
    
    cache_manager.clear_cache()
    return jsonify({'message': 'Cache limpiado exitosamente'})

@app.route('/api/search', methods=['GET'])
def search_data():
    """Búsqueda general en los datos"""
    query = request.args.get('q', '')
    estado = request.args.get('estado', '')
    api_type = request.args.get('tipo', '')
    
    if not query:
        return jsonify({'error': 'Parámetro de búsqueda requerido'}), 400
    
    try:
        from .pb_client import PB_CLIENT
        
        # Construir filtro
        filters = []
        if estado:
            filters.append(f'estado_id.clave = "{estado}"')
        if api_type:
            filters.append(f'api_name ~ "{api_type}"')
        
        filter_str = ' && '.join(filters) if filters else ''
        
        # Buscar en los datos
        records = PB_CLIENT.collection('api_data').get_list(
            query_params={'filter': filter_str, 'perPage': 50}
        )
        
        results = []
        for record in records.items:
            if query.lower() in record.api_name.lower():
                estado_record = PB_CLIENT.collection('estados').get_one(record.estado_id)
                results.append({
                    'api_name': record.api_name,
                    'estado': estado_record.clave,
                    'estado_nombre': estado_record.nombre,
                    'status': record.status,
                    'last_updated': record.last_updated
                })
        
        return jsonify({
            'query': query,
            'results': results,
            'total': len(results)
        })
        
    except Exception as e:
        return jsonify({'error': f'Error en búsqueda: {str(e)}'}), 500

if __name__ == '__main__':
    # Configurar para acceso externo
    app.run(host='0.0.0.0', port=5000, debug=False)
