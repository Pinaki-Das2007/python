for i in range(1,6):
    print(i)


print("While loop")


j = 1
while(j < 6):
    print(j)
    j = j +1

print("--------------------------------------")
l = [1,"Harry",False,"This","Rohan","Subham","Shubhi"]
k = 0
while(k< len(l)):
    print(l[k])
    k+=1


print("For loop ")

list = [1,4,6,234,6,764]

for item in list:
    print(item)

t = (1,4,6,234,6,764)
for item in t:
    print(item)

print("---------------- for loop with else  -------------------")
s = "harry"

for i in s:
    print(i)
else:
    print("No break in the loop ")