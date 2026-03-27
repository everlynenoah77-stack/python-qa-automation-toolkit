tests = [
    {"test": "Call", "result": "Pass"},
    {"test": "SMS", "result": "Pass"},
    {"test": "Internet", "result": "Fail"},
    {"test": "signal", "result": "Pass"},
]

print("Running network tests...\n")

for test in tests:
    if test["result"] == "Pass":
        print(test["test"], "- Test Passed")
    else:
        print(test["test"], "- Test Failed")
        
