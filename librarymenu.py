from sin_in_sys import Users, Staff_members
from library_book import Library, Book
from Order_class import Orders
L_0 = Library( )
class Menu:
    def user_menu(self):
        while True:
            try:         #this is just for disigne
                print("_______________________________")
                print("1.Order | 2.Searching | 3.Exit")
                self.user_choice = input("________Select one of options:")
                if self.user_choice == '3':
                    print("exit")
                    break
                elif self.user_choice == '2':
                    search_name = input("Name book: ")
                    L_3 = Orders(search_name, L_0._dic_library)
                    L_3.calculate()
                elif self.user_choice == '1':
                    search_name = input("Name: ").lower( )
                    quantity = int(input("quantity: "))
                    L_3 = Orders(search_name, L_0._dic_library)
                    L_3.calculate( )
                    choice = int(input("Order Confirmation: 2.Ok, 1.Cancel: ")) 
                    L_3.sale(choice, quantity)
                else:
                    print("Please select one of optoins..")
            except Exception as e: 
                    print(f"Error: {e}")
                    break
                    
    def staff_menu(self):
        while True:
            try:    #this is just for disigne
                print("________________________________")
                print("1. Total list Books in library | 2. Users_detail | 3.Add book | 4. Searching | 5. exit ")
                self.staff_choice = input("__________Select options: ")
                if self.staff_choice == '5':
                    print("exit.")
                    exit( )
                elif self.staff_choice == '1':
                    L_1= Book(L_0._dic_library)
                    L_1.calculate( )
                    L_1.printer( )
                elif self.staff_choice == '2':
                    for uid, info in Users.all_users.items( ): print(info)
                elif self.staff_choice == '3':
                    L_1 = Book(L_0._dic_library)
                    name_book = input("Name book: ").lower( )
                    author_book = input("Name outhor: ")
                    price_book = int(input("Price book: "))
                    value_book = int(input("Value book: "))
                    L_1.add_book(name_book, author_book,price_book, value_book)
                elif self.staff_choice == '4':
                    search = input("Name book or Athor: ").lower( ) 
                    L_3 = Orders(search, L_0._dic_library)
                    L_3.calculate( )
            except Exception as e:
                print(f"Error: {e}")
                
class Login_menu():
    def __init__(self):
        while True:
            try: 
                print("45. User | 44. staff")
                role = input("___________Select option: ")
                if role == '45':
                    account = input("1. new user | 2. already have an account: ")
                    if account == '1':
                        name_user = input("Name: ")
                        email = input("Enter your email: ")
                        cls_user = Users(name_user, email)
                        cls_user.log_in( )    
                        menu = Menu( )
                        menu.user_menu( )
                    elif account == '2':
                        name_user = input("Name: ")
                        email = input("Email: ")
                        cls_user = Users(name_user, email)
                        cls_user.log_in()
                        menu = Menu( )
                        menu.user_menu( )
                    else:
                        print("Please select one of the options!")
                        break
                elif role == '44':
                    name = input("Name: ")
                    age = int(input("Age: "))
                    email = input("Email: ")
                    cls_staff = Staff_members(name, age, email)
                    cls_staff.staff_login( )
                    menu = Menu( )
                    menu.staff_menu( )
                else:
                    print("Please select one of the options!")
                    break
            except ValueError:
                print("Please enter numbers for age.")
            except Exception as e:
                print(f"Error:  {e}")
                break
login = Login_menu()
    
    