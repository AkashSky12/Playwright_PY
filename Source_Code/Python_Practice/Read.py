file = open('/Users/akash/c/Playwright_PY/Source_Code/Python_Practice/Test.txt')
#METHOD - 1 to read files
#Read all contents of the file
print(file.read())
#Read n number of characters by passing parameters
print(file.read(6))
#Read line by line from the file, will read from the current position
print(file.readline())

#METHOD - 2 to read files
#Print line by line using the readline method
line = file.readline()
while line!="":
    print(line)
    line = file.readline()

#METHOD - 3 to read files
#By using the readlines(), it'll get stored in the list
print(file.readlines())
for line in file.readlines():
    print(line)

file.close()
