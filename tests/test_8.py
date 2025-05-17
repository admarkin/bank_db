from conftest import load_sql

def test_req_8_large_vs_small_transactions(db):
    """
    8. Самосоединение: t1.amount > 10*t2.amount.
    """
    cur = db
    cur.execute("""
        INSERT INTO bank.client (client_type, first_name, surname, registration_date)
        VALUES ('individual','L8','L8',CURRENT_DATE) RETURNING client_id
    """)
    cid = cur.fetchone()[0]
    cur.execute("""
        INSERT INTO bank.account (client_id, open_date, balance, account_type, currency, status)
        VALUES (%s,CURRENT_DATE,0,'checking','EUR','active') RETURNING account_id
    """, (cid,))
    aid = cur.fetchone()[0]
    for amt in (1,5,60):
        cur.execute("""
            INSERT INTO bank.transaction
            (account_id, transaction_type, amount, transaction_date, description, status)
            VALUES (%s,'fee',%s,NOW(),'','completed')
        """, (aid, amt))

    sql = load_sql('req_8.sql')
    cur.execute(sql)
    pairs = cur.fetchall()
    found = {(p[3], p[4]) for p in pairs}
    assert (60,5) in found and (60,1) in found