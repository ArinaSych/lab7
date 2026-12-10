"""
Лабораторна робота № 7: Читання та запис даних у файли
Варіант 3: Робота з товарами (products.txt)
"""


# демонстраційний блок з шаблону (src/input.txt)
try:
    with open("src/input.txt", "r", encoding="utf-8") as file:
        content = file.read()
        print("Вміст файлу src/input.txt:")
        print(content)
except FileNotFoundError:
    print("Помилка: Файл 'src/input.txt' не знайдено!")
    with open("src/input.txt", "w", encoding="utf-8") as file:
        file.write("Це демонстраційний вміст файлу input.txt.")
    print("Створено новий файл 'src/input.txt'.")
except IOError as e:
    print(f"Помилка читання файлу: {e}")

print("\n" + "="*30 + "\n")

# читання файлу src/products.txt та розрахунок загальної вартості кожного товару
print("Розрахунок вартості товарів:")
try:
    with open("src/products.txt", "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if line:  # перевірка щоб рядок не був порожнім
                parts = line.split(",")
                name = parts[0]
                price = float(parts[1])
                quantity = int(parts[2])
                total_cost = price * quantity
                print(f"{name}. Загальна вартість: {total_cost}")
except FileNotFoundError:
    print("Помилка: Файл src/products.txt не знайдено!")
except ValueError:
    print("Помилка: У файлі src/products.txt некоректні дані (не числа)!")
except IOError as e:
    print(f"Помилка читання: {e}")

print("\n" + "="*30 + "\n")

# запитання про назву товару та запис у src/product_info.txt
target_name = input("Введіть назву товару для пошуку (наприклад, Яблуко): ").strip()
found = False

try:
    with open("src/products.txt", "r", encoding="utf-8") as infile:
        with open("src/product_info.txt", "w", encoding="utf-8") as outfile:
            for line in infile:
                line = line.strip()
                if line:
                    parts = line.split(",")
                    if parts[0].lower() == target_name.lower():
                        outfile.write(f"Назва: {parts[0]}, Ціна: {parts[1]}, Кількість: {parts[2]}")
                        found = True
                        break
    if found:
        print(f"Результати записано у файл 'src/product_info.txt'.")
    else:
        print(f"Товар '{target_name}' не знайдено у файлі.")
except FileNotFoundError:
    print("Файл src/products.txt не знайдено!")
except IOError as e:
    print(f"Помилка при роботі з файлом: {e}")

print("\n" + "="*30 + "\n")

# пошук товару з найменшою ціною
filename = input("Введіть ім'я файлу для пошуку (наприклад, src/products.txt): ").strip()

try:
    with open(filename, "r", encoding="utf-8") as file:
        min_price = float('inf')
        cheapest_product = None
        
        for line in file:
            line = line.strip()
            if line:
                parts = line.split(",")
                name = parts[0]
                price = float(parts[1])
                quantity = parts[2]
                
                if price < min_price:
                    min_price = price
                    cheapest_product = f"{name}, ціна: {price}, кількість: {quantity}"
        
        if cheapest_product:
            print(f"\nТовар з найменшою ціною у файлі '{filename}':")
            print(cheapest_product)
        else:
            print("Файл порожній.")
            
except FileNotFoundError:
    print(f"Помилка: Файл '{filename}' не знайдено!")
except ValueError:
    print("Помилка: Некоректний формат числа (ціни) у файлі!")
except IOError as e:
    print(f"Помилка введення-виведення: {e}")
