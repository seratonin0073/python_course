import pandas as pd
import ast
from homework.home4_1.Customer import Customer
from homework.home4_1.Order import Order
from homework.home4_1.Product import Product


DB_PATH = "homework/home4_1/db.xlsx"

def get_product_from_db(product_id):
    try:
        df = pd.read_excel(DB_PATH, sheet_name='Products')
        for _, prod in df.iterrows():
            if prod["id"] == product_id:
                name = prod["name"]
                price = float(prod["price"])
                quantity = int(prod["quantity"])
                prod_id = int(prod["id"])
                return Product(name, price, quantity, prod_id)
    except Exception as e:
        print(f"Get product error: {e}")
    return None

def get_customer_from_db(customer_id):
    try:
        df = pd.read_excel(DB_PATH, sheet_name='Customers')
        for _, cust in df.iterrows():
            if cust["id"] == customer_id:
                name = cust["name"]
                email = cust["email"]
                orders_id = ast.literal_eval(cust["orders_id"])
                cust_id = int(cust["id"])
                return Customer(name, email, id=cust_id, orders_id=orders_id)
    except Exception as e:
        print(f"Get customer error: {e}")
    return None

def get_order_from_db(order_id):
    try:
        df = pd.read_excel(DB_PATH, sheet_name='Orders')
        for _, order in df.iterrows():
            if order["id"] == order_id:
                orders_id = int(order["id"])
                items_id = ast.literal_eval(order["items_id"])
                return Order(orders_id, items_id)
    except Exception as e:
        print(f"Get order error: {e}")
    return None

def add_product_to_db(product: Product):
    try:
        df = pd.read_excel(DB_PATH, sheet_name='Products')
        match = df[df["id"] == product.id]
        if not match.empty:
            print(f"Product with id {product.id} already exists.")
            print(f"Product {match.iloc[0]['name']} with price ${match.iloc[0]['price']} and quantity {match.iloc[0]['quantity']}.")
            return

        new_row = {
            'id': product.id,
            'name': product.name,
            'price': product.price,
            'quantity': product.quantity
        }
        df.loc[len(df)] = new_row
        with pd.ExcelWriter(DB_PATH, mode='a', if_sheet_exists='replace') as writer:
            df.to_excel(writer, sheet_name='Products', index=False)
        print(f"Product with id {product.id} added.")
    except Exception as e:
        print(f"Add product error: {e}")
        return

def add_customer_to_db(customer: Customer):
    try:
        df = pd.read_excel(DB_PATH, sheet_name='Customers')
        match = df[df["id"] == customer.id]
        if not match.empty:
            print(f"Customer with id {customer.id} already exists.")
            print(f"Customer {match.iloc[0]['name']} with email {match.iloc[0]['email']} has orders {len(match.iloc[0]['orders_id'])}.")
            return

        new_row = {
            'id': customer.id,
            'name': customer.name,
            'email': customer.mail,
            'orders_id': str(customer.orders_id)
        }
        df.loc[len(df)] = new_row
        with pd.ExcelWriter(DB_PATH, mode='a', if_sheet_exists='replace') as writer:
            df.to_excel(writer, sheet_name='Customers', index=False)
        print(f"Customer with id {customer.id} added.")
    except Exception as e:
        print(f"Add customer error: {e}")
        return

def add_order_to_db(order: Order):
    try:
        df = pd.read_excel(DB_PATH, sheet_name='Orders')
        match = df[df["id"] == order.id]
        if not match.empty:
            print(f"Order with id {order.id} already exists.")
            return

        new_row = {
            'id': order.id,
            'items_id': str(order.items_id)
        }
        df.loc[len(df)] = new_row
        with pd.ExcelWriter(DB_PATH, mode='a', if_sheet_exists='replace') as writer:
            df.to_excel(writer, sheet_name='Orders', index=False)
        print(f"Order with id {order.id} added.")
    except Exception as e:
        print(f"Add order error: {e}")
        return

def update_product_in_db(product: Product):
    try:
        df = pd.read_excel(DB_PATH, sheet_name='Products')
        match = df.index[df["id"] == product.id]
        if not match.empty:
            df.loc[match, 'name'] = product.name
            df.loc[match, 'price'] = product.price
            df.loc[match, 'quantity'] = product.quantity
            with pd.ExcelWriter(DB_PATH, mode='a', if_sheet_exists='replace') as writer:
                df.to_excel(writer, sheet_name='Products', index=False)
            print(f"Product with id {product.id} update successful.")
    except Exception as e:
        print(f"Update product error: {e}")

def update_customer_in_db(customer: Customer):
    try:
        df = pd.read_excel(DB_PATH, sheet_name='Customers')
        idx = df.index[df["id"] == customer.id]
        if not idx.empty:
            df.loc[idx, 'name'] = customer.name
            df.loc[idx, 'email'] = customer.mail
            df.loc[idx, 'orders_id'] = str(customer.orders_id)
            with pd.ExcelWriter(DB_PATH, mode='a', if_sheet_exists='replace') as writer:
                df.to_excel(writer, sheet_name='Customers', index=False)
            print(f"Customer with id {customer.id} update successful.")
        else:
            print(f"Customer with id {customer.id} not found.")
    except Exception as e:
        print(f"Update customer error: {e}")

def update_order_in_db(order: Order):
    try:
        df = pd.read_excel(DB_PATH, sheet_name='Orders')
        idx = df.index[df["id"] == order.id]
        if not idx.empty:
            df.loc[idx, 'items_id'] = str(order.items_id)
            with pd.ExcelWriter(DB_PATH, mode='a', if_sheet_exists='replace') as writer:
                df.to_excel(writer, sheet_name='Orders', index=False)
            print(f"Order with id {order.id} update successful.")
        else:
            print(f"Order with id {order.id} not found.")
    except Exception as e:
        print(f"Update order error: {e}")
        
def delete_product_from_db(product_id):
    try:
        df = pd.read_excel(DB_PATH, sheet_name='Products')
        if any(df["id"] == product_id):
            df = df[df["id"] != product_id]
            with pd.ExcelWriter(DB_PATH, mode='a', if_sheet_exists='replace') as writer:
                df.to_excel(writer, sheet_name='Products', index=False)
            print(f"Product with id {product_id} deleted.")
        else:
            print(f"Product with id {product_id} not found.")
    except Exception as e:
        print(f"Delete product error: {e}")
        return

def delete_customer_from_db(customer_id):
    try:
        df = pd.read_excel(DB_PATH, sheet_name='Customers')
        if any(df["id"] == customer_id):
            df = df[df["id"] != customer_id]
            with pd.ExcelWriter(DB_PATH, mode='a', if_sheet_exists='replace') as writer:
                df.to_excel(writer, sheet_name='Customers', index=False)
            print(f"Customer with id {customer_id} deleted.")
        else:
            print(f"Customer with id {customer_id} not found.")
    except Exception as e:
        print(f"Delete customer error: {e}")
        return

def delete_order_from_db(order_id):
    try:
        df = pd.read_excel(DB_PATH, sheet_name='Orders')
        if any(df["id"] == order_id):
            df = df[df["id"] != order_id]
            with pd.ExcelWriter(DB_PATH, mode='a', if_sheet_exists='replace') as writer:
                df.to_excel(writer, sheet_name='Orders', index=False)
            print(f"Order with id {order_id} deleted.")
        else:
            print(f"Order with id {order_id} not found.")
    except Exception as e:
        print(f"Delete order error: {e}")
        return


    