import tkinter as tk
from book_service import (
    get_all_books_titles,
    search_books_by_title,
    search_books_by_author,
    search_books_by_genre,
    get_book_by_id,
    add_book,
    remove_book_copy,
    delete_book
)
from member_service import (
    add_member,
    get_all_members,
    delete_member
)

from loan_service import (
    loan_book,
    return_book,
    get_all_loans,
    get_loans_by_member
)

#----------------------------------------------------------------------------------------------------------------------#

root = tk.Tk()
root.title("Systém knižnice")
root.geometry("1200x800")

#----------------------------------------------------------------------------------------------------------------------#

def clear_window():
    for widget in root.winfo_children():
        widget.destroy()

#----------------------------------------------------------------------------------------------------------------------#

def show_main_menu():
    clear_window()

    title_label = tk.Label(root, text="Hlavné menu", font=("Arial", 18))
    title_label.pack(pady=50)

    books_button = tk.Button(root, text="Knihy", background= 'lightyellow', height = 3, width=40, command=show_books_menu)
    books_button.pack(pady=10)

    members_button = tk.Button(root, text="Členovia", background= 'lightgreen', height = 3, width=40, command=show_members_menu)
    members_button.pack(pady=10)

    loans_button = tk.Button(root, text="Výpožičky", background= 'lightblue', height = 3, width=40, command=show_loans_menu)
    loans_button.pack(pady=10)

    exit_button = tk.Button(root, text="Koniec", width=20, relief="groove", command=root.destroy)
    exit_button.pack(pady=50)

#----------------------------------------------------------------------------------------------------------------------#

def show_books_menu():
    clear_window()

    label = tk.Label(root, text="Menu - Knihy", font=("Arial", 16))
    label.pack(pady=20)

    back_button = tk.Button(root, text="Späť", width=20, relief="groove", command=show_main_menu)
    back_button.pack(pady=10)

#----------------------------------------------------------------------------------------------------------------------#

def show_members_menu():
    clear_window()

    tk.Label(root, text="Menu - Členovia", font=("Arial", 16)).pack(pady=20)

    tk.Button(root, text="Pridanie člena", width=40, command=show_add_member).pack(pady=5)
    tk.Button(root, text="Zmazanie člena", width=40, command=show_delete_member).pack(pady=5)
    tk.Button(root, text="Zobrazenie zoznamu členov", width=40, command=show_members).pack(pady=5)

    tk.Button(root, text="Späť", width=15, relief="groove", command=show_main_menu).pack(pady=30)

#----------------------------------------------------------------------------------------------------------------------#

def show_loans_menu():
    clear_window()

    label = tk.Label(root, text="Menu - Výpožičky", font=("Arial", 16))
    label.pack(pady=20)

    back_button = tk.Button(root, text="Späť", width=20, relief="groove", command=show_main_menu)
    back_button.pack(pady=10)


#----------------------------------------------------------------------------------------------------------------------#

def show_books_menu():
    clear_window()

    label = tk.Label(root, text="Menu - Knihy", font=("Arial", 16))
    label.pack(pady=20)

    search_button = tk.Button(root, text="Vyhľadávanie knihy", width=40, command=show_search)
    search_button.pack(pady=5)

    add_button = tk.Button(root, text="Pridanie knihy", width=40, command=show_add_book)
    add_button.pack(pady=5)

    remove_copy_button = tk.Button(root, text="Výmaz 1 kópie knihy", width=40, command=show_remove_book_copy)
    remove_copy_button.pack(pady=5)

    delete_button = tk.Button(root, text="Výmaz celej knihy", width=40, command=show_delete_book)
    delete_button.pack(pady=5)

    show_button = tk.Button(root, text="Zobraziť všetky knihy", width=40, command=show_books)
    show_button.pack(pady=5)

    back_button = tk.Button(root, text="Späť", width=15, relief="groove", command=show_main_menu)
    back_button.pack(pady=50)

#----------------------------------------------------------------------------------------------------------------------#

def show_books():
    clear_window()

    label = tk.Label(root, text="Zoznam kníh", font=("Arial", 16))
    label.pack(pady=10)

    books = get_all_books_titles()

    text = tk.Text(root, height=40, width=70)
    text.pack(pady=10)

    if not books:
        text.insert(tk.END, "Žiadne knihy v databáze.")
    else:
        for book in books:
            text.insert(tk.END, book + "\n")

    back_button = tk.Button(root, text="Späť", width=15, command=show_books_menu)
    back_button.pack(pady=10)

#----------------------------------------------------------------------------------------------------------------------#

def show_search():
    clear_window()

    label = tk.Label(root, text="Vyhľadávanie kníh", font=("Arial", 16))
    label.pack(pady=10)

    info_label = tk.Label(root, text="Zadaj hľadaný text:")
    info_label.pack(pady=5)

    search_entry = tk.Entry(root, width=40)
    search_entry.pack(pady=5)

    text = tk.Text(root, height=15, width=130)
    text.pack(pady=10)

    def display_results(results):
        text.delete(1.0, tk.END)

        if not results:
            text.insert(tk.END, "Nenašli sa žiadne knihy.")
        else:
            for book in results:
                text.insert(
                    tk.END,
                    f"ID: {book['book_id']} | "
                    f"{book['title']} | "
                    f"Autor: {book['author']} | "
                    f"Žáner: {book['genre']} | "
                    f"Rok: {book['year']} | "
                    f"ISBN: {book['isbn']} | "
                    f"Kusy: {book['copies']}\n"
                )

    def search_by_title():
        query = search_entry.get()
        results = search_books_by_title(query)
        display_results(results)

    def search_by_author():
        query = search_entry.get()
        results = search_books_by_author(query)
        display_results(results)

    def search_by_genre():
        query = search_entry.get()
        results = search_books_by_genre(query)
        display_results(results)

    def search_by_id():
        query = search_entry.get()
        text.delete(1.0, tk.END)

        try:
            book_id = int(query)
        except ValueError:
            text.insert(tk.END, "ID knihy musí byť číslo.")
            return

        book = get_book_by_id(book_id)

        if book is None:
            text.insert(tk.END, "Kniha neexistuje.")
        else:
            text.insert(
                tk.END,
                f"ID: {book['book_id']} | "
                f"{book['title']} | "
                f"Autor: {book['author']} | "
                f"Žáner: {book['genre']} | "
                f"Rok: {book['year']} | "
                f"ISBN: {book['isbn']} | "
                f"Kusy: {book['copies']}\n"
            )

    title_button = tk.Button(root, text="Hľadať podľa názvu", width=40, command=search_by_title)
    title_button.pack(pady=3)

    author_button = tk.Button(root, text="Hľadať podľa autora", width=40, command=search_by_author)
    author_button.pack(pady=3)

    genre_button = tk.Button(root, text="Hľadať podľa žánru", width=40, command=search_by_genre)
    genre_button.pack(pady=3)

    id_button = tk.Button(root, text="Hľadať podľa ID", width=40, command=search_by_id)
    id_button.pack(pady=3)

    back_button = tk.Button(root, text="Späť", width=15, relief="groove", command=show_books_menu)
    back_button.pack(pady=10)

#----------------------------------------------------------------------------------------------------------------------#

def show_add_book():
    clear_window()

    tk.Label(root, text="Pridanie knihy", font=("Arial", 16)).pack(pady=10)

    tk.Label(root, text="Názov knihy").pack()
    title_entry = tk.Entry(root, width=40)
    title_entry.pack(pady=3)

    tk.Label(root, text="Autor").pack()
    author_entry = tk.Entry(root, width=40)
    author_entry.pack(pady=3)

    tk.Label(root, text="Žáner").pack()
    genre_entry = tk.Entry(root, width=40)
    genre_entry.pack(pady=3)

    tk.Label(root, text="ISBN").pack()
    isbn_entry = tk.Entry(root, width=40)
    isbn_entry.pack(pady=3)

    tk.Label(root, text="Rok vydania").pack()
    year_entry = tk.Entry(root, width=40)
    year_entry.pack(pady=3)

    tk.Label(root, text="Počet kusov").pack()
    copies_entry = tk.Entry(root, width=40)
    copies_entry.pack(pady=3)

    result_label = tk.Label(root, text="", fg="blue")
    result_label.pack(pady=10)

    def submit_add_book():
        title = title_entry.get()
        author = author_entry.get()
        genre = genre_entry.get()
        isbn = isbn_entry.get()

        try:
            year = int(year_entry.get())
            copies = int(copies_entry.get())
        except ValueError:
            result_label.config(text="Rok vydania a počet kusov musia byť čísla.", fg="red")
            return

        result = add_book(title, author, genre, isbn, year, copies)

        if result["status"] == "added":
            result_label.config(
                text=f"Kniha '{result['title']}' bola úspešne pridaná.",
                fg="green"
            )
        elif result["status"] == "copies_updated":
            result_label.config(
                text=f"Kniha '{result['title']}' už existuje. Kusy: {result['old_copies']} → {result['new_copies']}.",
                fg="green"
            )

    tk.Button(root, text="Pridať knihu", width=20, command=submit_add_book).pack(pady=5)
    tk.Button(root, text="Späť", width=15, relief="groove", command=show_books_menu).pack(pady=10)

#----------------------------------------------------------------------------------------------------------------------#

def show_remove_book_copy():
    clear_window()

    tk.Label(root, text="Výmaz 1 kópie knihy", font=("Arial", 16)).pack(pady=10)

    tk.Label(root, text="Zadaj ID knihy").pack()
    book_id_entry = tk.Entry(root, width=40)
    book_id_entry.pack(pady=15)

    result_label = tk.Label(root, text="", fg="blue")
    result_label.pack(pady=10)

    def submit_remove_copy():
        try:
            book_id = int(book_id_entry.get())
        except ValueError:
            result_label.config(text="ID knihy musí byť číslo.", fg="red")
            return

        result = remove_book_copy(book_id)

        if result["status"] == "not_found":
            result_label.config(text="Kniha neexistuje.", fg="red")
        elif result["status"] == "only_one_copy":
            result_label.config(
                text=f"Kniha '{result['title']}' má poslednú kópiu. Použite možnosť zmazania celej knihy.",
                fg="red"
            )
        elif result["status"] == "active_loans":
            result_label.config(
                text=f"Knihu '{result['title']}' nie je možné odobrať. Aktívne výpožičky: {result['active_loans']}.",
                fg="red"
            )
        elif result["status"] == "copy_removed":
            result_label.config(
                text=f"Jedna kópia knihy '{result['title']}' bola odobratá. Nový počet kusov: {result['new_copies']}.",
                fg="green"
            )

    tk.Button(root, text="Odobrať 1 kópiu", width=40, command=submit_remove_copy).pack(pady=5)
    tk.Button(root, text="Späť", width=15, relief="groove", command=show_books_menu).pack(pady=10)

#----------------------------------------------------------------------------------------------------------------------#

def show_delete_book():
    clear_window()

    tk.Label(root, text="Výmaz celej knihy", font=("Arial", 16)).pack(pady=10)

    tk.Label(root, text="Zadaj ID knihy").pack()
    book_id_entry = tk.Entry(root, width=30)
    book_id_entry.pack(pady=5)

    result_label = tk.Label(root, text="", fg="blue")
    result_label.pack(pady=10)

    def submit_delete_book():
        try:
            book_id = int(book_id_entry.get())
        except ValueError:
            result_label.config(text="ID knihy musí byť číslo.", fg="red")
            return

        result = delete_book(book_id)

        if result["status"] == "not_found":
            result_label.config(text="Kniha neexistuje.", fg="red")
        elif result["status"] == "deleted":
            result_label.config(
                text=f"Kniha '{result['title']}' bola vymazaná.",
                fg="green"
            )

    tk.Button(root, text="Vymazať knihu", width=40, command=submit_delete_book).pack(pady=5)
    tk.Button(root, text="Späť", width=15, relief="groove", command=show_books_menu).pack(pady=20)

#----------------------------------------------------------------------------------------------------------------------#

def show_add_member():
    clear_window()

    tk.Label(root, text="Pridanie člena", font=("Arial", 16)).pack(pady=10)

    tk.Label(root, text="Krstné meno").pack()
    first_name_entry = tk.Entry(root, width=40)
    first_name_entry.pack(pady=3)

    tk.Label(root, text="Priezvisko").pack()
    last_name_entry = tk.Entry(root, width=40)
    last_name_entry.pack(pady=3)

    tk.Label(root, text="Email").pack()
    email_entry = tk.Entry(root, width=40)
    email_entry.pack(pady=3)

    result_label = tk.Label(root, text="", fg="blue")
    result_label.pack(pady=10)

    def submit_add_member():
        first_name = first_name_entry.get()
        last_name = last_name_entry.get()
        email = email_entry.get()

        result = add_member(first_name, last_name, email)

        if result["status"] == "email_exists":
            result_label.config(text="Člen s týmto emailom už existuje.", fg="red")
        elif result["status"] == "added":
            result_label.config(
                text=f"Člen {result['first_name']} {result['last_name']} bol pridaný.",
                fg="green"
            )

    tk.Button(root, text="Pridať člena", width=40, command=submit_add_member).pack(pady=5)
    tk.Button(root, text="Späť", width=15, relief="groove", command=show_members_menu).pack(pady=10)

#----------------------------------------------------------------------------------------------------------------------#

def show_delete_member():
    clear_window()

    tk.Label(root, text="Zmazanie člena", font=("Arial", 16)).pack(pady=10)

    tk.Label(root, text="Zadaj ID člena").pack()
    member_id_entry = tk.Entry(root, width=40)
    member_id_entry.pack(pady=5)

    result_label = tk.Label(root, text="", fg="blue")
    result_label.pack(pady=10)

    def submit_delete_member():
        try:
            member_id = int(member_id_entry.get())
        except ValueError:
            result_label.config(text="ID musí byť číslo.", fg="red")
            return

        result = delete_member(member_id)

        if result["status"] == "not_found":
            result_label.config(text="Člen neexistuje.", fg="red")
        elif result["status"] == "has_loans":
            result_label.config(
                text=f"Člen {result['first_name']} {result['last_name']} má aktívne výpožičky ({result['active_loans']}).",
                fg="red"
            )
        elif result["status"] == "deleted":
            result_label.config(
                text=f"Člen {result['first_name']} {result['last_name']} bol vymazaný.",
                fg="green"
            )

    tk.Button(root, text="Vymazať člena", width=40, command=submit_delete_member).pack(pady=5)
    tk.Button(root, text="Späť", width=15, relief="groove", command=show_members_menu).pack(pady=10)

#----------------------------------------------------------------------------------------------------------------------#

def show_members():
    clear_window()

    tk.Label(root, text="Zoznam členov", font=("Arial", 16)).pack(pady=10)

    members = get_all_members()

    text = tk.Text(root, height=15, width=100)
    text.pack(pady=10)

    if not members:
        text.insert(tk.END, "Žiadni členovia v databáze.")
    else:
        for m in members:
            text.insert(
                tk.END,
                f"ID: {m['member_id']} | "
                f"{m['first_name']} {m['last_name']} | "
                f"Email: {m['email']} | "
                f"Registrovaný: {m['registration_date']}\n"
            )

    tk.Button(root, text="Späť", width=15, relief="groove", command=show_members_menu).pack(pady=10)

#----------------------------------------------------------------------------------------------------------------------#

def show_loans_menu():
    clear_window()

    tk.Label(root, text="Menu - Výpožičky", font=("Arial", 16)).pack(pady=20)

    tk.Button(root, text="Vypožičať knihu", width=40, command=show_loan_book).pack(pady=5)
    tk.Button(root, text="Vrátiť knihu", width=40, command=show_return_book).pack(pady=5)
    tk.Button(root, text="Zobrazenie všetkých výpožičiek", width=40, command=show_all_loans).pack(pady=5)
    tk.Button(root, text="Zobrazenie výpožičiek podľa člena", width=40, command=show_loans_by_member).pack(pady=5)

    tk.Button(root, text="Späť", width=15, relief="groove", command=show_main_menu).pack(pady=20)

#----------------------------------------------------------------------------------------------------------------------#

def show_loan_book():
    clear_window()

    tk.Label(root, text="Vypožičať knihu", font=("Arial", 16)).pack(pady=10)

    tk.Label(root, text="ID knihy").pack()
    book_id_entry = tk.Entry(root, width=30)
    book_id_entry.pack(pady=5)

    tk.Label(root, text="ID člena").pack()
    member_id_entry = tk.Entry(root, width=30)
    member_id_entry.pack(pady=5)

    result_label = tk.Label(root, text="", fg="blue")
    result_label.pack(pady=10)

    def submit_loan_book():
        try:
            book_id = int(book_id_entry.get())
            member_id = int(member_id_entry.get())
        except ValueError:
            result_label.config(text="ID knihy aj ID člena musia byť čísla.", fg="red")
            return

        result = loan_book(book_id, member_id)

        if result["status"] == "book_not_found":
            result_label.config(text="Kniha neexistuje.", fg="red")
        elif result["status"] == "member_not_found":
            result_label.config(text="Člen neexistuje.", fg="red")
        elif result["status"] == "not_available":
            result_label.config(text=f"Kniha '{result['title']}' momentálne nie je dostupná.", fg="red")
        elif result["status"] == "loan_created":
            result_label.config(
                text=f"Kniha '{result['title']}' bola požičaná členovi {result['member_name']}.",
                fg="green"
            )

    tk.Button(root, text="Vypožičať", width=20, command=submit_loan_book).pack(pady=5)
    tk.Button(root, text="Späť", width=15, relief="groove", command=show_loans_menu).pack(pady=10)
#----------------------------------------------------------------------------------------------------------------------#

def show_return_book():
    clear_window()

    tk.Label(root, text="Vrátiť knihu", font=("Arial", 16)).pack(pady=10)

    tk.Label(root, text="ID výpožičky").pack()
    loan_id_entry = tk.Entry(root, width=30)
    loan_id_entry.pack(pady=5)

    result_label = tk.Label(root, text="", fg="blue")
    result_label.pack(pady=10)

    def submit_return_book():
        try:
            loan_id = int(loan_id_entry.get())
        except ValueError:
            result_label.config(text="ID výpožičky musí byť číslo.", fg="red")
            return

        result = return_book(loan_id)

        if result["status"] == "not_found":
            result_label.config(text="Výpožička neexistuje.", fg="red")
        elif result["status"] == "already_returned":
            result_label.config(
                text=f"Kniha '{result['title']}' už bola vrátená dňa {result['return_date']}.",
                fg="red"
            )
        elif result["status"] == "returned":
            result_label.config(
                text=f"Kniha '{result['title']}' bola úspešne vrátená.",
                fg="green"
            )

    tk.Button(root, text="Vrátiť knihu", width=20, command=submit_return_book).pack(pady=5)
    tk.Button(root, text="Späť", width=15, relief="groove", command=show_loans_menu).pack(pady=10)

#----------------------------------------------------------------------------------------------------------------------#
def show_all_loans():
    clear_window()

    tk.Label(root, text="Zoznam výpožičiek", font=("Arial", 16)).pack(pady=10)

    loans = get_all_loans()

    text = tk.Text(root, height=18, width=150)
    text.pack(pady=10)

    if not loans:
        text.insert(tk.END, "Žiadne výpožičky v databáze.")
    else:
        for loan in loans:
            status = "Aktívna" if loan["return_date"] is None else f"Vrátená: {loan['return_date']}"
            text.insert(
                tk.END,
                f"Loan ID: {loan['loan_id']} | "
                f"Kniha: {loan['title']} | "
                f"Člen: {loan['first_name']} {loan['last_name']} (ID: {loan['member_id']}) | "
                f"Požičaná: {loan['loan_date']} | "
                f"Termín: {loan['due_date']} | "
                f"Stav: {status}\n"
            )

    tk.Button(root, text="Späť", width=15, relief="groove", command=show_loans_menu).pack(pady=10)

#----------------------------------------------------------------------------------------------------------------------#

def show_loans_by_member():
    clear_window()

    tk.Label(root, text="Výpožičky podľa člena", font=("Arial", 16)).pack(pady=10)

    tk.Label(root, text="ID člena").pack()
    member_id_entry = tk.Entry(root, width=30)
    member_id_entry.pack(pady=5)

    text = tk.Text(root, height=10, width=130)
    text.pack(pady=10)

    def submit_show_loans_by_member():
        text.delete(1.0, tk.END)

        try:
            member_id = int(member_id_entry.get())
        except ValueError:
            text.insert(tk.END, "ID člena musí byť číslo.")
            return

        loans = get_loans_by_member(member_id)

        if loans is None:
            text.insert(tk.END, "Člen neexistuje.")
        elif not loans:
            text.insert(tk.END, "Člen nemá žiadne výpožičky.")
        else:
            for loan in loans:
                status = "Aktívna" if loan["return_date"] is None else f"Vrátená: {loan['return_date']}"
                text.insert(
                    tk.END,
                    f"Loan ID: {loan['loan_id']} | "
                    f"Kniha: {loan['title']} | "
                    f"Požičaná: {loan['loan_date']} | "
                    f"Termín: {loan['due_date']} | "
                    f"Stav: {status}\n"
                )

    tk.Button(root, text="Zobraziť výpožičky", width=20, command=submit_show_loans_by_member).pack(pady=5)
    tk.Button(root, text="Späť", width=15, relief="groove", command=show_loans_menu).pack(pady=10)

#----------------------------------------------------------------------------------------------------------------------#
def run_gui():
    show_main_menu()
    root.mainloop()