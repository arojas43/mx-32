# cache_manager.py
# Sistema de cache inteligente para consultas frecuentes

import json
import time
from datetime import datetime, timedelta
from .pb_client import PB_CLIENT, authenticate_admin

class CacheManager:
    def __init__(self):
        self.cache = {}
        self.cache_duration = 3600  # 1 hora en segundos
        
    def get_cached_data(self, key):
        """Obtener datos del cache si están vigentes"""
        if key in self.cache:
            data, timestamp = self.cache[key]
            if time.time() - timestamp < self.cache_duration:
                return data
            else:
                # Cache expirado, eliminar
                del self.cache[key]
        return None
    
    def set_cached_data(self, key, data):
        """Guardar datos en cache"""
        self.cache[key] = (data, time.time())
    
    def get_estados_data(self, force_refresh=False):
        """Obtener datos de estados con cache"""
        cache_key = "estados_list"
        
        if not force_refresh:
            cached = self.get_cached_data(cache_key)
            if cached:
                return cached
        
        # Obtener datos frescos de la BD
        try:
            records = PB_CLIENT.collection('estados').get_list()
            data = {
                'estados': [{'id': r.id, 'clave': r.clave, 'nombre': r.nombre, 'id_api': r.id_api} for r in records.items],
                'last_updated': datetime.now().isoformat(),
                'total': len(records.items)
            }
            self.set_cached_data(cache_key, data)
            return data
        except Exception as e:
            print(f"Error obteniendo estados: {e}")
            return None
    
    def get_api_data_by_estado(self, estado_clave, force_refresh=False):
        """Obtener datos de APIs por estado con cache"""
        cache_key = f"api_data_{estado_clave}"
        
        if not force_refresh:
            cached = self.get_cached_data(cache_key)
            if cached:
                return cached
        
        try:
            # Obtener ID del estado
            estado_records = PB_CLIENT.collection('estados').get_list(
                query_params={'filter': f'clave = "{estado_clave}"'}
            )
            
            if not estado_records.items:
                return None
                
            estado_id = estado_records.items[0].id
            
            # Obtener datos de APIs para este estado
            api_records = PB_CLIENT.collection('api_data').get_list(
                query_params={'filter': f'estado_id = "{estado_id}"'}
            )
            
            data = {
                'estado': estado_clave,
                'apis': [{'api_name': r.api_name, 'status': r.status, 'last_updated': r.last_updated} for r in api_records.items],
                'total_apis': len(api_records.items),
                'last_updated': datetime.now().isoformat()
            }
            
            self.set_cached_data(cache_key, data)
            return data
            
        except Exception as e:
            print(f"Error obteniendo datos de {estado_clave}: {e}")
            return None
    
    def clear_cache(self):
        """Limpiar todo el cache"""
        self.cache.clear()
        print("Cache limpiado")
    
    def get_cache_stats(self):
        """Obtener estadísticas del cache"""
        active_entries = 0
        expired_entries = 0
        current_time = time.time()
        
        for key, (data, timestamp) in self.cache.items():
            if current_time - timestamp < self.cache_duration:
                active_entries += 1
            else:
                expired_entries += 1
        
        return {
            'total_entries': len(self.cache),
            'active_entries': active_entries,
            'expired_entries': expired_entries,
            'cache_duration': self.cache_duration
        }

# Instancia global del cache manager
cache_manager = CacheManager()
