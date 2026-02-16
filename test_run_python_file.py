from functions import run_python_file as gfi


print(gfi.run_python_file("calculator", "main.py"))
print(gfi.run_python_file("calculator", "main.py", "3 + 5"))
print(gfi.run_python_file("calculator", "tests.py"))
print(gfi.run_python_file("calculator", "../main.py"))
print(gfi.run_python_file("calculator", "nonexistent.py"))
print(gfi.run_python_file("calculator", "lorem.txt"))
