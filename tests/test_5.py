from conftest import load_sql

def test_req_5_clients_with_balance_above_avg(db):
    """
    5. Клиенты с любым балансом > среднего (DISTINCT).
    """
    cur = db
    cur.execute("SELECT AVG(balance) FROM bank.account")
    base_avg = cur.fetchone()[0] or 0

    cur.execute("""
        INSERT INTO bank.client (client_type, first_name, surname, registration_date)
        VALUES ('individual','T5','T5',CURRENT_DATE) RETURNING client_id
    """)
    cid = cur.fetchone()[0]
    for bal in (10,20,30):
        cur.execute("""
            INSERT INTO bank.account (client_id, open_date, balance, account_type, currency, status)
            VALUES (%s,CURRENT_DATE,%s,'checking','EUR','active')
        """, (cid, bal))

    sql = load_sql('req_5.sql')
    cur.execute(sql)
    rows = [r[0] for r in cur.fetchall()]
    assert cid in rows
