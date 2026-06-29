# Playwright with Python
- Packages are like the jar files from JAVA
- Testing Framework used is pytest, which is like TestNG from Java
- Firstly install pytest, by pip3 install -U pytest
- Intall playwright for python, pip3 install pytest-playwright
- 
- 
- 

## Data Types in Python
1. Numeric(int, float, complex)
2. String(String can be created using single/double quotes)
3. List(Similar to ArrayList in Java)
4. Tuple(List and Tuple is almost same. However, Tuple is immutable-cannot update/delete/add)
5. Dictionary(Similar to Hashmap in Java)

# Functions
It is a group of related statements that prepare a specific task

# Object Oriented Principles in Python
- Classes: user defined blueprint or prototype
Ex: For calculator application: operations like sum, sub, mul and div. So class is calculator and the methods are sum...
- Class will have methods, class variables, instance variables, constructors
- To create a object of a class we need to just call the class name with braces. With the object created we can either call method or variables created within the class
- Constructor is a method which is automatically called, when we create a object for any class. If no constructor is created then the default constructor is called
- To create a constructor in python we use __init__(self)
- "Self" is Object in python, all objects are caught in python method using 'self'
- There are two types of variables in all PL. 1. Class variables 2. Instance Variables
- The variables created inside a class is called class variables and the variables created inside the constructor is called the instance variables
- Class variables are constant, whereas the instance variables differs for every object
- To call the call variables use classname. or self. as directly calling the variable by name will not work in Pyhton
- Self keyword is mandatory for calling variables names into method
- Instance variables and Class variables have whole different meaning
- New Keyword is not required, when you create a object
- Inheritance is basically acquiring properties from parent class
- While inheriting if we have a constructor which is not default, then we need to call parent constructor in child constructor
- Text File operations in Python
    - Firstly open the text file using file = open('/path of the file' 
    - Other way to open text file is with open('/path to file', 'r/w') as file: and this does not require the file.close() step. Also we can specify the mode of file if read or write
    - By default it's read mode
    - When we open a file at the end we need to close it file.close()
    - To read the contents of the file use file.read()
    - File in 'w' mode will replace it's current text, save the file with the new contents

PyTest Basics:
- Pytest is a testing framework which python supports
- In Pytest it will recognize the test if keyword 'test' is present either in beginning or in the end of the function name
Fixtures
- It provides a way to create a reusable code, so that it can be shared across multiple test cases 