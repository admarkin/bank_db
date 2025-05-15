import os
import psycopg2

DB_CONFIG = {
    "dbname": "postgres",
    "user": "alex",
    "password": "0404",
    "host": "localhost",
    "port": "5432",
    "options": "-c search_path=public"
}

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DDL_DIR  = os.path.join(BASE_DIR, "../scripts", "ddl")
DML_DIR  = os.path.join(BASE_DIR, "../scripts", "dml")

DDL_ORDER = [
    "drop_all.sql",
    "schema_ddl.sql",
    "employee.sql",
    "client_ddl.sql",
    "account_ddl.sql",
    "cards_ddl.sql",
    "deposit_ddl.sql",
    "loan_ddl.sql",
    "transaction_ddl.sql",
    "account_history.sql"
]

DML_ORDER = [
    "inserts_employee.sql",
    "inserts_client.sql",
    "inserts_account.sql",
    "inserts_history.sql",
    "inserts_card.sql",
    "inserts_deposit.sql",
    "inserts_loan.sql",
    "inserts_transaction.sql"
]

def execute_sql_file(cursor, filepath):
    try:
        with open(filepath, "r", encoding="utf-8") as file:
            sql = file.read().strip()
            if not sql:
                print(f"⚠️ Пустой файл: {os.path.basename(filepath)}")
                return False
            cursor.execute(sql)
            print(f"✅ Выполнен: {os.path.basename(filepath)}")
            return True
    except Exception as e:
        print(f"❌ Ошибка в {os.path.basename(filepath)}: {str(e).splitlines()[0]}")
        return False

def run_ddl_scripts(conn):
    print("\n🚀 Выполнение DDL-скриптов:")
    success = True
    with conn.cursor() as cursor:
        for fn in DDL_ORDER:
            fp = os.path.join(DDL_DIR, fn)
            if os.path.isfile(fp):
                if not execute_sql_file(cursor, fp):
                    success = False
            else:
                print(f"⚠️ {fn} не найден")
                success = False
        conn.commit()
    return success

def clear_all_tables(conn):
    """
    Очищает все таблицы в схеме bank, чтобы потом DML их заново заполнил.
    """
    tables = [
        "bank.transaction",
        "bank.loan",
        "bank.deposit",
        "bank.card",
        "bank.account_history",
        "bank.account",
        "bank.client",
        "bank.employee",
    ]
    with conn.cursor() as cur:
        cur.execute("SET session_replication_role = replica;")  # отключаем FK
        for tbl in tables:
            cur.execute(f"TRUNCATE {tbl} CASCADE;")
        cur.execute("SET session_replication_role = DEFAULT;")
        conn.commit()
    print("🗑️ Все таблицы очищены")

def run_dml_scripts(conn):
    print("\n🚀 Выполнение DML-скриптов:")
    success = True
    with conn.cursor() as cursor:
        for fn in DML_ORDER:
            fp = os.path.join(DML_DIR, fn)
            if os.path.isfile(fp):
                if not execute_sql_file(cursor, fp):
                    success = False
            else:
                print(f"⚠️ {fn} не найден")
                success = False
        conn.commit()
    return success

def main():
    conn = psycopg2.connect(**DB_CONFIG)
    run_ddl_scripts(conn)
    clear_all_tables(conn)
    run_dml_scripts(conn)
    conn.close()

if __name__ == "__main__":
    main()
