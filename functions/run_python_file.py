import os
import subprocess

schema_run_python_file = {
	"type": "function",
	"function": {
		"name": "run_python_file",
		"description": "Executes a Python file within the specified working directory, ensuring it is a valid Python file and not outside the permitted directory. Python files come with the '.py' file extension. Use when the user intends to 'execute' or 'run' a file. If the user gives an explicit path, assume the file exists and is executable.",
		"parameters": {
			"type": "object",
			"properties": {
				"file_path": {
					"type": "string",
					"description": "The relative path to the Python file from the working directory."
				},
				"args": {
					"type": "array",
					"description": "Optional list of arguments to pass to the Python script.",
					"items": {
						"type": "string"
					}
				}
			}
		}
	},
}

def run_python_file(working_directory: str, file_path: str, args: list[str] | None = None) -> str:
	try:
		working_directory_abs_path = os.path.abspath(working_directory)
		target_abs_path = os.path.normpath(os.path.join(working_directory_abs_path, file_path))

		if os.path.commonpath([working_directory_abs_path, target_abs_path]) != working_directory_abs_path:
			return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
		if os.path.isfile(target_abs_path) is False:
			return f'Error: "{file_path}" does not exist or is not a regular file'
		if target_abs_path.endswith('.py') is False:
			return f'Error: "{file_path}" is not a Python file'

		command = ["python3", target_abs_path]
		command.extend(args or [])

		cmp_process = subprocess.run(command, capture_output=True, text=True, timeout=30, cwd=working_directory_abs_path)

		output = ""
		if cmp_process.returncode != 0:
			output += f"Process exited with code {cmp_process.returncode}\n"
		if cmp_process.stdout is None and cmp_process.stderr is None:
			output += "No output was produced\n"
		else:
			if cmp_process.stdout:
				output += f"STDOUT: {cmp_process.stdout}\n"
			if cmp_process.stderr:
				output += f"STDERR: {cmp_process.stderr}\n"
		return output



	except Exception as e:
		return f"Error: executing Python file: {e}"
