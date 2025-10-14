# defining a function 
def get_pass(name,age):
    if age < 17:
        return f"{name}, you are not allowed to come in!!"
    else:
        return f"{name}, you are allowed to come in!!"
    
    #generate the actual name and age
    user_name = input("Enter your name: ")  
    user_age = int(input("Enter your age: "))   

final = get_pass(user_name,user_age)
print(final)                                                    





def get_pass():
    try:
        name = input("Enter your name: ")  
        age = int(input("Enter your age: "))   
        if age < 17:
            return f"{name}, you are not allowed to come in!!"
        else:
            return f"{name}, you are allowed to come in!!" 
    except ValueError:
        return "Invalid input. Please enter a valid age."
final = get_pass()
print(final)



















    
    
    
    
    
    
    