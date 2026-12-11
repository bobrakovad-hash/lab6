import storage
from models import Book, AudioBook, Library
def main():
    lib = Library()
    for b in storage.load():
        lib.add(b)
    menu = """1 - показать все
2 - добавить
3 - найти
4 - отметить прочитанной
5 - удалить
6 - прочитанные
7 - по жанру
0 - выход"""
    print(menu)
    while True:
        choice = input("\nВыбор: ").strip()
        if choice == "1":
            for b in lib.books:
                print(b)
        elif choice == "2":
            title = input("Название: ")
            author = input("Автор: ")
            year = int(input("Год: "))
            genre = input("Жанр: ")
            if input("Это аудиокнига? (да/нет): ").lower() == "да":
                duration = float(input("Длительность (ч): "))
                lib.add(AudioBook(title, author, year, genre, duration))
            else:
                lib.add(Book(title, author, year, genre))
        elif choice == "3":
            for b in lib.find(input("Что ищем: ")):
                print(b)
        elif choice == "4":
            ok = lib.mark_read(input("Название: "))
            print("Готово" if ok else "Не найдено")
        elif choice == "5":
            ok = lib.delete(input("Название: "))
            print("Удалено" if ok else "Не найдено")
        elif choice == "6":
            for b in lib.read_books():
                print("-", b.title)
        elif choice == "7":
            for t in lib.filter_by_genre(input("Жанр: ")):
                print("-", t)
        elif choice == "0":
            storage.save(lib.books)
            print("Сохранено, пока!")
            break
        else:
            print("Нет такого пункта")
if __name__ == "__main__":
    main()
