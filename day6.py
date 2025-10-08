# we are performing the for loop in our program

for number in range(1,11):
    print(number)
    if number % 2 == 0:
        print(number)
              
 # we are performing the while loop in our program 

 trial = 3
attempt = 0

while attempt < trial:
    value = input("Enter the password")
    if value =="nyundo1429":
        print("log in successfully")
        break
    else:
        print("the password is wrong try again!!")
        attempt += 1
    else:
        print("you have exceeded the number of trials")






































