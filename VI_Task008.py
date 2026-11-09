def total(*scores):
    return sum(scores)

def parse_line(line):
    name, *parts = line.split()
    if not parts:
        raise ValueError('нет очков')
    scores = [int(x) for x in parts]
    return name, scores

def make_rating(totals):
    return sorted(totals.items(), key=lambda item: (-item[1], item[0]))

def print_rating(rating):
    for i in range(len(rating)):
        print(f'{i + 1}. {rating[i][0]} — {rating[i][1]}')

print('Вводите результаты: имя и очки через пробел. Чтобы закончить, введите «стоп».')

results = {}

while True:
    line = input('> ')
    if line == 'стоп':
        break
    try:
        name, scores = parse_line(line)
    except ValueError as e:
        print(f'Строка пропущена: {e}')
        continue
    results[name] = scores

totals = {}
for name, scores in results.items():
    totals[name] = total(*scores)

rating = make_rating(totals)

print()
print('--- Рейтинг ---')
print_rating(rating)

ten_players = []
for name, scores in results.items():
    if 10 in scores:
        ten_players.append(name)
ten_players.sort()

print()
if ten_players:
    print('Набирали 10 очков:', ', '.join(ten_players))
else:
    print('Набирали 10 очков: таких нет')

print()

n_players = len(rating)
while True:
    answer = input(f'Сколько лучших показать (1-{n_players}): ')
    try:
        k = int(answer)
        if k < 1 or k > n_players:
            raise ValueError(f'нужно число от 1 до {n_players}')
    except ValueError as e:
        print(f'Ошибка: {e}')
        continue
    break

print()
print(f'--- Топ-{k} ---')
print_rating(rating[:k])