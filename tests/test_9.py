from conftest import load_sql
import pytest

def test_req_9_sum_all_balances(db):
    """
    9. Сумма балансов по всем счетам.
    """
    cur = db
    cur.execute("SELECT COALESCE(SUM(balance),0) FROM bank.account")
    base = cur.fetchone()[0]
    adds = [10,20,30]
    for bal in adds:
        cur.execute("""
            INSERT INTO bank.client (client_type, first_name, surname, registration_date)
            VALUES ('individual','L9','L9',CURRENT_DATE) RETURNING client_id
        """)
        cid = cur.fetchone()[0]
        cur.execute("""
            INSERT INTO bank.account (client_id, open_date, balance, account_type, currency, status)
            VALUES (%s,CURRENT_DATE,%s,'checking','USD','active')
        """, (cid, bal))
    sql = load_sql('req_9.sql')
    cur.execute(sql)
    total = cur.fetchone()[0]
    assert pytest.approx(total, rel=1e-3) == base + sum(adds)