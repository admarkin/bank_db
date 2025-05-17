from conftest import load_sql

def test_req_7_limit_offset_clients(db):
    """
    7. LIMIT 5 OFFSET 1 для клиентов.
    """
    cur = db
    ids = []
    for _ in range(7):
        cur.execute("""
            INSERT INTO bank.client (client_type, first_name, surname, registration_date)
            VALUES ('individual','L7','L7',CURRENT_DATE) RETURNING client_id
        """)
        ids.append(cur.fetchone()[0])

    sql = load_sql('req_7.sql')
    cur.execute(sql)
    rows = [r[0] for r in cur.fetchall()]
    expected = ids[1:6]
    filtered = [cid for cid in rows if cid in expected]
    assert filtered == expected
