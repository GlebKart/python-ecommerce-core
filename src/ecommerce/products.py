class Product:
    def __init__(self, product_id: int, name: str, description: str, price: float, discount_percent: float, stock: int):
        self.price = price
        self.discount_percent = discount_percent
        self.product_id = product_id
        self.name = name
        self.description = description
        self.stock = stock
    @property
    def price(self) -> float:
        return self._price
    @price.setter
    def price(self, value: float | int ) -> None:
        if type(value) not in (int, float):
            raise TypeError("Недопустимое значение новой цены")
        if value < 0:
            raise ValueError("Цена не может быть отрицательной")
        self._price = value
    @property
    def discount_percent(self) -> float:
        return self._discount_percent
    @discount_percent.setter
    def discount_percent(self,discount:float) -> None:
        if type(discount) not in (int,float):
            raise TypeError("Недопустимый тип для скидки")
        if discount < 0 or discount > 100:
            raise ValueError("Скидка не может быть меньше нуля или больше ста")
        self._discount_percent = discount
    @property
    def stock(self) -> int:
        return self._stock
    @stock.setter
    def stock(self,new_stock:int) -> None:
        if type(new_stock) is not int:
            raise TypeError("Товар должен быть целочисленным")
        if new_stock < 0:
            raise ValueError('Товар не может быть отрицательным')
        self._stock = new_stock
    def get_final_price(self) -> float:
        final_price = self.price - (self.price * self.discount_percent) / 100
        return final_price
    @property
    def product_id(self) -> int:
        return self._product_id
    @product_id.setter
    def product_id(self, id: int) -> None:
        if type(id) is not int:
            raise TypeError("ID должен быть целочисленным")
        if id < 1:
            raise ValueError("ID не может быть меньше 1")
        self._product_id = id
    @property
    def name(self) -> str:
        return self._name
    @name.setter
    def name(self, new_name: str) -> None:
        if type(new_name) is not str:
            raise TypeError("Неверный тип нового имени")
        if not new_name.strip():
            raise ValueError("Название товара не может быть пустым")
        self._name = new_name
    @property
    def description(self) -> str:
        return self._description
    @description.setter
    def description(self, new_description:str) -> None:
        if type(new_description) is not str:
            raise TypeError("Неверный тип нового описания")
        if not new_description.strip():
            raise ValueError("Описание не может быть пустым")
        self._description = new_description

        
        
        