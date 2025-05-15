from conftest import load_sql

def test_req_2_count_accounts_per_client(db):
    """
    2. Подсчитать количество счетов у каждого клиента (GROUP BY).
    """
    cur = db
    # два клиента: у одного 1 счёт, у другого 2
    cur.execute("""
        INSERT INTO bank.client (client_type, first_name, surname, registration_date)
        VALUES ('individual','A','A',CURRENT_DATE) RETURNING client_id
    """)
    c1 = cur.fetchone()[0]
    cur.execute("""
        INSERT INTO bank.client (client_type, first_name, surname, registration_date)
        VALUES ('individual','B','B',CURRENT_DATE) RETURNING client_id
    """)
    c2 = cur.fetchone()[0]
    # вставляем счета
    cur.execute("""
        INSERT INTO bank.account (client_id, open_date, balance, account_type, currency, status)
        VALUES (%s,CURRENT_DATE,10,'checking','USD','active')
    """, (c1,))
    for _ in range(2):
        cur.execute("""
            INSERT INTO bank.account (client_id, open_date, balance, account_type, currency, status)
            VALUES (%s,CURRENT_DATE,20,'checking','USD','active')
        """, (c2,))

    sql = load_sql('req_2.sql')
    cur.execute(sql)
    result = dict(cur.fetchall())

    assert result[c1] == 1
    assert result[c2] == 2
