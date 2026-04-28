from ui import run_ui
from gui import run_gui

def main():
    print("Vyber verziu aplikácie:")
    print("1. Konzolová verzia")
    print("2. GUI verzia")

    choice = input("Tvoja voľba: ")

    if choice == "1":
        run_ui()
    elif choice == "2":
        run_gui()
    else:
        print("Neplatná voľba.")

main()