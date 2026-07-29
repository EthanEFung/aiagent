import os

schema_get_files_info = {
	"type": "function",
	"function": {
		"name": "get_files_info",
		"description": "Lists files in a specified directory relative to the working directory, providing file size and directory status. Use when the user requests list files. If the user calls for the root assume it is at '.'",
		"parameters": {
			"type": "object",
			"properties": {
				"directory": {
					"type": "string",
					"description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
				},
			}
		}

	}
}


def get_files_info(working_directory: str, directory: str = ".") -> str:
	try:
		working_dir_abs = os.path.abspath(working_directory)
		target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))
		valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
		if not valid_target_dir:
			return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
		if not os.path.isdir(target_dir):
			return f'Error: "{directory}" is not a directory'

		output = ""
		for name in os.listdir(target_dir):
			path = os.path.join(target_dir, name)
			output += f"- {name}: file_size={os.path.getsize(path)} bytes, is_dir={os.path.isdir(path)}\n"
		return output.rstrip()
			
	except Exception as e:
		return f'Error: {str(e)}'


