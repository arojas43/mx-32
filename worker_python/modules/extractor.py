# modules/extractor.py
import requests
import json
from datetime import datetime
from .pb_client import PB_CLIENT, authenticate_admin, get_state_id_by_clave, save_data, get_existing_record
from api_config import STATE_IDS, API_MAP

def fetch_and_process_data():
    """
    Función principal del Worker ETL para procesar datos de México
    
    Esta función:
    1. Se autentica en PocketBase
    2. Itera sobre todos los estados de México
    3. Para cada estado, procesa todas las APIs configuradas
    4. Guarda los datos en PocketBase
    """
    print("🚀 Iniciando proceso ETL para mx-32...")
    
    # Autenticar como administrador
    if not authenticate_admin():
        print("❌ No se pudo autenticar. Abortando proceso.")
        return
    
    # Procesar cada estado
    for estado_clave, estado_id in STATE_IDS.items():
        print(f"\n📍 Procesando estado: {estado_clave} (ID: {estado_id})")
        
        # Verificar que el estado existe en PocketBase
        pb_state_id = get_state_id_by_clave(estado_clave)
        if not pb_state_id:
            print(f"⚠️ Saltando estado {estado_clave} - no encontrado en PocketBase")
            continue
        
        # Procesar cada API para este estado
        for api_name, api_url in API_MAP.items():
            print(f"  🔄 Procesando API: {api_name}")
            
            try:
                # Construir URL con el state_id
                formatted_url = api_url.format(state_id=estado_id)
                
                # Hacer petición a la API
                response = requests.get(formatted_url, timeout=30)
                response.raise_for_status()
                
                # Parsear respuesta
                parsed_data = _parse_datamexico_response(response.json())
                
                # Preparar datos para guardar
                data_to_save = {
                    'estado_id': pb_state_id,
                    'api_name': api_name,
                    'api_url': formatted_url,
                    'raw_data': json.dumps(parsed_data),
                    'processed_data': parsed_data,  # Datos procesados
                    'last_updated': datetime.now().isoformat(),
                    'status': 'success'
                }
                
                # Verificar si ya existe un registro para esta combinación
                existing_record = get_existing_record(
                    'api_data', 
                    f'api_name = "{api_name}" && estado_id = "{pb_state_id}"'
                )
                
                if existing_record:
                    # Actualizar registro existente
                    from .pb_client import update_data
                    update_data('api_data', existing_record.id, data_to_save)
                    print(f"    ✅ Actualizado: {api_name}")
                else:
                    # Crear nuevo registro
                    save_data('api_data', data_to_save)
                    print(f"    ✅ Guardado: {api_name}")
                
            except requests.exceptions.RequestException as e:
                print(f"    ❌ Error en petición HTTP para {api_name}: {e}")
                # Guardar registro de error
                error_data = {
                    'estado_id': pb_state_id,
                    'api_name': api_name,
                    'api_url': formatted_url if 'formatted_url' in locals() else api_url,
                    'raw_data': None,
                    'processed_data': None,
                    'last_updated': datetime.now().isoformat(),
                    'status': 'error',
                    'error_message': str(e)
                }
                save_data('api_data', error_data)
                
            except Exception as e:
                print(f"    ❌ Error inesperado para {api_name}: {e}")
                # Guardar registro de error
                error_data = {
                    'estado_id': pb_state_id,
                    'api_name': api_name,
                    'api_url': formatted_url if 'formatted_url' in locals() else api_url,
                    'raw_data': None,
                    'processed_data': None,
                    'last_updated': datetime.now().isoformat(),
                    'status': 'error',
                    'error_message': str(e)
                }
                save_data('api_data', error_data)
    
    print("\n🎉 Proceso ETL completado!")

def _parse_datamexico_response(response_data):
    """
    Parsear la respuesta de la API de DataMéxico
    
    Args:
        response_data (dict): Respuesta JSON de la API
    
    Returns:
        dict: Datos procesados y estructurados
    """
    try:
        # Verificar si la respuesta tiene la estructura esperada
        if not isinstance(response_data, dict):
            return {"error": "Respuesta no es un objeto JSON válido", "raw_data": response_data}
        
        # Extraer datos principales
        result = {
            "success": True,
            "data": response_data.get("data", []),
            "total_records": len(response_data.get("data", [])),
            "metadata": {
                "source": "DataMéxico API",
                "parsed_at": datetime.now().isoformat(),
                "original_keys": list(response_data.keys())
            }
        }
        
        # Si hay datos, agregar información adicional
        if result["data"]:
            # Obtener muestra de los primeros registros para análisis
            sample_data = result["data"][:5] if len(result["data"]) > 5 else result["data"]
            result["sample_data"] = sample_data
            
            # Intentar identificar columnas/claves principales
            if sample_data and isinstance(sample_data[0], dict):
                result["columns"] = list(sample_data[0].keys())
                result["data_types"] = {
                    col: type(val).__name__ 
                    for col, val in sample_data[0].items()
                }
        
        # Devolver valor placeholder para prueba (como solicitado)
        result["placeholder_test_value"] = 1
        
        return result
        
    except Exception as e:
        return {
            "success": False,
            "error": f"Error al parsear respuesta: {str(e)}",
            "raw_data": response_data,
            "placeholder_test_value": 1
        }

def test_single_api(estado_clave, api_name):
    """
    Función de prueba para probar una API específica
    
    Args:
        estado_clave (str): Clave del estado a probar
        api_name (str): Nombre de la API a probar
    """
    print(f"🧪 Probando API: {api_name} para estado: {estado_clave}")
    
    # Autenticar
    if not authenticate_admin():
        return
    
    # Obtener ID del estado
    estado_id = STATE_IDS.get(estado_clave)
    if not estado_id:
        print(f"❌ Estado {estado_clave} no encontrado en configuración")
        return
    
    # Obtener URL de la API
    api_url = API_MAP.get(api_name)
    if not api_url:
        print(f"❌ API {api_name} no encontrada en configuración")
        return
    
    try:
        # Construir URL
        formatted_url = api_url.format(state_id=estado_id)
        print(f"📍 URL: {formatted_url}")
        
        # Hacer petición
        response = requests.get(formatted_url, timeout=30)
        response.raise_for_status()
        
        # Parsear respuesta
        parsed_data = _parse_datamexico_response(response.json())
        print(f"✅ Respuesta parseada exitosamente")
        print(f"📊 Total de registros: {parsed_data.get('total_records', 0)}")
        
        return parsed_data
        
    except Exception as e:
        print(f"❌ Error en prueba: {e}")
        return None
