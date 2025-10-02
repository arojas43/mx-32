# populate_states.py
from modules.pb_client import authenticate_admin, get_state_id_by_clave, save_data
from api_config import STATE_IDS

def populate_all_states():
    """
    Populates the 'estados' collection in PocketBase with all states from api_config.py
    """
    print("🚀 Iniciando la población de estados en PocketBase...")

    if not authenticate_admin():
        print("❌ No se pudo autenticar. Abortando proceso.")
        return

    for estado_clave, estado_id_api in STATE_IDS.items():
        print(f"🔄 Procesando estado: {estado_clave}")

        # Verificar si el estado ya existe
        existing_state_id = get_state_id_by_clave(estado_clave)
        if existing_state_id:
            print(f"✅ El estado '{estado_clave}' ya existe. Saltando.")
            continue

        # Crear el estado si no existe
        estado_data = {
            "clave": estado_clave,
            "nombre": estado_clave.replace("_", " ").title(),
            "id_api": int(estado_id_api)
        }
        if save_data("estados", estado_data):
            print(f"🎉 Estado '{estado_clave}' creado exitosamente.")
        else:
            print(f"❌ Error al crear el estado '{estado_clave}'.")

    print("\n✨ Población de estados completada!")

if __name__ == "__main__":
    populate_all_states()
