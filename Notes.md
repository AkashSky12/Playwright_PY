# Playwright with Python
- Packages are like the jar files from JAVA
- Testing Framework used is pytest, which is like TestNG from Java
- Firstly install pytest, by pip3 install -U pytest
- Intall playwright for python, pip3 install pytest-playwright
- 
Mac OS:
1. mkdir e2e_tests
2. cd e2e_tests
3. python3 -m venv venv
4. source venv/bin/activate
5. pip install pytest-playwright
6. playwright install
7. playwright install

## Data Types in Python
1. Numeric(int, float, complex)
2. String(String can be created using single/double quotes) - "xxx"
3. List(Similar to ArrayList in Java) - []
4. Tuple(List and Tuple is almost same. However, Tuple is immutable-cannot update/delete/add) - ()
5. Dictionary(Similar to Hashmap in Java) - {} for both sets and dictionary

## Functions
It is a group of related statements that prepare a specific task

## Object Oriented Principles in Python
- Classes: user defined blueprint or prototype
Ex: For calculator application: operations like sum, sub, mul and div. So class is calculator and the methods are sum...
- Class will have methods, class variables, instance variables, constructors
- To create a object of a class we need to just call the class name with braces. With the object created we can either call method or variables created within the class
- Constructor is a method which is automatically called, when we create a object for any class. If no constructor is created then the default constructor is called
- "Self" should be used dy default in methods that are created under a class
- To create a constructor in python we use __init__(self)
- "Self" is Object in python, all objects are caught in python method using 'self'
- There are two types of variables in all PL. 1. Class variables 2. Instance Variables
- The variables created inside a class is called class variables and the variables created inside the constructor is called the instance variables
- Class variables are constant, whereas the instance variables differs for every object
- To call the call variables use classname. or self. as directly calling the variable by name will not work in Python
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

## PyTest Basics:
- Pytest is a testing framework which python supports
- In Pytest execution tests are recognized if keyword 'test' is present either in beginning or in the end of the function name

## Fixtures:
- Fixture is reusable environment wrapper, used to setup data and tear down data, receive the data
- It provides a way to create a reusable code, so that it can be shared across multiple test cases. Like BaseClass. This can be achieved by adding an annotation @pytest.fixture and copy the function name and pass it as parameter to the test to be used
- Important don't forget the main thing is parameter linkage of the BaseClass in all methods
Ex: @pytest.fixture(scope="module")
        def moduleClass():
        print("I'm the module BaseClass!")

        def test_firstTest(moduleClass):
        print("This is the First test")
- There is a scope parameter to the fixture. When set as "function" it runs every time before a test execution,if it is set to module it'll run only once before executing any tests in the same file. There is also "class" it is used when the file is declared in the class format, which also works like "module".
Ex: @pytest.fixture(scope="function")
    def BaseClass():
        print("I'm the BaseClass!")
- There is another scope called "session". Here we create a new file called "conftest.py" in the same directory and we use this as a global file for all the fixtures, it'll run only once before executing any tests in the file
- To run all the test cases in the folder: first make sure all test case files and method names within the files starts with test, and then go to the correct location where all the test cases are present and then use the command pytest -s #-s will show the print statements in console. To run the individual files use pytest -s file_name. Also, to run a single test case from a file use the command pytest -s file_name::test_case_name
- We can get data also into the test using fixture by return statements
- Another way to pass data to test cases is using the "yield" keyword. It separates between pre-condition and post-condition executions. The execution happens like first the fixture class will run and pre-conditions will get executed after that "yield" here the execution pauses and next executes the test case steps, once the testcase is executed return to yield and executes the post-conditions. #So basically we can handle setup and tear-down setup in a single fixture using "yield"
- To skip any test_case execution use, @pytest.mark.skip
- Grouping the test cases in the pytest for execution use, @pytest.mark.smoke ,above all the test cases to group. And then use the command, pytest -m smoke , (m - mark) in terminal to run all test cases with a specific tag
-

## Playwright Notes:
- To enable auto suggestion we need to import page class and playwright.sync_api
Ex: from playwright.sync_api import Page
    def test1(page:Page):
- After installing playwright, pytest-playwright package which integrates pytest and playwright in the project
- There is a global fixture called playwright, which is already available through the package and we need not call it in any test case method as it'll be automatically recognized by the IDE
- playwright.chromium.launch() - will help in simulating realtime browser engine. Chromium is used by google chrome and edge
- To work on firefox execution of playwright tests use 
Ex: def test_firefox(playwright : Playwright):
    firefoxBrowser = playwright.firefox
- By default the execution of playwright happens in headless mode, so while launching we need to specify browser=playwright.chromium.launch(headless=False)
- context = browser.new_context() - used for opening browser in incognito, basically used for login with different accounts with skipping cookies and cache
- page = context.new_page() - used to open a new browser page
- page.goto(URL) - for going to the website
- There is also a page fixture we can directly use instead of playwright where browser and context objects are handled internally. And page fixture is used only with chromium with headless mode
- Locators in Playwright:
    1. For most of the text boxes, radio buttons or checkboxes, we can mostly use the label attached like username, password etc. Ex: page.get_by_label("userName"). Limitations of label tag, first the element must have a label tag to use it here and the element should be wrapped inside the label tag. Else the reference of the id should be linked and sameod id in label tag
    2. To enter/input the text in a textbox, use 'fill'. Ex: page.get_by_label("userName").fill("rahulshettyacademy")
    3. get_by_role, this is basically used to identify the element directly in the application, like checkbox, alert, list, tree, dropdown~combobox
    4. To select an item from 'select' dropdown/combobox, we can use page.get_by_role("combobox").select_option("option_value from inspect element")
    5. If there are many buttons and we need to get one, like sign-in button, we can use get_by_role("button", name="Value_of_the_button")
    6. We can use time.sleep(3000) to pause the execution
    7. We can use common selector that is CSS selector for all others. For any id use #id, for classname use .className, can also use tagName but not consistent
    8. For clicling on checkbox we also have .check() instead of .click()
    9. While using generic locators and locating an element we need to filter
    Ex: page.locator(".card-title").filter(has_text="iPhoneX")
    10. page.get_by_text(" Checkout") can be used for partial text also
    11. To handle child window, we need to use the python closure
    Ex: with page.expect_popup() as newPage_info:
            page.locator(".blinkingText").click()
            childPage = newPage_info.value
    12. To get the text from an element we can use, .text_content() and then print 
    13. To compare expected value to actual value use, will return true/false
        word = text.split("at")
        email_id = word[1].strip().split(" ")[0]
        assert email_id == "mentor@rahulshettyacademy.com"
    14. To check if the element is visible, element.to_be_visible(). To check if element is invisible, element.to_be_hidden()
    15. To handle alert window, we need to first create an 'on' event, which consists of event and function, the function defined within a single line can be declared by anonymous function. This can be created using the keyword 'lambda'
    Ex: page.on("dialog", lambda dialog: dialog.accept())
    16. To handle iframes in a web page, pageFrame = page.frame_locator("-locator-")
    17. To validate specific text in the webpage
    Ex: expect(pageFrame.locator("body")).to_contain_text("-TEXT-")
    18. To mouse over an element, page.locator("-locator-").hover()
    19. To retrieve values from web tables in the webpage use: th, tr and td
    20. Record and playback in playwright, use terminal:
        - Playwright codegen - Pass the URL without any quotes-
        Ex: playwright codegen https://akashsimon.com - this opens the website in browser and inspector for generating code, continue doing a manual flow and reuse the code generated in inspector for automation.
        - Playwright will open the browser and the playwright inspector
        - Perform manual flow of testing and it'll capture all the code in inspector, you can check and verify as required

## Web-API Automation
- In Python JSON will be printed as a dictionary
- To call a method within another method of the same class, we can just use the self keyword
- To have API integrated with web, first create a separate Utils folder and have a separate file for APIutils
- To make API calls using playwright, use "request" - "request "which is like chromium for API, to make API calls
Ex: #Fetch Order ID
    def createOrder(self, playwright : Playwright):
        api_request_context = playwright.request.new_context(base_url="https://rahulshettyacademy.com/")
        response = api_request_context.post("/api/ecom/order/create-order", data=orderpayload,
        headers={"Authorization": loginToken, "Content-Type": "application/json" })
        print(response.json())

## How to intercept network responses - Intercept meaning mocking api response
- To mock the data first we need to inform the playwright to start listening to the network call
- Basically like handling the child window in the browser, in api it is event listeners by using "route"
- "route" basically gets all information about the api call
- The response got back from server can be tweaked using the "fulfill" method
Ex:fakePayloadOrderResponse = {"data": [], "message": "No Orders"}
    def intercept_response(route):
    route.fulfill(
        json = fakePayloadOrderResponse
    )
- Once the login is done the browser remembers the user by storing the login token in the console->Application->local storage->key: token
- Any JS code that we need to pass through Python, we need to use triple quotes("""xxx""")
- Bypassing logging in application browser, by placing key/value of token in the local storage of browser automation
Ex: #Script to inject token in session local storage
    page.add_init_script(f"""localStorage.setItem('token', '{getToken}')""")

## Playwright Framework
1. Avoid hard coding test data.
2. Externalize test data. Ex:XML, Data-driven, JSON
3. Implement page object model(POM) pattern, for page locators
4. Centralize reusable code. Ex: utils.py and conf.py
5. Define global environment variables
6. Apply grouping/tagging or run targeted tests
7. Generate HTML reports
8. Capture logs and screenshots
9. CI/CD integration with Jenkins
10. Integrate Cucumber BDD

- To store all credentials in a framework, we can first create a folder named data, then create a JSON file inside and will create a util to convert the JSON to python object i.e, list & dictionaries and access them in the code
- To convert JSON file to Python object use the below syntax:'f' used below is for stream object
Ex: with open("File-Name.json") as f:
    test_data = json.load(f)    #load() - is method that converts json file into python objects
    user_cred_list = test_data["dictionary name in credentials.json"]
@pytest.mark.parametrize("user_cred", user_cred_list)
def test_e2e_WebApi(playwright : Playwright, user_cred):
- When pytest annotations are used, we by default need to have fixtures, these fixtures should be created in the conf.py files
Ex: @pytest.fixture
def user_cred(request):
    return request.param
- The conf.py file identifies the parameter of the test be identified by the conf.py file. For that we use a keyword 'request' which is a global request parameter, used to access global environment variables as well as local pytest function variables
- To access local variables, we should use "request.param". To access global/configuration variables, we should use "request.config.getoption('value_passed_in_terminal')"
- For locator separation we can create a folder called pageObjects and keep all individual page locator separate in separate files. Ex: pageObjects -> loginPage.py, dashboardPage.py, orderPage.py
- To use/connect the page object from the tests to the pageObject's file, constructors created within the pageObject file can be used to achieve it
- How to get rid of object creation every-time hwn we access a new page
Ex: Adding the dashBoard.py page object creation, in loginPage.py
- Configuring and running global runtime variable in playwright
Ex: To run test on any browser from terminal: pytest testfile.py --browser_name firefox
- Also, we can create a fixture in global file conftest.py to make the above easy instead of writing same code
- 