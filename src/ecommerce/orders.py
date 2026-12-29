from ecommerce.cart import Cart
class Order:
    next_id = 1
    def __init__(self, cart: Cart):
        for item in cart.items:
            product = item["product"]
            quantity = item["quantity"]

            if quantity > product.stock:
                raise ValueError("Недостаточно товара на складе")

        self.order_id = Order.next_id
        Order.next_id += 1
        self.status = "pending"

        self.items = []

        for item in cart.items:
            product = item["product"]
            quantity = item["quantity"]

            self.items.append({
                "product_id": product.product_id,
                "name": product.name,
                "price": product.get_final_price(),
                "quantity": quantity
            })

        self.total_price = cart.get_total()

        for item in cart.items:
            product = item["product"]
            quantity = item["quantity"]
            product.stock -= quantity
        cart.clear()
    def update_status(self, new_status:str) -> str:
        if new_status not in ["pending", "paid", "shipped", "cancelled"]:
            raise ValueError("не правильное значнеие new_status")
        else:
            self.status = new_status
        return self.status    

