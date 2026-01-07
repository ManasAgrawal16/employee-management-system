from db import connect_db

def add_employee(emp_id, name, position, salary):
    db = connect_db()
    cursor = db.cursor()
    query = "INSERT INTO employee VALUES (%s, %s, %s, %s)"
    cursor.execute(query, (emp_id, name, position, salary))
    db.commit()
    db.close()

def remove_employee(emp_id):
    db = connect_db()
    cursor = db.cursor()
    cursor.execute("DELETE FROM employee WHERE emp_id = %s", (emp_id,))
    db.commit()
    db.close()

def promote_employee(emp_id, increment):
    db = connect_db()
    cursor = db.cursor()

    cursor.execute("SELECT salary FROM employee WHERE emp_id = %s", (emp_id,))
    result = cursor.fetchone()

    if result:
        new_salary = result[0] + increment
        cursor.execute(
            "UPDATE employee SET salary = %s WHERE emp_id = %s",
            (new_salary, emp_id)
        )
        db.commit()

    db.close()
    
    
def display_employees():
    db = connect_db()
    cursor = db.cursor()
    cursor.execute("SELECT * FROM employee")
    data = cursor.fetchall()
    db.close()
    return data
