a =input("Enter the number:")
print(f"Multiplication table of {a}")

try:
    for i in range(1,11):
        print(f"{a} * {i} = {int(a)*i}")

except ValueError :
    print("Number entered is not an integer .")


except IndexError:
    print("Index out of range error")

