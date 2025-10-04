class MenuItem:
    def __init__(self, name, price, category):
        self.name = name
        self.price = price
        self.category = category

    def get_name(self):
        return self.name
    
    def get_price(self):
        return self.price
    
    def get_category(self):
        return self.category
