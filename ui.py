from book_service import (
    get_all_books_titles,
    get_book_by_id,
    search_books_by_title,
    search_books_by_author,
    search_books_by_genre,
    add_book,
    delete_book,
    remove_book_copy
)

#----------------------------------------------------------------------------------------------------------------------#

from member_service import (
    add_member,
    get_all_members,
    delete_member
)

#----------------------------------------------------------------------------------------------------------------------#

from loan_service import (
    loan_book,
    return_book,
    get_all_loans,
    get_loans_by_member
)

#----------------------------------------------------------------------------------------------------------------------#

def print_book(book):
    print(
        f"ID: {book['book_id']} | "
        f"{book['title']} | "
        f"Autor: {book['author']} | "
        f"Žáner: {book['genre']} | "
        f"Rok vydania: {book['year']} | "
        f"ISBN: {book['isbn']} | "
        f"Kusy: {book['copies']}"
    )

#----------------------------------------------------------------------------------------------------------------------#

def print_member(member):
    print(
        f"ID: {member['member_id']} | "
        f"{member['first_name']} {member['last_name']} | "
        f"Email: {member['email']} | "
        f"Registrovaný: {member['registration_date']}"
    )

#----------------------------------------------------------------------------------------------------------------------#

def print_loan(loan):
    status = "Aktívna" if loan["return_date"] is None else f"Vrátená: {loan['return_date']}"
    print(
        f"Loan ID: {loan['loan_id']} | "
        f"Kniha: {loan['title']} | "
        f"Člen: {loan['first_name']} {loan['last_name']} (ID: {loan['member_id']}) | "
        f"Požičaná: {loan['loan_date']} | "
        f"Termín: {loan['due_date']} | "
        f"Stav: {status}"
    )

#----------------------------------------------------------------------------------------------------------------------#

def show_main_menu():
    print("\n=== HLAVNÉ MENU ===")
    print("1. Knihy")
    print("2. Členovia")
    print("3. Výpožičky")
    print("0. Koniec")

#----------------------------------------------------------------------------------------------------------------------#

def show_books_menu():
    print("\n=== KNIHY ===")
    print("1. Pridanie knihy")
    print("2. Výmaz 1 kópie knihy")
    print("3. Výmaz celej knihy")
    print("4. Zobrazenie zoznamu kníh")
    print("5. Vyhľadávanie knihy")
    print("0. Späť")

#----------------------------------------------------------------------------------------------------------------------#

def show_books_search_menu():
    print("\n=== VYHĽADÁVANIE KNIHY ===")
    print("1. Podľa názvu")
    print("2. Podľa autora")
    print("3. Podľa žánru")
    print("4. Podľa ID")
    print("0. Späť")

#----------------------------------------------------------------------------------------------------------------------#

def show_members_menu():
    print("\n=== ČLENOVIA ===")
    print("1. Pridanie člena")
    print("2. Zmazanie člena")
    print("3. Zobrazenie zoznamu členov")
    print("0. Späť")

#----------------------------------------------------------------------------------------------------------------------#

def show_loans_menu():
    print("\n=== VÝPOŽIČKY ===")
    print("1. Vypožičať knihu")
    print("2. Vrátiť knihu")
    print("3. Zobrazenie všetkých výpožičiek")
    print("4. Zobrazenie výpožičiek podľa člena")
    print("0. Späť")

#----------------------------------------------------------------------------------------------------------------------#

def books_search_menu():
    while True:
        show_books_search_menu()
        choice = input("Vyber možnosť: ")

        if choice == "1":
            title = input("Zadaj názov knihy, alebo jeho časť: ")
            result = search_books_by_title(title)

            if not result:
                print("Nenašli sa žiadne knihy.")
            else:
                for book in result:
                    print_book(book)

            input("\nStlač Enter pre pokračovanie...")

        elif choice == "2":
            author = input("Zadaj meno autora, alebo jeho časť: ")
            result = search_books_by_author(author)

            if not result:
                print(f"Nenašli sa žiadne knihy od autora {author}.")
            else:
                for book in result:
                    print_book(book)

            input("\nStlač Enter pre pokračovanie...")

        elif choice == "3":
            genre = input("Zadaj názov žánru: ")
            result = search_books_by_genre(genre)

            if not result:
                print(f"Nenašli sa žiadne knihy zo žánru {genre}.")
            else:
                print(f"\n--- Knihy zo žánru {genre} ---")
                for book in result:
                    print_book(book)

            input("\nStlač Enter pre pokračovanie...")

        elif choice == "4":
            book_id = int(input("Zadaj ID knihy: "))
            result = get_book_by_id(book_id)

            if result is None:
                print("Kniha neexistuje.")
            else:
                print_book(result)

            input("\nStlač Enter pre pokračovanie...")

        elif choice == "0":
            break
        else:
            print("Neplatná voľba.")

#----------------------------------------------------------------------------------------------------------------------#

def books_menu():
    while True:
        show_books_menu()
        choice = input("Vyber možnosť: ")

        if choice == "1":
            title = input("Zadaj názov knihy: ")
            author = input("Zadaj autora: ")
            genre = input("Zadaj žáner: ")
            isbn = input("Zadaj ISBN: ")
            year = int(input("Zadaj rok vydania: "))
            copies = int(input("Zadaj počet kusov: "))

            result = add_book(title, author, genre, isbn, year, copies)

            if result["status"] == "added":
                print(f"Kniha '{result['title']}' bola úspešne pridaná.")
            elif result["status"] == "copies_updated":
                print(
                    f"Kniha '{result['title']}' už existuje. "
                    f"Počet kusov sa zvýšil z {result['old_copies']} na {result['new_copies']}."
                )

            input("\nStlač Enter pre pokračovanie...")

        elif choice == "2":
            book_id = int(input("Zadaj ID knihy, pre ktorú chceš odobrať 1 kópiu z knižnice: "))
            result = remove_book_copy(book_id)

            if result["status"] == "not_found":
                print("Kniha neexistuje.")
            elif result["status"] == "only_one_copy":
                print(f"Kniha '{result['title']}' má poslednú kópiu. Použite možnosť zmazania celej knihy.")
            elif result["status"] == "active_loans":
                print(
                    f"Knihu '{result['title']}' nie je možné odobrať. "
                    f"Aktívne výpožičky: {result['active_loans']}."
                )
            elif result["status"] == "copy_removed":
                print(
                    f"Jedna kópia knihy '{result['title']}' bola odobratá. "
                    f"Nový počet kusov: {result['new_copies']}."
                )

            input("\nStlač Enter pre pokračovanie...")

        elif choice == "3":
            book_id = int(input("Zadaj ID knihy, ktorú chceš úplne odstrániť z knižnice: "))
            result = delete_book(book_id)

            if result["status"] == "not_found":
                print("Kniha neexistuje.")
            elif result["status"] == "deleted":
                print(f"Kniha s ID {book_id} - {result['title']} bola vymazaná.")

            input("\nStlač Enter pre pokračovanie...")

        elif choice == "4":
            books = get_all_books_titles()
            print("\n--- Zoznam kníh ---")

            if not books:
                print("V databáze nie sú žiadne knihy.")
            else:
                for book in books:
                    print(book)

            input("\nStlač Enter pre pokračovanie...")

        elif choice == "5":
            books_search_menu()

        elif choice == "0":
            break
        else:
            print("Neplatná voľba.")

#----------------------------------------------------------------------------------------------------------------------#

def members_menu():
    while True:
        show_members_menu()
        choice = input("Vyber možnosť: ")

        if choice == "1":
            first_name = input("Zadaj krstné meno nového člena: ")
            last_name = input("Zadaj priezvisko nového člena: ")
            email = input("Zadaj email nového člena: ")

            result = add_member(first_name, last_name, email)

            if result["status"] == "email_exists":
                print("Člen s týmto emailom už existuje.")
            elif result["status"] == "added":
                print(f"Člen {result['first_name']} {result['last_name']} bol úspešne pridaný.")

            input("\nStlač Enter pre pokračovanie...")

        elif choice == "2":
            member_id = int(input("Zadaj ID člena, ktorý sa má vymazať zo zoznamu knižnice: "))
            result = delete_member(member_id)

            if result["status"] == "not_found":
                print("Člen neexistuje.")
            elif result["status"] == "has_loans":
                print(
                    f"Člen {result['first_name']} {result['last_name']} má aktívne výpožičky "
                    f"({result['active_loans']}). Nie je možné ho zmazať."
                )
            elif result["status"] == "deleted":
                print(f"Člen {result['first_name']} {result['last_name']} bol vymazaný.")

            input("\nStlač Enter pre pokračovanie...")

        elif choice == "3":
            result = get_all_members()
            print("\n--- Zoznam členov ---")

            if not result:
                print("Žiadni členovia v databáze.")
            else:
                for member in result:
                    print_member(member)

            input("\nStlač Enter pre pokračovanie...")

        elif choice == "0":
            break
        else:
            print("Neplatná voľba.")

#----------------------------------------------------------------------------------------------------------------------#

def loans_menu():
    while True:
        show_loans_menu()
        choice = input("Vyber možnosť: ")

        if choice == "1":
            book_id = int(input("Zadaj ID knihy: "))
            member_id = int(input("Zadaj ID člena: "))

            result = loan_book(book_id, member_id)

            if result["status"] == "book_not_found":
                print("Kniha neexistuje.")
            elif result["status"] == "member_not_found":
                print("Člen neexistuje.")
            elif result["status"] == "not_available":
                print(f"Kniha '{result['title']}' momentálne nie je dostupná.")
            elif result["status"] == "loan_created":
                print(f"Kniha '{result['title']}' bola úspešne požičaná členovi {result['member_name']}.")

            input("\nStlač Enter pre pokračovanie...")

        elif choice == "2":
            loan_id = int(input("Zadaj ID výpožičky, ktorú chceš vrátiť: "))
            result = return_book(loan_id)

            if result["status"] == "not_found":
                print("Výpožička neexistuje.")
            elif result["status"] == "already_returned":
                print(f"Kniha '{result['title']}' už bola vrátená dňa {result['return_date']}.")
            elif result["status"] == "returned":
                print(f"Kniha '{result['title']}' bola úspešne vrátená.")

            input("\nStlač Enter pre pokračovanie...")

        elif choice == "3":
            result = get_all_loans()
            print("\n--- Zoznam výpožičiek ---")

            if not result:
                print("Žiadne výpožičky v databáze.")
            else:
                for loan in result:
                    print_loan(loan)

            input("\nStlač Enter pre pokračovanie...")

        elif choice == "4":
            member_id = int(input("Zadaj ID člena: "))
            result = get_loans_by_member(member_id)

            if result is None:
                print("Člen neexistuje.")
            elif not result:
                print("Člen nemá žiadne výpožičky.")
            else:
                for loan in result:
                    status = "Aktívna" if loan["return_date"] is None else f"Vrátená: {loan['return_date']}"
                    print(
                        f"Loan ID: {loan['loan_id']} | "
                        f"Kniha: {loan['title']} | "
                        f"Požičaná: {loan['loan_date']} | "
                        f"Termín: {loan['due_date']} | "
                        f"Stav: {status}"
                    )

            input("\nStlač Enter pre pokračovanie...")

        elif choice == "0":
            break
        else:
            print("Neplatná voľba.")

#----------------------------------------------------------------------------------------------------------------------#

def run_ui():
    while True:
        show_main_menu()
        choice = input("Vyber možnosť: ")

        if choice == "1":
            books_menu()
        elif choice == "2":
            members_menu()
        elif choice == "3":
            loans_menu()
        elif choice == "0":
            print("Program sa ukončuje.")
            break
        else:
            print("Neplatná voľba.")