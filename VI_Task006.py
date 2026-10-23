from math import *
name = input('Введите имя кассира: ')
print(f'Здравствуйте, {name}! Касса открыта')

prices = {'хлеб': 50, 'молоко': 90, 'сыр': 400, 'яблоки': 120, 'кофе': 350}
list_of_purchases = []
unique_goods = set()

def print_menu(prices):
    print('Товары в продаже:')
    for key, value in prices.items():
        print(f'{key} - {value} руб.')

def ask_quantity(product):
    amount = input(f'Сколько «{product}»? ')
    return int(amount)

def item_cost(price, quantity):
    return price * quantity

def print_receipt(mas):
    result = 0
    print('--- Чек ---')
    for i in range(len(mas)):
        print(f'{i+1}. {mas[i][0]} × {mas[i][1]} = {mas[i][2]} руб.')
        result += mas[i][2]
    print(f'Сумма: {result} руб.')
    return result

def apply_discount(total, card=False):
    discount = 0
    if card:
        discount = total * 0.1
    elif total >= 1000:
        discount = total * 0.05
    discount = int(floor(discount))
    return discount, total - discount

print_menu(prices)

while True:
    good = input('Товар (или "оплата", чтобы перейти к оплате): ').lower().strip()
    if good == 'оплата':
        break
    if good in prices:
        unique_goods.add(good)
        amount = ask_quantity(good)
        price = item_cost(prices[good], amount)
        tuple_of_purchases = (good, amount, price)
        print(f'Добавлено: {tuple_of_purchases[0]} × {tuple_of_purchases[1]} = {tuple_of_purchases[2]} руб.')
        list_of_purchases.append(tuple_of_purchases)
    else:
        print(f'Товара «{good}» нет в продаже')

is_card = input('Есть карта магазина? (да/нет): ').lower()
is_card_boolean = False
if is_card == 'да':
    is_card_boolean = True


result_without_discount = print_receipt(list_of_purchases)
discount, result_with_discount = apply_discount(result_without_discount, card = is_card_boolean)

print(f'Скидка: {discount} руб.')
print(f'К оплате: {result_with_discount} руб.')
print(f'Разных товаров в чеке: {len(unique_goods)}')
print(f'Спасибо за работу, {name}!')