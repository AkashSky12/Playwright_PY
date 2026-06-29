#Read the file and store all the lines in the list
#Reverse the list
#Write the list back to the file

with open('/Users/akash/c/Playwright_PY/Source_Code/Python_Practice/Test.txt', 'r') as reader:
   content = reader.readlines()
   reversed(content)
   with open('/Users/akash/c/Playwright_PY/Source_Code/Python_Practice/Test.txt', 'w') as writer:
      for line in reversed(content):
         writer.write(line)