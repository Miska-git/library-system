from database import get_connection

#----------------------------------------------------------------------------------------------------------------------#

def add_member(first_name, last_name, email):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT member_id FROM members WHERE email = %s;",
        (email,)
    )
    row = cursor.fetchone()

    if row is not None:
        cursor.close()
        conn.close()
        return {"status": "email_exists"}

    cursor.execute("""
        INSERT INTO members (first_name, last_name, email)
        VALUES (%s, %s, %s);
    """, (first_name, last_name, email))
    conn.commit()

    cursor.close()
    conn.close()

    return {
        "status": "added",
        "first_name": first_name,
        "last_name": last_name
    }

#----------------------------------------------------------------------------------------------------------------------#

def get_all_members():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT member_id, first_name, last_name, email, registration_date
        FROM members
        ORDER BY member_id;
    """)

    rows = cursor.fetchall()

    cursor.close()
    conn.close()

    members = []
    for row in rows:
        members.append({
            "member_id": row[0],
            "first_name": row[1],
            "last_name": row[2],
            "email": row[3],
            "registration_date": row[4]
        })

    return members

#----------------------------------------------------------------------------------------------------------------------#

def delete_member(member_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT first_name, last_name FROM members WHERE member_id = %s;",
        (member_id,)
    )
    row = cursor.fetchone()

    if row is None:
        cursor.close()
        conn.close()
        return {"status": "not_found"}

    first_name = row[0]
    last_name = row[1]

    cursor.execute("""
        SELECT COUNT(*)
        FROM loans
        WHERE member_id = %s
          AND return_date IS NULL;
    """, (member_id,))
    active_loans = cursor.fetchone()[0]

    if active_loans > 0:
        cursor.close()
        conn.close()
        return {
            "status": "has_loans",
            "first_name": first_name,
            "last_name": last_name,
            "active_loans": active_loans
        }

    cursor.execute(
        "DELETE FROM members WHERE member_id = %s;",
        (member_id,)
    )
    conn.commit()

    cursor.close()
    conn.close()

    return {
        "status": "deleted",
        "first_name": first_name,
        "last_name": last_name
    }