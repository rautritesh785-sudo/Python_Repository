# n=28
# if n >0 and n%2==0:
#     print("Number is positive and even")
# else:
#     print("Number is not postive and even")
from operator import is_not
from symbol import except_clause

# n1=13
# if n1<(-10) or n1>10:
#     print("Value is either less than -10 or greater than 10")
# else:
#     print("Value is between -10 and 10")

# n2=17
# if n2%2!=0 and n2%3!=0:
#     print(f"{n2} is odd and not divisible by 3")
# else:
#     print(f"{n2} is Invalid Input")

# n3=36
# if n3%4==0 or n3%6==0:
#     print(f"{n3} is divisible by 4 and 6")
# else:
#     print(f"{n3} is Not Divisble")

# age=18
# if age >= 18:
#     print(f"Age {age} is Eligible for Voting and Driving")
# elif age>=16:
#     print(f"Age {age} is Eligible for Driving")
# else:
#     print(f"Age {age} is Not Eligible for both")

# n4 = 8
# if n4 >= 1 and n4 <= 10:
#     print("Number is in range of (1,10)")
# elif n4 >= 20 and n4 <= 30:
#     print("Number is in range of (20,30)")
# else:
#     print("Invalid Number")

# n5=-15
# if n5%2!=0 and n5<0:
#     print("Number is negative and odd")
# else:
#     print("Number is positive and even")


# age=22
# if age>60:
#     print("Eligible for Senior Discount")
# elif age<25:
#     print("Eligible for Student Discount")
# else:
#     print("No Discount")

# n6=70
# if n6%5==0 and n6%7==0:
#     print("Number is divisible by 5 and 7")
# else:
#     print("Number is not divisible by 5 and 7")

# n7=-3
# if n7>=0 or n7%2==0:
#     print(f"{n7} is non-negative and even")
# else:
#     print(f"{n7} is negative and odd")



# n8 = 13
# is_prime = True
# if n8 <= 1:
#     is_prime = False
# else:
#     for i in range(2, n8):
#         if n8 % i == 0:
#             is_prime = False
#             break
# if is_prime and n8 % 2 != 0:
#     print("Number is prime and odd")
# else:
#     print("Number is not prime and odd")

# n9=155
# if n9>=100 or n9>=150:
#     print("Eligible for Discount and Free Shiping")
# else:
#     print("Not Eligible")

# n10=16
# if n10%3==0 or n10%8==0:
#     print("Number is divisible by 3 or 8")
# else:
#     print("Number is not divisible by 3 or 8")

# n11=0
# if n11<=0 and n11%2==0:
#     print(f"{n11} is non-positive and even")
# else:
#     print(f"{n11} is positive and odd")


# age=19
# if age<13:
#     print("Classify as Child")
# elif age>=13 and age<=19:
#     print("Classify as Teen")
# else:
#     print("Classify as Adult")
#

# try:
#     x = int (input("Enter the number : "))
#     if x%2==0 and x%5==0:
#         print(f"{x} is divisible by 2 and 5")
#     else:
#         print(f"{x} is not divisible by 2 and 5")
# except ValueError:
#     print("Enter the valid integer")

# try:
#     x1= int(input("Enter the age : "))
#     if x1>60 and x1<25:
#         print("Eligible for Discount")
#     else:
#         print("Not Eligible")
# except ValueError:
#     print("Enter the valid Integer")



# try:
#     x2 = int (input("Enter the number : "))
#     if x2%3==0 and x2%7==0:
#         print(f"{x2} is divisible by 3 and 7")
#     else:
#         print(f"{x2} is not divisible by 3 and 7")
# except ValueError:
#     print("Enter the valid integer")


# try:
#     x3 = int (input("Enter the number : "))
#     if x3%5==0 or x3%9==0:
#         print(f"{x3} is divisible by 5 and 9")
#     else:
#         print(f"{x3} is not divisible by 5 and 9")
# except ValueError:
#     print("Enter the valid integer")

# try:
#     x4 = int (input("Enter the number : "))
#     if x4%2!=0 or x4%4!=0:
#         print(f"{x4} is odd and not divisible by 4")
#     else:
#         print(f"{x4} is not odd and divisible by 4")
# except ValueError:
#     print("Enter the valid integer")


# try:
#     x5 = int (input("Enter the number : "))
#     if x5%3==0 and x5%5==0:
#         print(f"{x5} is divisible by 3 and 5")
#     else:
#         print(f"{x5} is not divisible by 3 and 5")
# except ValueError:
#     print("Enter the valid integer")
# try:
#     purchase=int(input("Enter the amount of money: "))
#     loyalty_card=input("Do you have loyalty card? (Yes/No): ")
#     if purchase>200 and loyalty_card=="Yes":
#         print("Discount applied! You spent 200 and are a loyalty member.")
#     else:
#         print("Standrad price! You need to spent over 200 and are not a loyalty member.")
# except ValueError:
#     print("You must enter a number.")

# try:
#     x6=int(input("Enter the number: "))
#     if x6>-1 and x6%3!=0:
#         print("Number is positive and not divisible by 3")
#     else:
#         print("Number is not positive and divisible by 3")
# except ValueError:
#     print("You must enter a number.")


# try:
#     age=int(input("Enter your age: "))
#     customer_status=input("Are you a New customer (True/False) : ")
#     if age>65 and customer_status=="False":
#         print("Eligible for senior discount")
#     else:
#         print("Not eligible for senior discount")
# except ValueError:
#     print("Enter the valid integers")

# try:
#     n8 = 9
#     is_prime = True
#     if n8 <= 1:
#         is_prime = False
#     else:
#         for i in range(2, n8):
#             if n8 % i == 0:
#                 is_prime = False
#             break
#     if is_prime and n8 % 2 != 0:
#         print("Number is prime and odd")
#     else:
#         print("Number is not prime and odd")
# except ValueError:
#         print("Enter the valid integer")


# try:
#     age=int(input("Enter your age: "))
#     free_trail=input("Enter your free trail (True/False): ")
#     if age<25 or free_trail=="True":
#         print("Eligible for Student Discount")
#     else:
#         print("Not Eligible for Student Discount")
# except ValueError:
#     print("Enter the Valid Integer")

try:
    x7=int(input("Enter your number: "))
    if x7%4==0 or x7%6==0:
        print("Number is divisible by 4 or 6")
    else:
        print("Number is not divisible by 4 or 6")
except ValueError:
    print("Enter the valid integer")




















































