def user_input():
    name = input("pls enter your name: ")
    id = int(input("pls enter your id: "))
    
    return  {
       "name": name,
       "id": id
       
       
    }

def user_output():
    data = user_input()
    print(data["name"])
    print(data["id"])

user_output()  