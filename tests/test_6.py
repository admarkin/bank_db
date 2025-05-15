from conftest import load_sql

def test_req_6_transactions_of_business_clients(db):
    """
    6. Транзакции для счетов бизнес-клиентов.
    """
    cur = db
    cur.execute("""
        INSERT INTO bank.client (client_type, first_name, surname, registration_date)
        VALUES ('business','Biz','Biz',CURRENT_DATE) RETURNING client_id
    """)
    cb = cur.fetchone()[0]
    cur.execute("""
        INSERT INTO bank.account (client_id, open_date, balance, account_type, currency, status)
        VALUES (%s,CURRENT_DATE,0,'checking','USD','active') RETURNING account_id
    """, (cb,))
    ab = cur.fetchone()[0]
    cur.execute("""
        INSERT INTO bank.transaction
        (account_id, transaction_type, amount, transaction_date, description, status)
        VALUES (%s,'fee',10,NOW(),'','completed')
    """, (ab,))

    # вставим транзакцию для обычного клиента (не должна попасть)
    cur.execute("""
        INSERT INTO bank.client (client_type, first_name, surname, registration_date)
        VALUES ('individual','Ind','Ind',CURRENT_DATE) RETURNING client_id
    """)
    ci = cur.fetchone()[0]
    cur.execute("""
        INSERT INTO bank.account (client_id, open_date, balance, account_type, currency, status)
        VALUES (%s,CURRENT_DATE,0,'checking','USD','active') RETURNING account_id
    """, (ci,))
    ai = cur.fetchone()[0]
    cur.execute("""
        INSERT INTO bank.transaction
        (account_id, transaction_type, amount, transaction_date, description, status)
        VALUES (%s,'fee',20,NOW(),'','completed')
    """, (ai,))

    sql = load_sql('req_6.sql')
    cur.execute(sql)
    rows = cur.fetchall()
    assert all(r[1] == ab for r in rows)