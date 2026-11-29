# Function defination 
def avg():
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    c = int(input("Enter third number: "))
    average = (a + b + c) / 3
    print(average)


# function call
avg()
avg()
avg()
avg()
avg()
avg()


print("--------- Function with arguments ---------")


def goodDay(name,ending):
    print("Good day" + name)
    print(ending)

goodDay("Pinaki","Have a good day")