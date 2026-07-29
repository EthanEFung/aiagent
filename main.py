import os
import argparse
import json
import sys
from dotenv import load_dotenv
from openai import OpenAI
from prompts import system_prompt
from functions.call_function import available_functions, call_function



def main():
	parser = argparse.ArgumentParser(description="Chatbot")
	parser.add_argument("user_prompt", type=str, help="User prompt")
	parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
	args = parser.parse_args()

	load_dotenv()
	api_key = os.environ.get("OPENROUTER_API_KEY")
	if api_key is None:
		raise RuntimeError("OPENROUTER_API_KEY environment variable is not set. Please set it in your .env file.")

	client = OpenAI(
		base_url="https://openrouter.ai/api/v1",
		api_key=api_key
	)

	messages = [
		{ "role": "system", "content": system_prompt },
		{ "role": "user", "content": args.user_prompt }
	]

	step = 0
	for _ in range(20):
		step += 1
		response = client.chat.completions.create(
			model="openrouter/free",
			messages=messages,
			temperature=0,
			tools=available_functions,
		)
		if response.usage is None:
			raise RuntimeError("Response usage is None. Please check your API key and model availability.")
		
		if args.verbose:
			print(f"Prompt tokens: {response.usage.prompt_tokens}")
			print(f"Response tokens: {response.usage.completion_tokens}")

		if response.choices[0].message.content is not None:
			print(response.choices[0].message.content)

		message = response.choices[0].message
		messages.append(message)

		if not message.tool_calls:
			break

		for tool_call in message.tool_calls:
			if tool_call.type != "function":
				continue
			function_args = json.loads(tool_call.function.arguments or "{}")
			result_message = call_function(tool_call, verbose=args.verbose)
			messages.append(result_message)
			if 'content' not in result_message:
				raise Exception("Result message does not contain 'content'. Please check the function implementation.")
			if args.verbose:
				print(f"-> {result_message['content']}")
	if step == 20:
		print("Maximum number of steps reached. Stopping the conversation.")
		sys.exit(1)


if __name__ == "__main__":
    main()
