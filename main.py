# 📄 main.py

# Ye project ka starting point hoga.

# Isme hoga:

# Main Menu
# User Input
# Function Calls
from product import Product
from inventory import Inventory

inventory = Inventory()


while True:

    print("\n")
    print("=" * 40)
    print(" Inventory Management System ")
    print("=" * 40)

    print("1. Add Product")
    print("2. View Products")
    print("3. Search Product")
    print("4. Update Product")
    print("5. Delete Product")
    print("6. Exit")


    choice = input("Enter Your Choice (1-6): ")

    if choice == "1":
        try:
            product_id = int(input("Enter Product ID: "))

        except ValueError:
            print("❌ Invalid Product ID. Please Product ID: ")
            continue

        name = input("Enter Product Name: ")

        try:
            price = float(input("Enter Product Price: "))
        except ValueError:
            print("❌ Invalid Price. Please Enter a Valid Number.")
            continue

        if price < 0:
            print("❌ Price cannot be negative.")
            continue
        try:    
            quantity = int(input("Enter Product Quantity: "))
        except ValueError:
            print("❌ Invalid Quantity. Please Enter Numbers Only.")
            continue

        if quantity < 0:
            print("❌ Quantity cannot be negative.")
            continue

        product = Product(product_id, name, price, quantity)
        inventory.add_product(product)

    elif choice == "2":

        inventory.view_product()

    elif choice == "3":

        try:
            product_id = int(input("Enter Product ID: "))
        except ValueError:
            print("❌ Invalid Product ID.")
            continue

        product = inventory.search_product(product_id)

        if product:
            product.display_product()
        else:
            print("❌ Product Not Found.")

    elif choice == "4":

        try:
            product_id = int(input("Enter Product ID: "))
        except ValueError:
            print("❌ Invalid Product ID.")
            continue

        try:
            new_price = float(input("Enter New Price: "))
        except ValueError:
            print("❌ Invalid Price.")
            continue
        if new_price < 0:
            print("❌ Price cannot be negative.")
            continue

        try:
            new_quantity = int(input("Enter New Quantity: "))
        except ValueError:
            print("❌ Invalid Quantity.")
            continue

        if new_quantity < 0:
            print("❌ Quantity cannot be negative.")
            continue

        inventory.update_product(
            product_id,
            new_price,
            new_quantity
        )

    elif choice == "5":

        try:
            product_id = int(input("Enter Product ID: "))
        except ValueError:
            print("❌ Invalid Product ID.")
            continue

        inventory.delete_product(product_id)

    elif choice == "6":

        print("\n👋 Thank You for Using Inventory Management System.")
        break

    else:

        print("❌ Invalid Choice. Please Select 1 to 6.")
