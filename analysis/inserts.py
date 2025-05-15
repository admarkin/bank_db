import psycopg2
import random
import numpy as np
from faker import Faker
from datetime import datetime
from tqdm import tqdm

DB_CONFIG = {
    "dbname":   "postgres",
    "user":     "alex",
    "password": "0404",
    "host":     "localhost",
    "port":     "5432",
    "options":  "-c search_path=bank"
}

# Желаемое минимальное число клиентов в базе
MIN_CLIENTS = 100

def generate_transactions(n_records=10000, batch_size=1000):
    fake = Faker()
    Faker.seed(123)
    random.seed(123)
    np.random.seed(123)

    transaction_types = [
        'deposit','withdrawal','transfer','payment',
        'purchase','fee','refund','salary','pension'
    ]
    statuses = ['completed','pending','failed']

    # Диапозон для дат в 2024 году
    start_dt = datetime(2024, 1, 1)
    end_dt   = datetime(2024, 12, 31, 23, 59, 59)

    conn = psycopg2.connect(**DB_CONFIG)
    cur = conn.cursor()

    # Узнаем, сколько клиентов уже есть
    cur.execute("SELECT client_id FROM bank.client")
    existing_clients = [r[0] for r in cur.fetchall()]
    num_existing = len(existing_clients)

    # Если меньше MIN_CLIENTS — создаём новых до нужного числа
    if num_existing < MIN_CLIENTS:
        to_create = MIN_CLIENTS - num_existing
        print(f"Создаём {to_create} дополнительных клиентов и счета...")
        for i in range(to_create):
            # генерируем уникальные имена
            fname = fake.first_name()
            lname = fake.last_name()
            cur.execute("""
                INSERT INTO bank.client
                  (client_type, first_name, surname, registration_date)
                VALUES ('individual', %s, %s, CURRENT_DATE)
                RETURNING client_id
            """, (fname, lname))
            cid = cur.fetchone()[0]
            existing_clients.append(cid)

            # для каждого нового клиента создаём 1–5 счетов
            for _ in range(random.randint(1,5)):
                cur.execute("""
                    INSERT INTO bank.account
                      (client_id, open_date, balance, account_type, currency, status)
                    VALUES (%s, CURRENT_DATE, 0, 'checking', 'USD', 'active')
                """, (cid,))
        conn.commit()
        print(f"Теперь в базе {len(existing_clients)} клиентов.")

    # Собираем все account_id
    cur.execute("SELECT account_id FROM bank.account")
    account_ids = [r[0] for r in cur.fetchall()]

    # Генерируем транзакции пакетами
    insert_sql = """
    INSERT INTO bank.transaction
      (account_id, transaction_type, amount, transaction_date, description, status)
    VALUES (%s,%s,%s,%s,%s,%s)
    """

    total = 0
    with tqdm(total=n_records, desc="Генерация транзакций") as pbar:
        while total < n_records:
            batch = []
            for _ in range(min(batch_size, n_records - total)):
                acc   = random.choice(account_ids)
                ttype = random.choice(transaction_types)
                amt   = float(round(np.random.lognormal(mean=3.0, sigma=1.2), 2))
                dt    = fake.date_time_between(start_date=start_dt, end_date=end_dt)
                batch.append((acc, ttype, amt, dt, "auto insert", random.choice(statuses)))
            cur.executemany(insert_sql, batch)
            conn.commit()
            total += len(batch)
            pbar.update(len(batch))

    cur.close()
    conn.close()
    print("Генерация транзакций завершена.")

def main():
    generate_transactions(n_records=10000, batch_size=1000)

if __name__ == "__main__":
    main()
