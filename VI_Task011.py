from membership import Membership

def main():

    olga = Membership('Ольга', 10)
    print(olga)

    olga.buy(5)
    olga.visit('01.12')
    olga.visit('03.12')
    print(olga)
    print(f'Посещения: {olga.get_log()}')

    ivan = Membership('Иван')
    print(ivan)
    try:
        ivan.visit('04.12')
    except ValueError as e:
        print(f'Ошибка: {e}')
    try:
        ivan.buy(0)
    except ValueError as e:
        print(f'Ошибка: {e}')

    for bad_value in (-3, 'много', 2.5):
        try:
            olga.visits = bad_value
        except ValueError as e:
            print(f'Защита: {e}')
    print(olga)

    try:
        petr = Membership('Пётр', -5)
    except ValueError as e:
        print(f'Абонемент не оформлен: {e}')

    log = olga.get_log()
    log.append('31.12')
    print(f'Посещения: {olga.get_log()}')

    print(olga.check_code('0000'))
    try:
        print(olga.__code)
    except AttributeError as e:
        print(f'Ошибка: {e}')
    print(olga.__dict__)

    olga.change_code('0000', '2024')
    print(olga.check_code('2024'))
    try:
        olga.change_code('0000', '1111')
    except ValueError as e:
        print(f'Ошибка: {e}')
    try:
        olga.change_code('2024', 'abcd')
    except ValueError as e:
        print(f'Ошибка: {e}')

    olga.visits += 2
    print('Подарок от клуба!', olga)

if __name__ == '__main__':
    main()