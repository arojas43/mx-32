# Servidor de Backend (PocketBase)

Esta carpeta contiene todo lo necesario para el funcionamiento del backend, que utiliza [PocketBase](https://pocketbase.io/) como base de datos y sistema de autenticación.

## Contenido

- `pocketbase`: El ejecutable de PocketBase.
- `pb_data/`: Contiene la base de datos SQLite y otros datos de la aplicación.
- `pb_migrations/`: Contiene las migraciones de la base de datos.
- `pb_public/`: Archivos públicos servidos por PocketBase.
- `frontend_server.py`: Servidor en Python que interactúa con PocketBase.
- `setup_collections.sh`: Script para configurar las colecciones en PocketBase.
- `populate_states.sh`: Script para poblar la base de datos con estados de México.

## Cómo iniciar el servidor

1.  **Dar permisos de ejecución al binario de PocketBase:**
    ```bash
    chmod +x pocketbase
    ```

2.  **Iniciar el servidor de PocketBase:**
    ```bash
    ./pocketbase serve
    ```
    Esto iniciará el servidor en `http://127.0.0.1:8090`.

3.  **Configurar las colecciones (solo la primera vez):**
    Abre otra terminal y ejecuta:
    ```bash
    ./setup_collections.sh
    ```

4.  **Poblar la base de datos (solo la primera vez):**
    ```bash
    ./populate_states.sh
    ```

## Servidor de Python

Adicionalmente, hay un servidor de Python que se comunica con PocketBase. Para iniciarlo:

1.  **Instala las dependencias (si no lo has hecho):**
    ```bash
    pip install -r requirements.txt
    ```

2.  **Inicia el servidor:**
    ```bash
    python3 frontend_server.py
    ```
