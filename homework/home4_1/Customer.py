class Customer:
    def __init__(self, name, mail, id=None, orders_id=[]):
        self.__id = id if id is not None else id(self)
        self.__name = name
        self.__mail = mail
        self.__orders_id = orders_id

    @property
    def id(self): return self.__id

    @property
    def name(self): return self.__name

    @property
    def mail(self): return self.__mail
    
    @property
    def orders_id(self): return self.__orders_id
    
    def __str__(self):
        return f"id {self.__id} Customer {self.__name}, mail={self.__mail}, orders={len(self.__orders_id)}"
    
    def add_order(self, order_id):
        self.__orders_id.append(order_id)
    
    def remove_order(self, order_id):
        if order_id in self.__orders_id:
            self.__orders_id.remove(order_id)
        else:
            raise ValueError(f"Order ID {order_id} not found for customer {self.__name}.")