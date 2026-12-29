from ecommerce.products import Product
from ecommerce.cart import Cart
from ecommerce.orders import Order
import pytest


def test_order_creation():
    product = Product(
        product_id=1,
        name="Laptop",
        description="Gaming laptop",
        price=1000,
        discount_percent=20,
        stock=5
    )

    cart = Cart()
    cart.add_product(product, 2)
    order = Order(cart)

    assert order.status == "pending"
    assert order.total_price == 1600
    assert product.stock == 3
    assert len(cart.items) == 0
    assert len(order.items) == 1
    assert order.order_id > 0
    assert order.items[0]["product_id"] == 1
    assert order.items[0]["name"] == "Laptop"
    assert order.items[0]["price"] == 800
    assert order.items[0]["quantity"] == 2
def test_order_insufficient_stock():
    product = Product(
        product_id=1,
        name="Laptop",
        description="Gaming laptop",
        price=1000,
        discount_percent=20,
        stock=2
    )
    cart = Cart()
    cart.add_product(product, 2)
    product.stock = 1
def test_update_status():
    product = Product(
        product_id=1,
        name="Laptop",
        description="Gaming laptop",
        price=1000,
        discount_percent=0,
        stock=5
    )
    cart = Cart()
    cart.add_product(product, 1)
    order = Order(cart)
    assert order.update_status("paid") == "paid"
    assert order.status == "paid"
    with pytest.raises(ValueError):
        order.update_status("completed")
