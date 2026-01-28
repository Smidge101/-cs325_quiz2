#python calculator 

#get input from user
user_calc = input("Please enter the operation you want to perform (+, -, *, /):")

if  user_calc == "+":
    var_one = int(input("Enter first number:"))
    var_two = int(input("Enter second number:"))

    result = var_one + var_two
    print("The result is: " + str(result))

elif user_calc == "-":
    var_one = int(input("Enter first number:"))
    var_two = int(input("Enter second number:"))

    result = var_one - var_two
    print("The result is: " + str(result))


