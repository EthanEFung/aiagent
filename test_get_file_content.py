from functions.get_file_content import get_file_content

def test():
	result = get_file_content("calculator", "lorem.txt")
	print(f"lorem.txt length: {len(result)}")
	print(f"lorem.txt truncated: {'truncated' in result}")

	result = get_file_content("calculator", "lorem.txt")
	tests = [
		{ "directory": "calculator", "path": "main.py" },
		{ "directory": "calculator", "path": "pkg/calculator.py" },
		{ "directory": "calculator", "path": "/bin/cat" },
		{ "directory": "calculator", "path": "pkg/does_not_exist.py" },
	]
	for test_case in tests:
		result = get_file_content(test_case['directory'], test_case['path'])
		print(result)


if __name__ == "__main__":
	test()
