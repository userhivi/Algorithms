class Device:
    discount = 0

    def __init__(self, name, brand, price, count=1):
        self.name = name
        self.brand = brand
        self.price = price
        self.count = count

    def final_price(self):
        return self.price * (100 - Device.discount) // 100

    def __str__(self):
        return f"{self.name} {self.brand} — {self.final_price()} руб., {self.count} шт."


class Store:
    def __init__(self, name):
        self.name = name
        self.devices = []

    def add(self, device):
        self.devices.append(device)

    def find(self, name):
        for d in self.devices:
            if d.name == name:
                return d
        return None

    def sell(self, name, count=1):
        device = self.find(name)
        if device is None:
            raise ValueError(f"товара «{name}» нет в магазине")
        if device.count < count:
            raise ValueError(f"«{name}»: в наличии только {device.count} шт.")
        device.count -= count
        return device.final_price() * count

    def in_stock(self):
        return [d for d in self.devices if d.count > 0]

    def transfer(self, name, other):
        device = self.find(name)
        if device is None:
            raise ValueError(f"товара «{name}» нет в магазине")
        self.devices.remove(device)
        other.add(device)

    def __str__(self):
        return f"{self.name}: товаров {len(self.devices)}"


store = Store("ТехноМир")
store.add(Device("Смартфон", "Samsung", 30000, 5))
store.add(Device("Ноутбук", "Lenovo", 65000, 2))
store.add(Device("Наушники", "Sony", 8000, 10))
store.add(Device("Телевизор", "LG", 45000, 3))
store.add(Device("Планшет", "Apple", 55000))

print(store)
print()
print("Товары по цене:")
for d in sorted(store.devices, key=lambda d: d.price):
    print("  " + str(d))
print()
print("Товары по бренду:")
for d in sorted(store.devices, key=lambda d: d.brand):
    print("  " + str(d))
print()

summa = store.sell("Наушники", 3)
print(f"Продали наушники, к оплате: {summa} руб.")
summa = store.sell("Планшет")
print(f"Продали планшет, к оплате: {summa} руб.")
print()

try:
    store.sell("Планшет")
except ValueError as e:
    print("Ошибка:", e)
try:
    store.sell("Фотоаппарат")
except ValueError as e:
    print("Ошибка:", e)
print()

print("В наличии:")
for d in sorted(store.in_stock(), key=lambda d: d.name):
    print("  " + str(d))
print()

Device.discount = 20
print("Чёрная пятница, скидка 20%")
summa = store.sell("Смартфон", 2)
print(f"Продали два смартфона, к оплате: {summa} руб.")
print()

branch = Store("ТехноМир на Ленина")
store.transfer("Телевизор", branch)
print(store)
print(branch)
for d in branch.devices:
    print("  " + str(d))