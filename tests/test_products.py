from ecommerce.products import Product
import pytest
def test_product_creation():
    product = Product(product_id=1, name = "laptop", description="Gaming laptop", price=1000,discount_percent=15.5,stock=5)
    assert product.price == 1000
    assert product.product_id == 1
    assert product.name == 'laptop'
    assert product.description == "Gaming laptop"
    assert product.discount_percent == 15.5
    assert product.stock == 5
def test_product_negative_price():
    with pytest.raises(ValueError):
        Product(product_id=1, name = "laptop", description="Gaming laptop", price=-1000,discount_percent=15.5,stock=5)
def test_product_invalid_discount():
    with pytest.raises(ValueError):
            Product(product_id=1, name = "laptop", description="Gaming laptop", price=1000,discount_percent=110.1,stock=5)
def test_product_negative_stock():
    with pytest.raises(ValueError):
        Product(product_id=1, name = "laptop", description="Gaming laptop", price=1000,discount_percent=15.5,stock=-5)
def  test_product_stock_wrong_type():
    with pytest.raises(TypeError):
        Product(product_id=1, name = "laptop", description="Gaming laptop", price=1000,discount_percent=15.5,stock="five")
def test_product_final_price():
    product = Product(
    product_id=1,
    name="Laptop",
    description="Gaming laptop",
    price=1000,
    discount_percent=15.5,
    stock=5
)
    assert product.get_final_price() == 845
def test_product_zero_discount():
    product = Product(
        product_id=1,
        name="Laptop",
        description="Gaming laptop",
        price=1000,
        discount_percent=0,
        stock=5
    )
    assert product.get_final_price() == 1000
def test_product_full_discount():
    product = Product(
            product_id=1,
            name="Laptop",
            description="Gaming laptop",
            price=1000,
            discount_percent=100,
            stock=5
    )
    assert product.get_final_price() == 0
def  test_product_invalid_id():
    with pytest.raises(ValueError):
        Product(product_id=0, name = "laptop", description="Gaming laptop", price=1000,discount_percent=15.5,stock=5)
def test_product_id_float():
    with pytest.raises(TypeError):
            Product(product_id=1.1, name = "laptop", description="Gaming laptop", price=1000,discount_percent=15.5,stock=5)
def test_product_id_string():
    with pytest.raises(TypeError):
        Product(product_id="one", name = "laptop", description="Gaming laptop", price=1000,discount_percent=15.5,stock=5)
def test_product_id_bool():
    with pytest.raises(TypeError):
            Product(product_id=True, name = "laptop", description="Gaming laptop", price=1000,discount_percent=15.5,stock=5)
def test_product_invalid_name_type():
    with pytest.raises(TypeError):
        Product(product_id=1, name = 123, description="Gaming laptop", price=1000,discount_percent=15.5,stock=5)
def test_product_empty_name():
    with pytest.raises(ValueError):
            Product(product_id=1, name = "", description="Gaming laptop", price=1000,discount_percent=15.5,stock=5) 
def test_product_whitespace_name():
    with pytest.raises(ValueError):
        Product(product_id=1, name = "   ", description="Gaming laptop", price=1000,discount_percent=15.5,stock=5)
def test_product_invalid_description_type():
    with pytest.raises(TypeError):
            Product(product_id=1, name = "laptop", description=770, price=1000,discount_percent=15.5,stock=5)
def test_product_empty_description():
    with pytest.raises(ValueError):
            Product(product_id=1, name = "laptop", description="", price=1000,discount_percent=15.5,stock=5)
def test_product_whitespace_description():
    with pytest.raises(ValueError):
            Product(product_id=1, name = "laptop", description="        ", price=1000,discount_percent=15.5,stock=5)
def test_product_price_string():
    with pytest.raises(TypeError):
        Product(product_id=1, name = "laptop", description="Gaming laptop", price="1000",discount_percent=15.5,stock=5)
def test_product_price_bool():
    with pytest.raises(TypeError):
            Product(product_id=1, name = "laptop", description="Gaming laptop", price=True,discount_percent=15.5,stock=5)
def test_product_price_float():
    product = Product(
                product_id=1,
                name="Laptop",
                description="Gaming laptop",
                price=888.1,
                discount_percent=100,
                stock=5
    )
    assert product.price == 888.1
def test_product_price_int():
    product = Product(
                product_id=1,
                name="Laptop",
                description="Gaming laptop",
                price=1000,
                discount_percent=100,
                stock=5
    )
    assert product.price == 1000
def test_product_discount_string():
    with pytest.raises(TypeError):
        Product(product_id=1, name = "laptop", description="Gaming laptop", price=1000,discount_percent="100",stock=5)
def test_product_discount_bool():
    with pytest.raises(TypeError):
        Product(product_id=1, name = "laptop", description="Gaming laptop", price=1000,discount_percent=True,stock=5) 
def test_product_stock_bool():
    with pytest.raises(TypeError):
        Product(product_id=1, name = "laptop", description="Gaming laptop", price=1000,discount_percent=15.5,stock=True)
def test_product_price_update():
    product = Product(
                    product_id=1,
                    name="Laptop",
                    description="Gaming laptop",
                    price=1000,
                    discount_percent=100,
                    stock=5
        )
    product.price = 1500
    assert product.price == 1500
def test_product_price_update_invalid():
    product = Product(
                        product_id=1,
                        name="Laptop",
                        description="Gaming laptop",
                        price=1000,
                        discount_percent=100,
                        stock=5
            )
    with pytest.raises(ValueError):
         product.price = -100
    assert product.price == 1000
def test_product_discount_update():
     product = Product(
                     product_id=1,
                     name="Laptop",
                     description="Gaming laptop",
                     price=888.1,
                     discount_percent=10,
                     stock=5
         )
     product.discount_percent = 5
     assert product.discount_percent == 5
def test_product_discount_update_invalid():
    product = Product(
                    product_id=1,
                    name="Laptop",
                    description="Gaming laptop",
                    price=1000,
                    discount_percent=50,
                    stock=5
        )
    with pytest.raises(ValueError):
        product.discount_percent = 110
    assert product.discount_percent == 50
def test_product_stock_update():
    product = Product(
                        product_id=1,
                        name="Laptop",
                        description="Gaming laptop",
                        price=1000,
                        discount_percent=50,
                        stock=5
            )
    product.stock = 10
    assert product.stock == 10
def test_product_stock_update_invalid():
    product = Product(
                    product_id=1,
                    name="Laptop",
                    description="Gaming laptop",
                    price=1000,
                    discount_percent=50,
                    stock=5
                )
    with pytest.raises(ValueError):
        product.stock = -1
    assert product.stock == 5
def test_product_stock_update_wrong_type():
    product = Product(
                    product_id=1,
                    name="Laptop",
                    description="Gaming laptop",
                    price=1000,
                    discount_percent=100,
                    stock=15
            )
    with pytest.raises(TypeError):
        product.stock = "nine"
    assert product.stock == 15
def test_product_zero_stock():
    product = Product(
                    product_id=1,
                    name="Laptop",
                    description="Gaming laptop",
                    price=1000,
                    discount_percent=100,
                    stock=15
                )
    product.stock = 0
    assert product.stock == 0
     

    
     
         
    
    