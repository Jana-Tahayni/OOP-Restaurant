from order import Order
from menuitem import MenuItem

class Restaurant:
    def __init__(self):
        self.menu = []
        self.orders = []
    
    def add_item_menu(self, item):
        self.menu.append(item)

    def list_menu(self):
        if len(self.menu) == 0:
            print("No items in the menu yet!")
            return
        
        print("Menu:")
        menuNum = 1
        for item in self.menu:
            print(f"{menuNum}. {item.get_name()} (${item.get_price()}) [{item.get_category()}]")
            menuNum += 1




    def add_order(self, order):
        self.orders.append(order)

    def list_orders(self):
        if len(self.orders) == 0:
            print("No orders until now!")
            return

        print("Orders:")
        orderNum = 1
        for order in self.orders:
            print(f"Order {orderNum}:")
            for item in order.items:
                print(f"- {item.get_name()} (${item.get_price()})")
            print(f"Total: ${order.total():.2f}\n")
            orderNum += 1

    
    def display_menu (self):
        print("Welcome to the Restaurant Management System!")
        print("Choose an option: ")
        print("1. Add menu item")
        print("2. View menu")
        print("3. Create new order")
        print("4. List all orders")
        print("5. Exit")
        choice = int(input())
        return choice
    
    def run (self):
        ch = self.display_menu()
        while ch != 5:
            if ch == 1: 
                name = input("Enter item name: ")
                price = float(input("Enter item price: "))
                category = input("Enter item category: ")
                Item = MenuItem(name, price, category)
                self.add_item_menu(Item)
                print("Menu item added successfully.")

            elif ch == 2:
                self.list_menu()

            elif ch == 3:
                indexes = input("Enter item numbers for the order separated by commas (e.g: 1,2): ")
                indexes = indexes.split(",")
                order = Order()
                for idx in indexes:
                   item = self.menu[int(idx.strip()) - 1]
                   order.add_item(item)
                self.add_order(order)
                print("Order created and added successfully.")
            
            elif ch == 4:
                self.list_orders()

            ch = self.display_menu()
        print("Thank you for using the Restaurant Management System!")






