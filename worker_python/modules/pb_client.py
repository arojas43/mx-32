# modules/pb_client.py
import os
from dotenv import load_dotenv
from pocketbase import PocketBase

# Cargar variables de entorno
load_dotenv('/home/nichi/Descargas/mx-32/worker_python/.env_worker')

# Configuración de PocketBase
POCKETBASE_URL = os.getenv("POCKETBASE_URL", "http://127.0.0.1:8090")
PB_ADMIN_EMAIL = os.getenv("PB_ADMIN_EMAIL", "rojasalexander10@gmail.com")
PB_ADMIN_PASSWORD = os.getenv("PB_ADMIN_PASSWORD", "Mx32sysuwu")

# Inicializar cliente de PocketBase
PB_CLIENT = PocketBase(POCKETBASE_URL)

def authenticate_admin():
    """Autenticar como administrador en PocketBase"""
    try:
        # Intentar autenticarse como administrador
        PB_CLIENT.admins.auth_with_password(PB_ADMIN_EMAIL, PB_ADMIN_PASSWORD)
        print(f"✅ Autenticado como administrador: {PB_ADMIN_EMAIL}")
        return True
    except Exception as e:
        print(f"❌ Error al autenticar administrador: {e}")
        return False

def get_state_id_by_clave(clave):
    """
    Obtener el ID de estado por clave desde la colección 'estados'
    
    Args:
        clave (str): Clave del estado (ej: 'jalisco', 'guanajuato')
    
    Returns:
        str: ID del estado o None si no se encuentra
    """
    try:
        # Buscar estado por clave
        records = PB_CLIENT.collection('estados').get_list(
            query_params={
                'filter': f'clave = "{clave}"',
                'fields': 'id'
            }
        )
        
        if records.items:
            state_id = records.items[0].id
            print(f"📍 Estado encontrado: {clave} -> {state_id}")
            return state_id
        else:
            print(f"⚠️ Estado no encontrado: {clave}")
            return None
            
    except Exception as e:
        print(f"❌ Error al buscar estado {clave}: {e}")
        return None

def save_data(collection_name, data):
    """
    Guardar datos en una colección de PocketBase
    
    Args:
        collection_name (str): Nombre de la colección
        data (dict): Datos a guardar
    
    Returns:
        bool: True si se guardó correctamente, False en caso contrario
    """
    try:
        # Crear registro en la colección
        record = PB_CLIENT.collection(collection_name).create(data)
        print(f"✅ Datos guardados en {collection_name}: {record.id}")
        return True
        
    except Exception as e:
        print(f"❌ Error al guardar en {collection_name}: {e}")
        return False

def update_data(collection_name, record_id, data):
    """
    Actualizar datos existentes en una colección de PocketBase
    
    Args:
        collection_name (str): Nombre de la colección
        record_id (str): ID del registro a actualizar
        data (dict): Datos a actualizar
    
    Returns:
        bool: True si se actualizó correctamente, False en caso contrario
    """
    try:
        # Actualizar registro existente
        record = PB_CLIENT.collection(collection_name).update(record_id, data)
        print(f"✅ Datos actualizados en {collection_name}: {record_id}")
        return True
        
    except Exception as e:
        print(f"❌ Error al actualizar en {collection_name}: {e}")
        return False

def get_existing_record(collection_name, filter_condition):
    """
    Buscar un registro existente en una colección
    
    Args:
        collection_name (str): Nombre de la colección
        filter_condition (str): Condición de filtro (ej: 'api_name = "comercio_internacional"')
    
    Returns:
        dict: Registro encontrado o None
    """
    try:
        records = PB_CLIENT.collection(collection_name).get_list(
            query_params={
                'filter': filter_condition,
                'limit': 1
            }
        )
        
        if records.items:
            return records.items[0]
        return None
        
    except Exception as e:
        print(f"❌ Error al buscar registro en {collection_name}: {e}")
        return None

def check_collection_exists(collection_name):
    """
    Verificar si una colección existe en PocketBase
    
    Args:
        collection_name (str): Nombre de la colección
    
    Returns:
        bool: True si existe, False en caso contrario
    """
    try:
        # Intentar obtener información de la colección
        PB_CLIENT.collection(collection_name).get_list(query_params={'limit': 1})
        return True
    except Exception as e:
        print(f"⚠️ Colección {collection_name} no existe: {e}")
        return False
