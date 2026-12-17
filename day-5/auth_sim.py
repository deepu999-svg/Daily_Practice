import json

def load_user():
     try:
          with open("users.json","r") as file:
               return json.load(file) 
     except:
          return {"default@gmail.com":["password",["content"]]}
def save_user():
     with open("users.json","w") as file:
          json.dump(users_db,file ,indent=4) 
users_db=load_user()
print(users_db["default@gmail.com"][1])


def sign_up():
    print("welcome NOTE 'only gmails work'")
    print("Please Enter you Gmail : ")
    gmail=input().lower()
    if not gmail.lower().endswith("@gmail.com"):
           print("please enter valid gmail")
           Option()
           return
    if gmail in users_db.keys():
        print("your gmail already exists use a NEW_ONE or LOG IN")
        print("Options\n1.New\n2.Log in\n3.exit\nEnter in only numbers")
        Option()
        return
    else:
        password = input("Enter the password : ")
        users_db[gmail]=[password,[]]
        save_user()
    print("sign up sucessfull redirecting to login page....")
    log_in()
    return



def Option():
            print("Options\n1.New user\n2.Log in\n3.exit\nEnter in only numbers")
            try:
                option = int(input("Enter your option: "))
            except ValueError:
                print("Invalid input! Please enter a whole number.")
            if option==1:
                sign_up()
            elif option==2:
                log_in()
            elif option==3:
                    exits()
            else:
                print("Invalid input! Please enter a valid option .")
    
def Userss(email):
    user=email.removesuffix("@gmail.com")
    print("Welcome ",user)
    print("Do you want to view your content or add new one ")
    while True:
            print("Options\n1.View Content\n2.Write Content\n3.log out\nEnter in only numbers")
            try:
                option = int(input("Enter your option: "))
            except ValueError:
                print("Invalid input! Please enter a whole number.")
            if option==1:
                view_con(email)
            elif option==2:
                write_con(email)
            elif option==3:
                break
            else:
                print("Invalid input! Please enter a valid option .") 
    exit()

              



def write_con(gmail):
     print("enter the content you want to write")
     con=input()
     users_db[gmail][1].append(con)
     save_user()
     print("content added sucessfully")
     return 
def view_con(gmail):
       
       con =users_db[gmail][1]
       for j in con:
              print(j) 
       return
        

def log_in():
    print("welcome NOTE'Gmail Only'")
    gmail=input("enter your gmail : ").lower()
    if gmail not in users_db.keys():
            print("your gmail does not exists please sign up first")
            Option()
            return
    else:
        password=input("enter your password :")
        if password==users_db[gmail][0]:
            Userss(gmail)
            return
        else:
            print("wrong password entered")
            print("login again")
            Option()
            return
    

def exits():
    print("thank you for using our application")


 

def main():
    print("welcome to my page if you are new here please sign up otherwise just login")
    Option()



if __name__ == "__main__":
    main()
