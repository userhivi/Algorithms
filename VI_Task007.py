def load_catalog(filename):
    catalog = {}

    try:
        with open(filename, 'r', encoding = 'utf-8') as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue
                parts = line.split(';')
                id_str, title, price_str, quantity_str = parts

                try:
                    book_id = int(id_str)
                    price = int(price_str)
                    quantity = int(quantity_str)
                except ValueError:
                    print(f'Ошибка! id, цена или количество не являются целыми числами: {line}')
                    continue
                catalog[book_id] = (title, price, quantity)

    except FileNotFoundError:
        print(f'Ошибка! Файл {filename} не найден')
        return {}
    return catalog

def save_catalog(filename, catalog):
    try:
        with open(filename, 'w', encoding='utf-8') as file:
            for book_id, book_data in catalog.items():
                title, price, quantity = book_data
                line = f'{book_id};{title};{price};{quantity}\n'
                file.write(line)
    except OSError:
        print(f'Ошибка! файл нельзя записать')

def print_catalog(catalog):
    for key, value in catalog.items():
        if catalog == {}:
            print('Пустой каталог')
        if value[2] == 0:
            print(f'{key}. {value[0]} — {value[1]} руб., нет в наличии')
        else:
            print(f'{key}. {value[0]} — {value[1]} руб., остаток: {value[2]}')

def add_book(catalog):
    id_input = input('ID новой книги: ')
    title_input = input('Название: ')
    price_input = input('Цена: ')
    quantity_input = input('Количество: ')

    try:
        new_book_id = int(id_input)
        new_price = int(price_input)
        new_quantity = int(quantity_input)
    except ValueError:
        print('Ошибка! ID, цена и количество должны быть целыми числами')
        return False

    if new_book_id in catalog:
        print(f'Ошибка! книга с ID {new_book_id} уже существует')
        return False
    if new_price <= 0:
        print('Ошибка! цена должна быть целым числом больше 0')
        return False
    if new_quantity < 0:
        print('Ошибка! количество не может быть отрицательным')
        return False

    catalog[new_book_id] = (title_input, new_price, new_quantity)

    print(f'Книга «{title_input}» добавлена')
    return True

def delete_book(catalog):
    id_input_delete = input('Введите id книги, которую хотите удалить: ')
    try:
        id_delete = int(id_input_delete)
        if id_delete in  catalog.keys():
            title = catalog[id_delete][0]
            del catalog[id_delete]
            print(f'Книга «{title}» удалена')
            return True
        else:
            print(f'Книги с id {id_delete} нет в каталоге')
            return False
    except ValueError:
        print('Ошибка! ID должны быть целыми числами')
        return False

def change_price(catalog):
    id_input = input('ID книги: ')
    price_input = input('Новая цена: ')

    try:
        id_change = int(id_input)
        price_change = int(price_input)
    except ValueError:
        print('Ошибка! ID и цена должны быть целыми числами')
        return False
    if id_change not in catalog:
        print(f'Ошибка! Книги с ID {id_change} нет в каталоге')
        return False
    if price_change <= 0:
        print('Ошибка! Цена должна быть больше 0')
        return False

    title, old_price, quantity = catalog[id_change]
    catalog[id_change] = (title, price_change, quantity)

    print(f'Цена книги «{title}» изменена на {price_change} руб.')
    return True

def change_quantity(catalog):
    id_input = input('ID книги: ')
    quantity_input = input('Новое количество: ')

    try:
        id_change = int(id_input)
        quantity_change = int(quantity_input)
    except ValueError:
        print('Ошибка! ID и количество должны быть целыми числами')
        return False

    if id_change not in catalog:
        print(f'Ошибка! Книги с ID {id_change} нет в каталоге')
        return False
    if quantity_change < 0:
        print('Ошибка! Количество не может быть отрицательным')
        return False

    title, price, old_quantity = catalog[id_change]
    catalog[id_change] = (title, price, quantity_change)

    print(f'Количество книги «{title}» изменено на {quantity_change}')
    return True

path = r'C:\Users\Vladislav\Downloads\catalog.txt'
info = load_catalog(path)

print("Меню:")
print("1 - показать каталог")
print("2 - добавить книгу")
print("3 - удалить книгу")
print("4 - изменить цену")
print("5 - изменить количество")
print("0 - сохранить и выйти")

while True:
    action_input = input('Выберите пункт: ')

    try:
        action = int(action_input)
    except ValueError:
        print('Ошибка! Пункт меню должен быть целым числом')
        continue

    if action == 0:
        print('До свидания!')
        save_catalog(path, info)
        break
    elif action == 1:
        print_catalog(info)
        continue
    elif action == 2:
        add_book(info)
        continue
    elif action == 3:
        delete_book(info)
        continue
    elif action == 4:
        change_price(info)
        continue
    elif action == 5:
        change_quantity(info)
        continue
    else:
        print('Такого пункта нет в меню')



