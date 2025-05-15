from conftest import load_sql

def test_req_10_clients_with_any_balance_below_avg(db):
    """
    10. Клиенты, у которых хотя бы один счёт ниже среднего баланса по всем счетам.
    """
    cur = db

    # 1) Вставляем «dummy»-клиента с большим балансом, чтобы средний был выше low_val
    cur.execute("""
        INSERT INTO bank.client (client_type, first_name, surname, registration_date)
        VALUES ('individual','Dummy','High',CURRENT_DATE)
        RETURNING client_id
    """)
    dummy_id = cur.fetchone()[0]
    cur.execute("""
        INSERT INTO bank.account (client_id, open_date, balance, account_type, currency, status)
        VALUES (%s, CURRENT_DATE, 1000, 'checking', 'USD', 'active')
    """, (dummy_id,))

    # 2) Создаём тестового клиента с низким балансом
    cur.execute("""
        INSERT INTO bank.client (client_type, first_name, surname, registration_date)
        VALUES ('individual','L10','L10',CURRENT_DATE)
        RETURNING client_id
    """)
    cid = cur.fetchone()[0]
    low_val = 10
    cur.execute("""
        INSERT INTO bank.account (client_id, open_date, balance, account_type, currency, status)
        VALUES (%s, CURRENT_DATE, %s, 'savings', 'EUR', 'active')
    """, (cid, low_val))

    # 3) Выполняем запрос из файла
    sql = load_sql('req_10.sql')
    cur.execute(sql)
    rows = cur.fetchall()

    # Ожидаем, что наш клиент попал в результат и баланс совпадает
    assert any(r[0] == cid and float(r[3]) == float(low_val) for r in rows)