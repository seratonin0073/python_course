class Product:
    def __init__(self, name, price, quantity=0, id=None):
        self.__id = id if id is not None else id(self)
        self.__name = name
        self.__price = price
        self.__quantity = quantity

    @property
    def id(self): return self.__id
    
    @property
    def name(self): return self.__name

    @property
    def price(self): return self.__price

    @property
    def quantity(self): return self.__quantity

    def __str__(self):
        return f"id{self.__id} {self.__name}: ${self.__price:.2f} (Quantity: {self.__quantity})"
    
    def restock(self, amount, option="set"):
        if option == "change":
            self.__quantity += amount
        elif option == "set":
            self.__quantity = amount
    
    def reprice(self, new_price, option="set"):
        if option == "set":
            self.__price = new_price
        elif option == "change":
            self.__price += new_price