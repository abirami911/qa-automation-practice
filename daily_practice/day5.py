student = {"name" : "abi", "role" : "QA", "experience years" : 1}
print(student)
print(student.get("salary"))
print(student.get("salary", "not specified"))
for key, value in student.items():
   print(key,"-->",value)
try:
    print(student["salary"])
except KeyError:
    print("that key doesnt exist in the dictonary")
try:
    age = int(input("enter your age: "))
    print("next year you will be", age + 1)
except KeyError:
    print("that is not a valid number")
qa_tools = {
        "testrail" : "used for tracking test cases and results" ,
        "selenium" : "used for browser automation ",
        "postman" : "used for testing API"
        }
    for key, value in qa_tools.items():
            print(key,"-->",value)
    try:
            print(qa_tools["jira"])
    except KeyError:
            print("the tool is not in the dictonary")
        