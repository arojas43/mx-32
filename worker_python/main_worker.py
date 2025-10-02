# worker_python/main_worker.py
from modules.extractor import fetch_and_process_data

if __name__ == "__main__":
    print("Iniciando Worker ETL para mx-32...")
    fetch_and_process_data()
