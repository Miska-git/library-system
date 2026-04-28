from database import get_connection

#----------------------------------------------------------------------------------------------------------------------#

def get_all_books_titles():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT title FROM books ORDER BY book_id;")
    rows = cursor.fetchall()

    cursor.close()
    conn.close()

    return [row[0] for row in rows]

#----------------------------------------------------------------------------------------------------------------------#

def get_book_by_id(book_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT b.book_id, b.title, a.name, g.name, b.isbn, b.publication_year, b.copies
        FROM books b
        JOIN authors a ON b.author_id = a.author_id
        JOIN genres g ON b.genre_id = g.genre_id
        WHERE b.book_id = %s;
    """, (book_id,))

    row = cursor.fetchone()

    cursor.close()
    conn.close()

    if row is None:
        return None

    return {
        "book_id": row[0],
        "title": row[1],
        "author": row[2],
        "genre": row[3],
        "isbn": row[4],
        "year": row[5],
        "copies": row[6]
    }

#----------------------------------------------------------------------------------------------------------------------#

def search_books_by_title(title):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT b.book_id, b.title, a.name, g.name, b.isbn, b.publication_year, b.copies
        FROM books b
        JOIN authors a ON b.author_id = a.author_id
        JOIN genres g ON b.genre_id = g.genre_id
        WHERE b.title ILIKE %s
        ORDER BY b.book_id;
    """, ("%" + title + "%",))

    rows = cursor.fetchall()

    cursor.close()
    conn.close()

    books = []
    for row in rows:
        books.append({
            "book_id": row[0],
            "title": row[1],
            "author": row[2],
            "genre": row[3],
            "isbn": row[4],
            "year": row[5],
            "copies": row[6]
        })

    return books

#----------------------------------------------------------------------------------------------------------------------#

def search_books_by_author(author_name):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT b.book_id, b.title, a.name, g.name, b.isbn, b.publication_year, b.copies
        FROM books b
        JOIN authors a ON b.author_id = a.author_id
        JOIN genres g ON b.genre_id = g.genre_id
        WHERE a.name ILIKE %s
        ORDER BY b.book_id;
    """, ("%" + author_name + "%",))

    rows = cursor.fetchall()

    cursor.close()
    conn.close()

    books = []
    for row in rows:
        books.append({
            "book_id": row[0],
            "title": row[1],
            "author": row[2],
            "genre": row[3],
            "isbn": row[4],
            "year": row[5],
            "copies": row[6]
        })

    return books

#----------------------------------------------------------------------------------------------------------------------#

def search_books_by_genre(genre_name):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT b.book_id, b.title, a.name, g.name, b.isbn, b.publication_year, b.copies
        FROM books b
        JOIN authors a ON b.author_id = a.author_id
        JOIN genres g ON b.genre_id = g.genre_id
        WHERE g.name ILIKE %s
        ORDER BY b.book_id;
    """, ("%" + genre_name + "%",))

    rows = cursor.fetchall()

    cursor.close()
    conn.close()

    books = []
    for row in rows:
        books.append({
            "book_id": row[0],
            "title": row[1],
            "author": row[2],
            "genre": row[3],
            "isbn": row[4],
            "year": row[5],
            "copies": row[6]
        })

    return books

#----------------------------------------------------------------------------------------------------------------------#

def add_book(title, author_name, genre_name, isbn, year, copies):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT book_id, title, copies FROM books WHERE isbn = %s;",
        (isbn,)
    )
    existing_book = cursor.fetchone()

    if existing_book is not None:
        book_id = existing_book[0]
        existing_title = existing_book[1]
        old_copies = existing_book[2]

        cursor.execute(
            "UPDATE books SET copies = copies + %s WHERE book_id = %s;",
            (copies, book_id)
        )
        conn.commit()

        cursor.close()
        conn.close()

        return {
            "status": "copies_updated",
            "title": existing_title,
            "old_copies": old_copies,
            "new_copies": old_copies + copies
        }

    cursor.execute(
        "SELECT author_id FROM authors WHERE name = %s;",
        (author_name,)
    )
    row = cursor.fetchone()

    if row is None:
        cursor.execute(
            "INSERT INTO authors (name, bio) VALUES (%s, %s) RETURNING author_id;",
            (author_name, "Neznámy autor")
        )
        author_id = cursor.fetchone()[0]
    else:
        author_id = row[0]

    cursor.execute(
        "SELECT genre_id FROM genres WHERE name = %s;",
        (genre_name,)
    )
    row = cursor.fetchone()

    if row is None:
        cursor.execute(
            "INSERT INTO genres (name, description) VALUES (%s, %s) RETURNING genre_id;",
            (genre_name, "Neznámy žáner")
        )
        genre_id = cursor.fetchone()[0]
    else:
        genre_id = row[0]

    cursor.execute("""
        INSERT INTO books (title, author_id, genre_id, isbn, publication_year, copies)
        VALUES (%s, %s, %s, %s, %s, %s);
    """, (title, author_id, genre_id, isbn, year, copies))

    conn.commit()

    cursor.close()
    conn.close()

    return {
        "status": "added",
        "title": title
    }

#----------------------------------------------------------------------------------------------------------------------#

def delete_book(book_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT title FROM books WHERE book_id = %s;",
        (book_id,)
    )
    row = cursor.fetchone()

    if row is None:
        cursor.close()
        conn.close()
        return {"status": "not_found"}

    title = row[0]

    cursor.execute(
        "DELETE FROM books WHERE book_id = %s;",
        (book_id,)
    )
    conn.commit()

    cursor.close()
    conn.close()

    return {
        "status": "deleted",
        "title": title
    }

#----------------------------------------------------------------------------------------------------------------------#

def remove_book_copy(book_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT title, copies FROM books WHERE book_id = %s;",
        (book_id,)
    )
    row = cursor.fetchone()

    if row is None:
        cursor.close()
        conn.close()
        return {"status": "not_found"}

    title = row[0]
    copies = row[1]

    if copies == 1:
        cursor.close()
        conn.close()
        return {
            "status": "only_one_copy",
            "title": title
        }

    cursor.execute("""
        SELECT COUNT(*)
        FROM loans
        WHERE book_id = %s
          AND return_date IS NULL;
    """, (book_id,))
    active_loans = cursor.fetchone()[0]

    if copies - 1 < active_loans:
        cursor.close()
        conn.close()
        return {
            "status": "active_loans",
            "title": title,
            "active_loans": active_loans
        }

    cursor.execute(
        "UPDATE books SET copies = copies - 1 WHERE book_id = %s;",
        (book_id,)
    )
    conn.commit()

    cursor.close()
    conn.close()

    return {
        "status": "copy_removed",
        "title": title,
        "new_copies": copies - 1
    }