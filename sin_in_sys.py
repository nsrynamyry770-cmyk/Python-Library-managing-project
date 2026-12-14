import json
from library_book import Library
import uuid#fist class is about login users
#_________________users part___________________
class Users():
    all_users = { }#all users data will add in this    
    def __init__(self, name_user, email):
        self.name_user = name_user.lower( )
        self.__user_id = str(uuid.uuid4( )) 
        self.email = email.lower( )
        self.__total_users = 0
        
    def log_in(self):
        self.__user_id = str(uuid.uuid4( ))    
        exist = False
        for uid, info in Users.all_users.items():
            if info["gmail"] == self.email:
                print("user exist.")
                return
                exist = True
        if not exist:
               user_data = {
        "Name user": self.name_user,
        "gmail": self.email,
        "User id": self.__user_id
          }  
        Users.all_users[self.__user_id] = user_data 
        #file handeling
        with open("users.json", "w") as file:
            json.dump(Users.all_users, file, indent=4)
        print(f"User {self.name_user} registered☆")
        print(f"♡Your id: {self.__user_id}♡")           
        self.__total_users = len(Users.all_users)
    def printer(self):
        print("________________________Users informations_________________________")
        print("Total number of users: ", self.__total_users)
        print("Users informations: ", Users.all_users)
try: #file handeling        
    with open("users.json", "r") as file:
        Users.all_users = json.load(file)
except (FileNotFoundError, json.JSONDecodeError):
    Users.all_users = { } 
#___________________staff part__________________
class Staff_members(Users):
        staff_members = { }
        def __init__(self, name, age, email):
            super( ).__init__(name, email)
            self.name_staff = name.lower( )
            self.age_staff = age
                    
        def staff_login(self):
            self.__staff_id = str(uuid.uuid4( ))
            exist = False
            for id, inf in Staff_members.staff_members.items( ):
                 if inf["Email"] == self.email:
                     print("Staff member exist.")
                     exist = True
                     return
            if not exist:
                     staff_data = {
                     "Name": self.name_staff,
                     "Age" : self.age_staff,
                     "Email": self.email,
                     "ID staff": self.__staff_id
                     }
                     if self.age_staff < 16:
                         print("Staff member must be over 16 years old.")
                     else:
                         Staff_members.staff_members[self.__staff_id] = staff_data
                          #file handeling
                         with open("staff.json", "w") as file:
                             json.dump(Staff_members.staff_members, file, indent=4)
                         print(f"Staff {self.name_staff} registered☆")
                         print(f"Your ID: {self.__staff_id}☆")    
                        
try: #file handeling        
    with open("staff.json", "r") as file:
        Staff_members.staff_members = json.load(file)
except (FileNotFoundError, json.JSONDecodeError):
    Staff_members.staff_members = { }     
        
