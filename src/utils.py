import json
import os

from src.main import Category, Product


def read_products_json(path: str) -> dict:
    full_path = os.path.abspath(path)
    with open(full_path, "r", encoding="UTF-8") as file:
        data = json.load(file)
    return data


def create_objects_from_json_for_products(products_data):
    products = []
    for product in products_data:
        for i in product["products"]:
            products.append(Product(**i))
    return products


def create_objects_from_json_for_category(product_data):
    category = []
    for i in product_data:
        products = []
        for product in i["products"]:
            products.append(Product(**product))
            i["products"] = products
        category.append(Category(**i))
    return category


if __name__ == "__main__":
    products_data = read_products_json("../data/products.json")
    result_products = create_objects_from_json_for_products(products_data)
    result_category = create_objects_from_json_for_category(products_data)
    print(result_products)
    print(result_products[3].description)
    print()
    print(result_category)
    print(result_category[1].name)
