from database import get_connection

#----------------------------------------------------------------------------------------------------------------------#

def loan_book(book_id, member_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT title, copies FROM books WHERE book_id = %s;",
        (book_id,)
    )
    book_row = cursor.fetchone()

    if book_row is None:
        cursor.close()
        conn.close()
        return {"status": "book_not_found"}

    title = book_row[0]
    copies = book_row[1]

    cursor.execute(
        "SELECT first_name, last_name FROM members WHERE member_id = %s;",
        (member_id,)
    )
    member_row = cursor.fetchone()

    if member_row is None:
        cursor.close()
        conn.close()
        return {"status": "member_not_found"}

    member_name = f"{member_row[0]} {member_row[1]}"

    cursor.execute("""
        SELECT COUNT(*)
        FROM loans
        WHERE book_id = %s
          AND return_date IS NULL;
    """, (book_id,))
    active_loans = cursor.fetchone()[0]

    if active_loans >= copies:
        cursor.close()
        conn.close()
        return {
            "status": "not_available",
            "title": title
        }

    cursor.execute("""
        INSERT INTO loans (book_id, member_id, loan_date, due_date)
        VALUES (%s, %s, CURRENT_DATE, CURRENT_DATE + INTERVAL '14 days');
    """, (book_id, member_id))
    conn.commit()

    cursor.close()
    conn.close()

    return {
        "status": "loan_created",
        "title": title,
        "member_name": member_name
    }

#----------------------------------------------------------------------------------------------------------------------#

def return_book(loan_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT l.return_date, b.title
        FROM loans l
        JOIN books b ON l.book_id = b.book_id
        WHERE l.loan_id = %s;
    """, (loan_id,))
    row = cursor.fetchone()

    if row is None:
        cursor.close()
        conn.close()
        return {"status": "not_found"}

    return_date = row[0]
    title = row[1]

    if return_date is not None:
        cursor.close()
        conn.close()
        return {
            "status": "already_returned",
            "title": title,
            "return_date": return_date
        }

    cursor.execute(
        "UPDATE loans SET return_date = CURRENT_DATE WHERE loan_id = %s;",
        (loan_id,)
    )
    conn.commit()

    cursor.close()
    conn.close()

    return {
        "status": "returned",
        "title": title
    }

#----------------------------------------------------------------------------------------------------------------------#

def get_loans_by_member(member_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT first_name, last_name FROM members WHERE member_id = %s;",
        (member_id,)
    )
    member_row = cursor.fetchone()

    if member_row is None:
        cursor.close()
        conn.close()
        return None

    cursor.execute("""
        SELECT l.loan_id, b.title, l.loan_date, l.due_date, l.return_date
        FROM loans l
        JOIN books b ON l.book_id = b.book_id
        WHERE l.member_id = %s
        ORDER BY l.loan_id ASC;
    """, (member_id,))

    rows = cursor.fetchall()

    cursor.close()
    conn.close()

    loans = []
    for row in rows:
        loans.append({
            "loan_id": row[0],
            "title": row[1],
            "loan_date": row[2],
            "due_date": row[3],
            "return_date": row[4]
        })

    return loans

#----------------------------------------------------------------------------------------------------------------------#

def get_all_loans():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT l.loan_id,
               b.title,
               m.member_id,
               m.first_name,
               m.last_name,
               l.loan_date,
               l.due_date,
               l.return_date
        FROM loans l
        JOIN books b ON l.book_id = b.book_id
        JOIN members m ON l.member_id = m.member_id
        ORDER BY l.loan_id ASC;
    """)

    rows = cursor.fetchall()

    cursor.close()
    conn.close()

    loans = []
    for row in rows:
        loans.append({
            "loan_id": row[0],
            "title": row[1],
            "member_id": row[2],
            "first_name": row[3],
            "last_name": row[4],
            "loan_date": row[5],
            "due_date": row[6],
            "return_date": row[7]
        })

    return loans