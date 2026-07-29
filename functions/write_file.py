import os
from pathlib import Path

schema_write_file = {
	"type": "function",
	"function": {
		"name": "write_file",
		"description": "Writes content to a file within the specified working directory, ensuring it is not outside the permitted directory. Use when the user asks to 'create' a file or 'write' to a file.",
		"parameters": {
			"type": "object",
			"properties": {
				"file_path": {
					"type": "string",
					"description": "The relative path to the file from the working directory."
				},
				"content": {
					"type": "string",
					"description": "The content to write to the file."
				}
			}
		}
	},
}

def write_file(working_directory: str, file_path: str, content: str) -> str:
	try:
		working_dir_abs = os.path.abspath(working_directory)
		target_path = os.path.normpath(os.path.join(working_dir_abs, file_path))
		
		valid_target_path = os.path.commonpath([working_dir_abs, target_path]) == working_dir_abs

		if not valid_target_path:
			return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
		if os.path.isdir(target_path):
			return f'Error: Cannot write to "{file_path}" as it is a directory'

		os.makedirs(os.path.dirname(target_path), exist_ok=True)
		with open(target_path, 'w') as f:
			f.write(content)
		return f'Successfully wrote to "{file_path}" {len(content)} characters written'
	except Exception as e:
		return f'Error: {str(e)}'


