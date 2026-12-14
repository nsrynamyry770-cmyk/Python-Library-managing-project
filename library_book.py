import json
class Library:
    def __init__(self):
        self._dic_library = [
                    {"Name": "book", "Author": "sire", "Price": 250, "Value": 60} ,
                    {"Name": "basic python", "Author": "mash", "Price": 2000, "Value": 45},
                    {"Name": "lovers", "Author": "Shong", "Price": 400, "Value": 44}
                          ]                      
        self.total_book_value = 0
    def calculate(self):
        pass
    def printer(self):
        pass
        
#Library Book class
class Book(Library):
    def __init__(self, dic_library):
        super().__init__()
        self._dic_library = dic_library
    def calculate(self):        
        for book in self._dic_library:
             self.total_book_value += book["Value"]
    def printer(self):
        print("____________________Availabls books in library_____________________")
        print("Total number of books in Library: ", self.total_book_value)
        print("Digital books in Library: ", self._dic_library)
    def add_book(self, name_book, author_book, price_book, value_book):
         exists = False
         for book in self._dic_library:
             if book["Name"].lower( ) == name_book.lower( ):
                 exists = True
         if not exists:
             new_book = {
                         "Name": name_book,
                         "Author": author_book,
                         "Price": price_book,
                         "Value": value_book
             }
             self._dic_library.append(new_book)
               #file handeling
             with open("book.json", "w") as file:
                 json.dump( self._dic_library, file, indent=4)
             print(f"Book {name_book} added succesfully!")
         else: print("this book already exist.") 
          #file handeling
        # with open("book.json", "w") as file:
          #   json.dump( self._dic_library, file, indent=4)

try: #file handeling        
    with open("book.json", "r") as file:
        Book._dic_library = json.load(file)
except(FileNotFoundError, json.JSONDecodeError):
    self._dic_library = { }