#################################################### 1
# // Find the sum of 2 numbers and print the sum. with user input

# a=int(input("Enter a number: "))
# b=int(input("Enter a number : "))
# c=a+b
# print("Result = ", c)

#################################################### 2

# // Create a if else statement if age is 18 or 18+ then can drive else cant drive

# age=int(input("Enter your age : "))

# if (age<=18) :
#     print("Your are eligible to drive")

# else :
#     print("Your  are not eligible to drive")

#################################################### 3

# // write a program to check if a number is even or odd

# number=int(input("Enter a number : "))

# if (number % 2 != 0) :
#     print("Yes , it's a odd number")

# else :
#     print ("Yes , it's a even number")
   
#################################################### 4
# // check it's a leap year or not

year=int(input("Enter a year : "))

if (year % 4 == 0) :
    if (year % 100 == 0) :
        if (year % 400 == 0) :
            print("Yes , it's a leap year")
        else :
            print("No , it's not a leap year")
    else :
        print("Yes , it's a leap year")
else :
    print("No , it's not a leap year")
