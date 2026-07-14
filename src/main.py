# Задание 14.1 Введение в ООП
class Product:
    """Класс представляющий название, описание, цену и количество штук товара"""

    name: str
    description: str
    __price: float
    quantity: int

    def __init__(self, name, description, price, quantity):
        self.name = name
        self.description = description
        self.__price = price
        self.quantity = quantity

    def __str__(self):
        return f'{self.name}, {self.__price} руб. Остаток: {self.quantity} шт.'

    @property
    def price(self):
        """Возвращает текущую цену товара"""
        return self.__price

    @price.setter
    def price(self, value):
        """Устанавливает новую цену товара. Если новая цена ниже предыдущей, то
        то выводится сообщение с вопросом 'Понизить цену? Если цена равна или ниже
        нуля, то выводится сообщение 'Цена не должна быть нулевая или отрицательная'
        """
        if value <= 0:
            print("Цена не должна быть нулевая или отрицательная")
            return
        new_price = input('Понизить цену? y/n ')
        if new_price == 'y':
            self.__price = value

    def __add__(self, other):
        return self.price * self.quantity + other.price * other.quantity


    @classmethod
    def new_product(cls, data, products=None):
        """Возвращает список строк с информацией о товарах в категории."""

        if products is None:
            return cls(data['name'], data['description'], data['price'], data['quantity'])

        for p in products:
            if p.name == data['name']:
                p.quantity += data['quantity']
                if p.__price < data['price']:
                    p.__price = data['price']

        product = cls(data["name"], data["description"], data["price"], data["quantity"])
        products.append(product)
        return product

class Category:
    """Класс представляющий название и описание категории товаров, а также список товаров входящих в категорию"""

    name: str
    description: str
    __products: list

    category_count = 0
    product_count = 0

    def __init__(self, name, description, products):
        self.name = name
        self.description = description
        self.__products = products
        Category.category_count += 1  # Общее количество созданных категорий
        Category.product_count += len(products)  # Общее количество созданных продуктов


    def __str__(self):
        total_pieces = sum(p.quantity for p in self.__products)
        return f'{self.name}, количество продуктов: {total_pieces} шт.'

    @property
    def products(self):
        product_list = ''
        for product in self.__products:
            product_list += f'{product}\n'
        return product_list

    def add_product(self, new_product):
        self.__products.append(new_product)
        Category.product_count += 1

    def iter_products(self):
        return iter(self.__products)

    def __iter__(self):
        return self.iter_products()


class ProductsOfTheCategory:

    def __init__(self, category_obj):
        self.category_obj = iter(category_obj)

    def __iter__(self):
        return self

    def __next__(self):
        return next(self.category_obj)




product1 = Product("Samsung Galaxy S23 Ultra", "256GB, Серый цвет, 200MP камера", 180000.0, 5)
product2 = Product("Iphone 15", "512GB, Gray space", 210000.0, 8)
product3 = Product("Xiaomi Redmi Note 11", "1024GB, Синий", 31000.0, 14)

category1 = Category(
    "Смартфоны",
    "Смартфоны, как средство не только коммуникации, но и получения дополнительных функций для удобства жизни",
    [product1, product2, product3],
)
product4 = Product('55" QLED 4K', "Фоновая подсветка", 10, 7)
category2 = Category(
    "Телевизоры",
    "Современный телевизор, который позволяет наслаждаться просмотром, станет вашим другом и помощником",
    [product4],
)


if __name__ == "__main__":
    iterator = ProductsOfTheCategory(category1)

    for task in iterator:
        print(task)
    print(category2)
    print(product2)
    print(category1.products)
    print(product1.name)
    print(product1.description)
    product1.price = 1
    print(product1.price)
    product4.price = -4
    print(product4.price)

    print(product1.quantity)

    print(product2.name)
    print(product2.description)

    print(product2.quantity)

    print(product3.name)
    print(product3.description)

    print(product3.quantity)

    print(category1.name == "Смартфоны")
    print(category1.description)
    print(len(category1.products))
    print(category1.category_count)


    print(category2.name)
    print(category2.description)
    print(len(category2.products))
    print(category2.products)

    print(Category.category_count)
    category2.add_product(Product('Айфон', 'Не для нищих', 250.0, 1))
    print(category2.category_count)
    print(category2.products)
    print(product4.name)

    Product.new_product({
        "name": "Samsung",
        "description": "256GB",
        "price": 180000,
        "quantity": 5
    })



    products = []

    Product.new_product(
        {"name": "Samsung", "description": "256GB", "price": 180000, "quantity": 5},
        products
    )

    Product.new_product(
        {"name": "Samsung", "description": "256GB", "price": 190000, "quantity": 2},
        products
    )

    print(products[0].name)  # Samsung
    print(products[0].quantity)  # 7

    print(category2.products)

    c = product1 + product2
    print(c)
