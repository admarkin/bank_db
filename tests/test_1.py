from conftest import load_sql

def test_req_1_client_with_employee(db):
    """
    1. Вывести список клиентов с информацией о сотруднике (LEFT JOIN).
    """
    cur = db
    # добавим сотрудника
    cur.execute("""
        INSERT INTO bank.employee (first_name, surname, passport_number, position, branch)
        VALUES ('Emp', 'One', NULL, 'operator', 'Main') RETURNING employee_id
    """)
    emp_id = cur.fetchone()[0]
    # клиент без сотрудника
    cur.execute("""
        INSERT INTO bank.client (client_type, first_name, surname, registration_date)
        VALUES ('individual', 'C0', 'NoEmp', CURRENT_DATE)
    """)
    # клиент с сотрудником
    cur.execute("""
        INSERT INTO bank.client (client_type, first_name, surname, registration_date, employee_id)
        VALUES ('individual', 'C1', 'HasEmp', CURRENT_DATE, %s)
    """, (emp_id,))

    sql = load_sql('req_1.sql')
    cur.execute(sql)
    rows = cur.fetchall()

    # фильтруем только тестовых клиентов по first_name
    filtered = [r for r in rows if r[1] in ('C0', 'C1')]
    assert len(filtered) == 2
    rec = next(r for r in filtered if r[1] == 'C1')
    assert rec[3] == 'Emp' and rec[4] == 'One'