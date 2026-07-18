import pymysql
from config import Config

def get_db_connection():
    # === SCRIPT MATA-MATA (DEBUG LOGS) ===
    print("\n====== CEK VARIABEL YANG TERBACA ======")
    print(f"HOST     : {Config.TIDB_HOST}")
    print(f"USER     : {Config.TIDB_USER}")
    print(f"PASSWORD : {'TERISI (Aman)' if Config.TIDB_PASSWORD else 'KOSONG (None)'}")
    print(f"DATABASE : {Config.TIDB_DATABASE}")
    print("=======================================\n")
    
    return pymysql.connect(
        host=Config.TIDB_HOST,
        user=Config.TIDB_USER,
        password=Config.TIDB_PASSWORD,
        database=Config.TIDB_DATABASE,
        port=Config.TIDB_PORT,
        cursorclass=pymysql.cursors.DictCursor,
        ssl={} # Wajib untuk TiDB Cloud
    )