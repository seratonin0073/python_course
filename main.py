from homework.home4_1.Product import Product
from homework.home4_1.Customer import Customer
from homework.home4_1.Order import Order
from homework.home4_1 import db_manip

def db_filling():
    '''Fills the database with sample data.'''
    laptop = Product("Laptop", 999.99, quantity = 10, id=1)
    smartphone = Product("Smartphone", 499.99, quantity = 20, id=2)
    headphones = Product("Headphones", 199.99, quantity = 15, id=3)
    usb_cable = Product("USB Cable", 9.99, quantity = 50, id=4)
    monitor = Product("Monitor", 299.99, quantity = 5, id=5)
    usb_hub = Product("USB Hub", 49.99, quantity = 25, id=6)
    keyboard = Product("Keyboard", 89.99, quantity = 30, id=7)
    mouse = Product("Mouse", 39.99, quantity = 40, id=8)

    alice = Customer("Alice", "alice@example.com", id=1, orders_id=[])
    bob = Customer("Bob", "bob@example.com", id=2, orders_id=[])
    debira = Customer("Debira", "debira@example.com", id=3, orders_id=[])
    john = Customer("John", "john@example.com", id=4, orders_id=[])

    order1 = Order(id=1, items_id=[laptop.id, usb_cable.id])
    order2 = Order(id=2, items_id=[smartphone.id, headphones.id, usb_hub.id])
    order3 = Order(id=3, items_id=[monitor.id, keyboard.id, mouse.id])

    alice.add_order(order1.id)
    bob.add_order(order2.id)
    debira.add_order(order3.id)

    db_manip.add_product_to_db(laptop)
    db_manip.add_product_to_db(smartphone)
    db_manip.add_product_to_db(headphones)
    db_manip.add_product_to_db(usb_cable)
    db_manip.add_product_to_db(monitor)
    db_manip.add_product_to_db(usb_hub)
    db_manip.add_product_to_db(keyboard)
    db_manip.add_product_to_db(mouse)   

    db_manip.add_customer_to_db(alice)
    db_manip.add_customer_to_db(bob)
    db_manip.add_customer_to_db(debira)
    db_manip.add_customer_to_db(john)

    db_manip.add_order_to_db(order1)
    db_manip.add_order_to_db(order2)
    db_manip.add_order_to_db(order3)

def update_db():
    '''Updates the database with new data.'''
    alice = db_manip.get_customer_from_db(1)
    if alice is not None:
        new_mail = "alice_new@example.com"
        new_alice = Customer(alice.name, new_mail, id=alice.id, orders_id=alice.orders_id)
        new_order = Order(id=4, items_id=[1, 4])
        new_alice.add_order(4)
        db_manip.update_customer_in_db(new_alice)
        db_manip.add_order_to_db(new_order)

    monitor = db_manip.get_product_from_db(5)
    if monitor != None:
        monitor.restock(2, "change")
        monitor.reprice(-20, "change")
        db_manip.update_product_in_db(monitor)

    order2 = db_manip.get_order_from_db(2)
    if order2 != None:
        order2.add_item(4)
        order2.add_item(3)  
        db_manip.update_order_in_db(order2)


def print_total():
    user1 = db_manip.get_customer_from_db(1)
    if user1 != None:
        print(user1.__str__())
        for order_id in user1.orders_id:
            order = db_manip.get_order_from_db(order_id)
            if order != None:
                print(order.__str__())

    user2 = db_manip.get_customer_from_db(2)
    if user2 != None:
        print(user2.__str__())
        for order_id in user2.orders_id:
            order = db_manip.get_order_from_db(order_id)
            if order != None:
                print(order.__str__())


if __name__ == "__main__":
    #db_filling()
    #update_db()
    print_total()