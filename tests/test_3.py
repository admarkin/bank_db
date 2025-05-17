from conftest import load_sql

def test_req_3_clients_more_than_one_account(db):
    """
    3. Клиенты, у которых более одного счёта (HAVING COUNT > 1).
    """
    cur = db
    cur.execute("""
        INSERT INTO bank.client (client_type, first_name, surname, registration_date)
        VALUES ('individual','X','X',CURRENT_DATE) RETURNING client_id
    """)
    c1 = cur.fetchone()[0]
    cur.execute("""
        INSERT INTO bank.client (client_type, first_name, surname, registration_date)
        VALUES ('individual','Y','Y',CURRENT_DATE) RETURNING client_id
    """)
    c2 = cur.fetchone()[0]
    # по одному и по два счета
    cur.execute("""
        INSERT INTO bank.account (client_id, open_date, balance, account_type, currency, status)
        VALUES (%s,CURRENT_DATE,5,'savings','EUR','active')
    """, (c1,))
    for _ in range(2):
        cur.execute("""
            INSERT INTO bank.account (client_id, open_date, balance, account_type, currency, status)
            VALUES (%s,CURRENT_DATE,15,'savings','EUR','active')
        """, (c2,))

    sql = load_sql('req_3.sql')
    cur.execute(sql)
    rows = [r[0] for r in cur.fetchall()]

    assert c2 in rows and c1 not in rows