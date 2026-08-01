import pytest

from src.main import (Product, Category, ProductsOfTheCategory, Smartphone,
                      LawnGrass, MixinLog, product1, product2, product3, product4, s1, s2,
                      g1, g2)


@pytest.fixture
def product_samsung():
    return Product("Samsung Galaxy S23 Ultra", "256GB, Серый цвет, 200MP камера", 180000.0, 5)

@pytest.fixture
def product_iphone():
    return Product("Iphone 15", "512GB, Gray space", 210000.0, 8)

def test_product_samsung(product_samsung, monkeypatch, capsys):
    assert product_samsung.name == "Samsung Galaxy S23 Ultra"
    assert product_samsung.description == "256GB, Серый цвет, 200MP камера"
    assert  product_samsung.price == 180000.0
    assert  product_samsung.quantity == 5

    product_samsung.price = 0
    out = capsys.readouterr().out
    assert "Цена не должна быть нулевая или отрицательная" in out
    assert product_samsung.price == 180000.0

    monkeypatch.setattr("builtins.input", lambda _: "y")
    product_samsung.price = 170000.0
    assert product_samsung.price == 170000.0

    assert str(product_samsung) == 'Samsung Galaxy S23 Ultra, 170000.0 руб. Остаток: 5 шт.'

def test_product_iphone(product_iphone, monkeypatch, capsys):
    assert product_iphone.name == "Iphone 15"
    assert product_iphone.description == "512GB, Gray space"
    assert product_iphone.price == 210000.0
    assert product_iphone.quantity == 8

    product_iphone.price = 0
    out = capsys.readouterr().out
    assert "Цена не должна быть нулевая или отрицательная" in out
    assert product_iphone.price == 210000.0

    monkeypatch.setattr("builtins.input", lambda _: "y")
    product_iphone.price = 170000.0
    assert product_iphone.price == 170000.0

    assert str(product_iphone) == 'Iphone 15, 170000.0 руб. Остаток: 8 шт.'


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

    assert (category_smartphones.products ==
            'Samsung Galaxy S23 Ultra, 180000.0. Остаток: 5 шт.\n', 'Iphone 15, 210000.0. Остаток: 8 шт.\n',
             'Xiaomi Redmi Note 11, 31000.0. Остаток: 14 шт.\n')
    category_smartphones.add_product(s1)
    assert (category_smartphones.products == 'Samsung Galaxy S23 Ultra, 180000.0 руб. Остаток: 5 шт.\n',
                                                'Iphone 15, 210000.0 руб. Остаток: 8 шт.\n',
                                                'Xiaomi Redmi Note 11, 31000.0 руб. Остаток: 14 шт.\n',
                                                'iPhone 15, 75000 руб. Остаток: 2 шт.\n')
    assert str(category_smartphones) == 'Смартфоны, количество продуктов: 29 шт.'

def test_category_tv(category_tv):
    assert  category_tv.name == "Телевизоры"
    assert  category_tv.description == ("Современный телевизор, который позволяет наслаждаться просмотром, "
                                        "станет вашим другом и помощником")

    assert category_tv.products == '55" QLED 4K, 10 руб. Остаток: 7 шт.\n'

    category_tv.add_product(Product('Айфон', 'Не для нищих', 250.0, 2))
    assert (category_tv.products == '55" QLED 4K, 10. Остаток: 7 шт.\n',
        'Айфон, 250.0. Остаток: 1 шт.\n')

    assert str(category_tv) == 'Телевизоры, количество продуктов: 9 шт.'

def test_category_count():
    assert Category.category_count == 4

def test_add_product(product_iphone, product_samsung):
    assert product_samsung + product_iphone == 2580000.0
    assert s1 + s2 == 218000
    assert g1 + g2 == 22100

    with pytest.raises(TypeError) as exc_info:
        _ = s1 + g2

    assert str(exc_info.value) == 'Складывать товары можно только одной категории'

    with pytest.raises(TypeError) as exc_info:
        _ = g1 + s2

    assert str(exc_info.value) == 'Складывать товары можно только одной категории'


def test_product_of_the_category(category_smartphones):
    iterator = ProductsOfTheCategory(category_smartphones)

    result = ' '.join(str(item) for item in iterator)

    expected = (
        'Samsung Galaxy S23 Ultra, 180000.0 руб. Остаток: 5 шт. '
        'Iphone 15, 210000.0 руб. Остаток: 8 шт. '
        'Xiaomi Redmi Note 11, 31000.0 руб. Остаток: 14 шт.'
    )

    assert result == expected


def test_mixin_log_prints_repr(capsys):
    obj = Smartphone(
        name="iPhone 15",
        description="Смартфон Apple",
        price=75000,
        quantity=2,
        efficiency=95,
        model="A3090",
        memory=256,
        color="black",
    )

    captured = capsys.readouterr()
    out = captured.out.strip()

    expected_repr = repr(obj)
    assert out == expected_repr

@pytest.fixture
def empty_category():
    return Category("Смартфоны",
                    "Смартфоны, как средство не только коммуникации,"
                    " но и получения дополнительных функций для удобства жизни",
                    [])

def test_average_price_of_all_products(category_tv, category_smartphones, empty_category):
    assert category_tv.average_price_of_all_products() == 10.0
    assert category_smartphones.average_price_of_all_products() == 140333.33333333334
    assert empty_category.average_price_of_all_products() == 0

