# 📄 inventory.py

# Ye project ka brain hoga.
# Isme methods honge:
# Add Product
# View Products
# Search Product
# Update Product
# Delete Product

import json
from product import Product

class Inventory:

    def __init__(self):
        self.products = []
        self.load_products()

    def add_product(self , product):
        if self.search_product(product.product_id):
            print("Product Id Already Exists.")
            return
        
        # self.products.append(product)
        # print("✅ Product Added Successfully!")
        self.products.append(product)
        self.save_products()
        print("✅ Product Added Successfully.")


    def view_product(self):
        if not self.products:
            print("=" * 40)
            print("Inventory is Empty.")
            print("Please Add Products First.")
            print("=" * 40)
            return
        
        print("\n========== INVENTORY ==========\n")

        for index,product in enumerate(self.products,start=1):
            print(f"Product {index}")
            product.display_product()

    def search_product(self , product_id):

        for product in self.products:
            if product.product_id == product_id:
                return product
            
        return None

    def update_product(self , product_id , new_price , new_quantity):
        product = self.search_product(product_id)
        
        if product :
            if new_price < 0 :
                print("❌ Price Cannot be Negative.")
                return

            if new_quantity < 0 :
                print("❌ Quantity Cannot be Negative.")
                return
            
            product.update_price(new_price)
            product.update_quantity(new_quantity)
            self.save_products()
            print("✅ Product updated successfully.")  
        else:
            print("❌ Product Not Found.")

    def delete_product(self , product_id):

        product = self.search_product(product_id)

        if product:
            self.products.remove(product)
            self.save_products()
            print(f"✅ Product Deleted successfully.")
        else: 
            print("❌ No product found with this ID.")

    def load_products(self):
        try:
            with open("data/products.json" ,"r") as f:
                data = json.load(f)


                for item in data :
                    product = Product(
                        item["product_id"],
                        item["name"],
                        item["price"],
                        item["quantity"]

                    )
                    self.products.append(product)
        except FileNotFoundError:
            print("❌ Product.json file not found...")

        except json.JSONDecodeError:
            print("❌ JSON file is empty or corrupted...")

    def save_products(self):
        data = []

        for product in self.products:
            data.append(product.to_dict())

        with open("data/products.json" , "w") as f:
            json.dump(data ,f ,indent =4)
