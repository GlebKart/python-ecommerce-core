from __future__ import annotations
from ecommerce.products import Product
class Cart:
    def __init__(self):
        self.items = []
    def add_product(self,product: Product,quantity: int) -> Cart:
        if type(quantity) is not int:
            raise TypeError("Неверное значение количества товара")
        if quantity <= 0:
            raise ValueError("Количество товара не может быть 0 или меньше")
        for item in self.items:
            if product.product_id == item["product"].product_id:
                available = product.stock - item["quantity"]
                if available <= 0:
                    print("Товар закончился")
                    return self
                if quantity > available:
                    print(f"Доступно только {available} товаров")
                item["quantity"] += min(quantity,available)
                return self
        if product.stock == 0:
            print("Товары закончились")
            return self
        if quantity <= product.stock:
            self.items.append({"product": product,"quantity": quantity})
        if quantity > product.stock:
            print(f"Возможно добавить только {min(quantity, product.stock)} товаров")
            self.items.append({"product": product,"quantity": min(quantity, product.stock)})
        return self
    def remove_product(self,product:Product,quantity: int) -> Cart:
        if type(quantity) is not int:
            raise TypeError("Неверное значение количества товара")
        if quantity <= 0:
            raise ValueError("Количество товара не может быть 0 или меньше")
        for i,item in enumerate(self.items):
            if item["product"].name == product.name:
                if quantity >= item["quantity"]:
                    self.items.pop(i)
                else:
                    item["quantity"] -= quantity
        return self
    def get_total(self) -> float:
        result = 0
        for item in self.items:
            product = item["product"]
            quantity = item["quantity"]
            result += product.get_final_price() * quantity
        return result


    def clear(self) -> Cart:
        self.items.clear()
        return self