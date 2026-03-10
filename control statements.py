print("control flow")
print("if")
age=int(input("enter your age::"))
if age>18:
    print("your eligible to vote.")
ages=int(input("enter your age:"))
print("if..else")
if ages>=18:
    print("eligible to vote")
else:
    print("not eligible to vote")
print("if..elif..else")
if age>6 and age<18:
    print("children")
elif age>=18 and age<60:
    print("youth")
else:
    print("old")
