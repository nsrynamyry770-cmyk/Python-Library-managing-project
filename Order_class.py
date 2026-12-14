from library_book import Library
class Orders(Library):
    def __init__(self, search_name, dic_library):
        self._dic_library = dic_library
        self.searching = search_name.lower( )
        self.found_book = None
        self.user_balance = 10000
        self.out_of_stock = [ ]
    def calculate(self):# this def is for searching
        for search in self._dic_library:
            found = False
            if search["Name"] == self.searching or search["Author"] == self.searching:
                print(f"Result searching: 《Name: {search['Name']}, Price: {search['Price']}, Value: {search['Value']}》")
                found = True
                self.found_book = search
                break
        if not found:
                print("book is not found!")
        if self.found_book["Value"] == 0:
            print("_____Out of stock>>>_____")
 #sale books
    def sale(self, choice, quantity):
            if choice == 1: print("Purchase cancelled")
            elif choice == 2: 
                print("Purchase proces...")
                if self.found_book["Value"] == 0:
                    print("----------The purchase was not completed----------")
                elif self.found_book and quantity <= self.found_book["Value"]:
                    self.found_book["Value"] -= quantity
                    self.total_price = self.found_book["Price"] * quantity
                    self.user_balance -= self.total_price
                    print("Total price: ", self.total_price)
                else: print("Quantity exceeds available stock")
#checking user balance...
                if self.user_balance >= self.total_price:
                    print("acount balance: ", self.user_balance)
                    print("Order Confirmed☆")
                else:
                    print("Insufficient account balance□□")
            else: print("Please enter 1.Cancel , 2.Confirm")