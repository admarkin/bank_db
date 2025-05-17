from conftest import load_sql

def test_req_4_transactions_for_account_sorted(db):
    """
    4. Транзакции для конкретного счёта с сортировкой по дате DESC.
    """
    cur = db
    cur.execute("""
        INSERT INTO bank.client (client_type, first_name, surname, registration_date)
        VALUES ('individual','T4','T4',CURRENT_DATE) RETURNING client_id
    """)
    cid = cur.fetchone()[0]
    cur.execute("""
        INSERT INTO bank.account (client_id, open_date, balance, account_type, currency, status)
        VALUES (%s,CURRENT_DATE,0,'checking','USD','active') RETURNING account_id
    """, (cid,))
    acct = cur.fetchone()[0]
    dates = ['2025-01-01','2025-02-01','2025-03-01']
    for d in dates:
        cur.execute("""
            INSERT INTO bank.transaction
            (account_id, transaction_type, amount, transaction_date, description, status)
            VALUES (%s,'deposit',100,%s,'','completed')
        """, (acct, d))

    sql = load_sql('req_4.sql').replace('account_id = 1', f'account_id = {acct}')
    cur.execute(sql)
    fetched = cur.fetchall()
    got = [row[4].date() for row in fetched]
    assert got == sorted(got, reverse=True)