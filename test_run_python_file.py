from functions.run_python_file import run_python_file

def test():
	print(run_python_file("calculator", "main.py")) # prints usage instructions

	print(run_python_file("calculator", "main.py", ["3 + 5"])) # prints

	print(run_python_file("calculator", "tests.py")) # should run calculator tests

	print(run_python_file("calculator", "../main.py")) # should return error

	print(run_python_file("calculator", "nonexistent.py")) # should return error

	print(run_python_file("calculator", "lorem.txt")) # should return error

if __name__ == "__main__":
	test()

