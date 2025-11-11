def create_file():
    try:
        with open("TF22_1.txt", "w", encoding="utf-8") as f:
            print("Введіть кілька рядків тексту (для завершення введення натисніть Enter двічі):")
            while True:
                line = input()
                if line == "":
                    break
                f.write(line + "\n")
        print("Файл TF22_1.txt успішно створено.\n")
    except Exception as e:
        print("Помилка при створенні файлу:", e)
def process_file():
    try:
        with open("TF22_1.txt", "r", encoding="utf-8") as f1:
            text = f1.read()
    except FileNotFoundError:
        print("Помилка: файл TF22_1.txt не знайдено!")
        return
    except Exception as e:
        print("Помилка при читанні файлу:", e)
        return
    words = []
    for word in text.replace(",", " ").replace(".", " ").replace("!", " ").replace("?", " ").split():
        if "а" in word.lower():
            words.append(word)
    if not words:
        result = "Слів із символом 'а' не знайдено."
    else:
        max_len = max(len(w) for w in words)
        longest = [w for w in words if len(w) == max_len]
        result = "\n".join(longest)
    try:
        with open("TF22_2.txt", "w", encoding="utf-8") as f2:
            f2.write(result)
        print("Файл TF22_2.txt успішно створено.\n")
    except Exception as e:
        print("Помилка при записі у файл:", e)
def read_result():
    try:
        with open("TF22_2.txt", "r", encoding="utf-8") as f:
            print("Вміст файлу TF22_2.txt:")
            for line in f:
                print(line.strip())
    except FileNotFoundError:
        print("Помилка: файл TF22_2.txt не знайдено!")
    except Exception as e:
        print("Помилка при читанні файлу:", e)
def main():
    while True:
        print("\n=== МЕНЮ ===")
        print("1. Створити файл TF22_1")
        print("2. Обробити файл TF22_1 і створити TF22_2")
        print("3. Показати вміст TF22_2")
        print("0. Вихід")

        choice = input("Оберіть дію: ")

        if choice == "1":
            create_file()
        elif choice == "2":
            process_file()
        elif choice == "3":
            read_result()
        elif choice == "0":
            print("Програму завершено.")
            break
        else:
            print("Невірний вибір. Спробуйте ще раз.\n")
if __name__ == "__main__":
    main()
