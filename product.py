# 📄 product.py
# Sirf Product Class.
# Isme sirf product ka data rahega.
# Example:
# Product ID
# Product Name
# Price
# Quantity

class Product:
    def __init__(self , product_id, name, price, quantity):
        self.product_id = product_id
        self.name = name
        self.price = price
        self.quantity = quantity

    def display_product(self):
        print("-"*40)
        print(f"Product ID   : {self.product_id}")
        print(f"Product Name : {self.name}")
        print(f"Price        : {self.price}")
        print(f"Quantity     : {self.quantity}")
        print("-"*40)

    def update_price(self, new_price):
        self.price = new_price
        print("✅ Price updated successfully.")

    def update_quantity(self, new_quantity):
        self.quantity = new_quantity
        print("✅ Quantity updated successfully.")

    def to_dict(self):
        return{
            "product_id" : self.product_id,
            "name" : self.name,
            "price" : self.price,
            "quantity" : self.quantity
        }