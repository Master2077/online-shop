import pytest

from src.main import Product, Category, product1, product2, product3, product4


@pytest.fixture
def product_samsung():
    return Product("Samsung Galaxy S23 Ultra", "256GB, Серый цвет, 200MP камера", 180000.0, 5)

@pytest.fixture
def product_iphone():
    return Product("Iphone 15", "512GB, Gray space", 210000.0, 8)

def test_product_samsung(product_samsung):
    assert product_samsung.name == "Samsung Galaxy S23 Ultra"
    assert product_samsung.description == "256GB, Серый цвет, 200MP камера"
    assert  product_samsung.price == 180000.0
    assert  product_samsung.quantity == 5

def test_product_iphone(product_iphone):
    assert product_iphone.name == "Iphone 15"
    assert product_iphone.description == "512GB, Gray space"
    assert product_iphone.price == 210000.0
    assert product_iphone.quantity == 8


@pytest.fixture
def category_smartphones():
    return Category("Смартфоны",
                         "Смартфоны, как средство не только коммуникации,"
                         " но и получения дополнительных функций для удобства жизни",
                         [product1, product2, product3])

@pytest.fixture
def category_tv():
    return Category("Телевизоры",
                         "Современный телевизор, который позволяет наслаждаться просмотром, станет вашим другом и помощником",
                         [product4])

def test_category_smartphones(category_smartphones):
    assert category_smartphones.name == "Смартфоны"
    assert category_smartphones.description == ("Смартфоны, как средство не только коммуникации, "
                                                "но и получения дополнительных функций для удобства жизни")
    assert category_smartphones.products == [product1, product2, product3]

def test_category_tv(category_tv):
    assert  category_tv.name == "Телевизоры"
    assert  category_tv.description == ("Современный телевизор, который позволяет наслаждаться просмотром, "
                                        "станет вашим другом и помощником")
    assert category_tv.products == [product4]

def test_category_count():
    assert Category.category_count == 4

def test_product_count():
    assert Category.product_count == 8
