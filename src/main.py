from abc import ABC, abstractmethod
from typing import Iterator, List, Optional


class BaseProduct(ABC):
    """Абстрактный класс для Product"""

    @abstractmethod
    def price(self):
        """Возвращает цену продукта."""
        pass

class MixinLog:
    """Миксина для логирования создания объектов"""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        print(repr(self))

    def __repr__(self):
        return f"{self.__class__.__name__}('{self.name}', '{self.description}', '{self.price}', '{self.quantity}',)"


class Product(BaseProduct, MixinLog):
    """Класс представляющий название, описание, цену и количество штук товара"""

    name: str
    description: str
    __price: float
    quantity: int

    def __init__(self, name: str, description: str, price: float, quantity: int):
        self.name = name
        self.description = description
        self.__price = price
        if quantity > 0 :
            self.quantity = quantity
        else:
            raise ValueError('Товар с нулевым количеством не может быть добавлен')
        super().__init__()

    def __str__(self) -> str:
        return f"{self.name}, {self.__price} руб. Остаток: {self.quantity} шт."

    @property
    def price(self) -> float:
        """Возвращает текущую цену товара"""
        return self.__price

    @price.setter
    def price(self, value: float) -> None:
        """Устанавливает новую цену товара. Если новая цена ниже предыдущей, то
        то выводится сообщение с вопросом 'Понизить цену? Если цена равна или ниже
        нуля, то выводится сообщение 'Цена не должна быть нулевая или отрицательная'
        """
        if value <= 0:
            print("Цена не должна быть нулевая или отрицательная")
            return
        new_price = input("Понизить цену? y/n ")
        if new_price == "y":
            self.__price = value

    def __add__(self, other: "Product") -> float:
        if type(self) is not type(other):
            raise TypeError("Складывать товары можно только одной категории")
        return self.price * self.quantity + other.price * other.quantity

    @classmethod
    def new_product(cls, data: dict, products: Optional[List["Product"]] = None):
        """Возвращает список строк с информацией о товарах в категории."""

        if products is None:
            return cls(data["name"], data["description"], data["price"], data["quantity"])

        for p in products:
            if p.name == data["name"]:
                p.quantity += data["quantity"]
                if p.__price < data["price"]:
                    p.__price = data["price"]

        product = cls(data["name"], data["description"], data["price"], data["quantity"])
        products.append(product)
        return product


class Category:
    """Класс представляющий название и описание категории товаров, а также список товаров входящих в категорию"""

    name: str
    description: str
    __products: List[Product]

    category_count = 0
    product_count = 0

    def __init__(self, name: str, description: str, products: List[Product]):
        self.name = name
        self.description = description
        self.__products = products
        Category.category_count += 1  # Общее количество созданных категорий
        Category.product_count += len(products)  # Общее количество созданных продуктов

    def average_price_of_all_products(self):
        try:
            average_price = sum(p.price for p in self.__products) / len(self.__products)
            return average_price
        except  ZeroDivisionError:
            return 0

    def __str__(self) -> str:
        total_pieces = sum(p.quantity for p in self.__products)
        return f"{self.name}, количество продуктов: {total_pieces} шт."

    @property
    def products(self) -> str:
        product_list = ""
        for product in self.__products:
            product_list += f"{product}\n"
        return product_list

    def add_product(self, new_product: Product) -> None:
        if not isinstance(new_product, Product):
            raise TypeError("В категорию можно добавлять только продукты (или их наследников)")
        self.__products.append(new_product)
        Category.product_count += 1

    def iter_products(self) -> Iterator[Product]:
        return iter(self.__products)

    def __iter__(self) -> Iterator[Product]:
        return self.iter_products()


class ProductsOfTheCategory:
    """Итератор по товарам внутри категории"""

    def __init__(self, category_obj: "Category"):
        self.category_obj = iter(category_obj)

    def __iter__(self) -> "ProductsOfTheCategory":
        return self

    def __next__(self) -> "Product":
        return next(self.category_obj)



class Smartphone(Product):
    """Товары категории 'Смартфоны'"""

    def __init__(
        self,
        name: str,
        description: str,
        price: float,
        quantity: int,
        efficiency: int,
        model: str,
        memory: int,
        color: str,
    ):
        super().__init__(name, description, price, quantity)
        self.efficiency = efficiency
        self.model = model
        self.memory = memory
        self.color = color


class LawnGrass(Product):
    """Товары категории 'Трава газонная'"""

    def __init__(
        self,
        name: str,
        description: str,
        price: float,
        quantity: int,
        country: str,
        germination_period: int,
        color: str,
    ):
        super().__init__(name, description, price, quantity)
        self.germination_period = germination_period
        self.country = country
        self.color = color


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

s1 = Smartphone(
    name="iPhone 15",
    description="Смартфон Apple",
    price=75000,
    quantity=2,
    efficiency=95,
    model="A3090",
    memory=256,
    color="black",
)

s2 = Smartphone(
    name="Samsung S24",
    description="Флагман Samsung",
    price=68000,
    quantity=1,
    efficiency=92,
    model="SM-S921",
    memory=128,
    color="silver",
)

# --- пример данных травы ---
g1 = LawnGrass(
    name="Газонная трава",
    description="Травосмесь для участка",
    price=250,
    quantity=50,
    country="Россия",
    germination_period=14,
    color="green",
)

g2 = LawnGrass(
    name="Газонная трава Премиум",
    description="Более густой газон",
    price=320,
    quantity=30,
    country="Россия",
    germination_period=12,
    color="dark green",
)

if __name__ == "__main__":
    print(s1 + s2)
    print(g1 + g2)
    category1.add_product(s1)
    print(category1.products)

    print(category1)
    print()
    f = BaseProduct
    print(s1.quantity)
    print(category1)
    print(category1.average_price_of_all_products())
