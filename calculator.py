print("====SIMPLE CALCULATION====")
num1= float(input("Enter first Number: "))
num2= float(input("Enter second Number: "))

print("\nCHOOSE  AN OPERATION: ")
print("1.Addition(+)")
print("2.Substraction(-)")
print("3.Multiplication(*)")
print("4.Division(/)")

choice= input("Enter your choice:")

if choice =="1":
    result =num1 + num2
    print("Result:", result)

elif choice =="2":
    result =num1 - num2
    print("Result:" ,result)

elif choice =="3":
    result =num1 * num2
    print("Result:", result)

elif choice =="4":
    if num2 != 0 :
        result =num1 / num2
        print("Result:" ,result)
    else:
        print("Erroe:Cannot Divide by Zero")

else:
    print("Invalid Choice") 

     