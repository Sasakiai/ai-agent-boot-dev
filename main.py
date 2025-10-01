import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types

from config import AI_MODEL, AI_SYSTEM_PROMPT
from functions.get_file_content import schema_get_file_content
from functions.get_files_info import schema_get_files_info
from functions.run_python_file import schema_run_python_file
from functions.write_file import schema_write_file


def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)

    verbose = "--verbose" in sys.argv
    args = []

    for arg in sys.argv[1:]:
        if not arg.startswith("--"):
            args.append(arg)

    if not args:
        sys.exit(1)

    user_prompt = " ".join(args)

    if verbose:
        print(f"User prompt: {user_prompt}")

    messages = [types.Content(role="user", parts=[types.Part(text=user_prompt)])]
    available_functions = types.Tool(
        function_declarations=[
            schema_get_files_info,
            schema_get_file_content,
            schema_write_file,
            schema_run_python_file,
        ]
    )

    generate_content(client, messages, available_functions, verbose)


def generate_content(client, messages, available_functions, verbose):
    r = client.models.generate_content(
        model=AI_MODEL,
        contents=messages,
        config=types.GenerateContentConfig(
            tools=[available_functions], system_instruction=AI_SYSTEM_PROMPT
        ),
    )

    if verbose:
        print(f"Prompt tokens: {r.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {r.usage_metadata.candidates_token_count}")

    if r.function_calls:
        for fn in r.function_calls:
            print(f"Calling function: {fn.name}({fn.args})")

    print("Response:")
    print(r.text)


if __name__ == "__main__":
    main()
