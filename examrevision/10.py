f = open("file.txt")

line= f.readline()
# print(line,type(line))

# lines = f.readlines()
# print(lines,type(lines))

while(line != ""):
    print(line)
    line = f.readline()
f.close()



st = "Hey i am writing this line to test the append functionality"
f = open ("file.txt","a")
f.write(st)
f.close()

