from ecommerce.cart import Cart
from ecommerce.products import Product
import pytest
def test_cart_creation():
    cart = Cart()
    assert cart.items == []
def test_add_product():
    product = Product(
        product_id=1,
        name="Laptop",
        description="Gaming laptop",
        price=1000,
        discount_percent=15.5,
        stock=5
    )
    cart = Cart()
    cart.add_product(product,2)
    assert len(cart.items) == 1
    assert product == cart.items[0]["product"]
    assert cart.items[0]["quantity"] == 2
def test_add_existing_product():
    product = Product(
            product_id=1,
            name="Laptop",
            description="Gaming laptop",
            price=1000,
            discount_percent=15.5,
            stock=5
        )
    cart = Cart()
    cart.add_product(product,2)
    cart.add_product(product,1)
    assert len(cart.items) == 1
    assert product == cart.items[0]["product"]
    assert cart.items[0]["quantity"] == 3
def test_add_product_stock_limit():
    product = Product(
            product_id=1,
            name="Laptop",
            description="Gaming laptop",
            price=1000,
            discount_percent=15.5,
            stock=5
            )
    cart = Cart()
    cart.add_product(product,4)
    cart.add_product(product,3)
    assert cart.items[0]["quantity"] == 5
def test_add_product_zero_stock():
    product = Product(
                product_id=1,
                name="Laptop",
                description="Gaming laptop",
                price=1000,
                discount_percent=15.5,
                stock=0
                )
    cart = Cart()
    cart.add_product(product,1)
    assert cart.items == []
def test_add_product_zero_quantity():
    product = Product(
        product_id=1,
        name="Laptop",
        description="Gaming laptop",
        price=1000,
        discount_percent=15.5,
        stock=5
    )
    cart = Cart()

    with pytest.raises(ValueError):
        cart.add_product(product, 0)
def test_add_product_negative_quantity():
    product = Product(
            product_id=1,
            name="Laptop",
            description="Gaming laptop",
            price=1000,
            discount_percent=15.5,
            stock=5
        )
    cart = Cart()
    with pytest.raises(ValueError):
        cart.add_product(product,-1)
def test_remove_product():
        product = Product(
                product_id=1,
                name="Laptop",
                description="Gaming laptop",
                price=1000,
                discount_percent=15.5,
                stock=5
            )
        cart = Cart()
        cart.add_product(product,3)
        cart.remove_product(product,1)
        assert cart.items[0]["quantity"] == 2
        assert len(cart.items) == 1
def test_remove_product_completely():
    product = Product(
                    product_id=1,
                    name="Laptop",
                    description="Gaming laptop",
                    price=1000,
                    discount_percent=15.5,
                    stock=5
                )
    cart = Cart()
    cart.add_product(product,3)
    cart.remove_product(product,3)
    assert cart.items == []
def test_remove_missing_product():
    product1 = Product(
                        product_id=1,
                        name="Laptop",
                        description="Gaming laptop",
                        price=1000,
                        discount_percent=15.5,
                        stock=5
                    )
    product2 = Product(
                            product_id=2,
                            name="Mouse",
                            description="Gaming mouse",
                            price=1000,
                            discount_percent=15.5,
                            stock=5
                        )
    cart = Cart()
    cart.add_product(product1, 3)
    cart.remove_product(product2, 3)
    assert len(cart.items) == 1
    assert cart.items[0]["product"] == product1
    assert cart.items[0]["quantity"] == 3
def test_get_total():
    product = Product(
                            product_id=1,
                            name="Laptop",
                            description="Gaming laptop",
                            price=1000,
                            discount_percent=20,
                            stock=2
                        )
    cart = Cart()
    cart.add_product(product,2)
    assert cart.get_total() == 1600
def test_clear():
    product = Product(
                                product_id=1,
                                name="Laptop",
                                description="Gaming laptop",
                                price=1000,
                                discount_percent=20,
                                stock=2
                            )
    cart = Cart()
    cart.add_product(product,2)
    cart.clear()
    assert len(cart.items) == 0