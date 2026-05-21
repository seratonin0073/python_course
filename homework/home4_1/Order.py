class Order:
    def __init__(self, id=None, items_id=[]):
        self.__id = id if id is not None else id(self)
        self.__items_id = items_id

    @property
    def id(self): return self.__id    
    
    @property
    def items_id(self): return self.__items_id
    
    def calculate_total(self):
        total = 0

        for item in self.__items_id:
            from homework.home4_1 import db_manip
            prod = db_manip.get_product_from_db(item)
            if prod == None:
                continue
            total += prod.price
        return total
    
    def add_item(self, product_id):
        self.__items_id.append(product_id)
    
    def remove_item(self, product_id):
        remove_item = next((item for item in self.__items_id if item == product_id), None)
        if remove_item:
            self.__items_id.remove(remove_item)
        else:
            raise ValueError(f"Product with ID {product_id} not found in order.")
        
    def edit_item(self, old_product_id, new_product_id = None):
        try:
            if new_product_id is None:
                self.remove_item(old_product_id)
            else:
                index = self.__items_id.index(old_product_id)
                self.__items_id[index] = new_product_id
        except ValueError:
            raise ValueError(f"Product with ID {old_product_id} not found in order.")

    def __str__(self):
        return f"Order ID: {self.id}, items: {len(self.__items_id)}, Total: ${self.calculate_total():.2f}"