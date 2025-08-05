from functions.call_function import call_function
from functions.write_file import schema_write_file
from functions.run_python_file import schema_run_python_file
from functions.get_file_content import schema_get_file_content
from functions.get_files_info import schema_get_files_info
from google.generativeai import types
import google.generativeai as genai
import os
import sys
from dotenv import load_dotenv


load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")


genai.configure(api_key=api_key)


def main():
    system_prompt = """
You are a helpful AI coding agent.

For simple questions that don't require file operations, answer directly without using functions.

Only use functions when you need to:
- List files and directories (get_files_info)
- Read file contents (get_file_content)
- Execute Python files (run_python_file)
- Create or overwrite files (write_file)

If asked about how calculator renders, check the render file within the pkg file in the working directory.
If asked to fix a bug with arithmetic, you may overwrite part of the calculator.py file in the pkg folder to correct an error in the code with as minimal change as possible to the structure of the program.
When you're done with all file operations, provide a clear final summary.
All paths should be relative to the working directory.
"""
    user_prompt = sys.argv[1]

    messages = [
        {"role": "user", "parts": [
            f"{system_prompt}\n\nUser request: {user_prompt}"]}
    ]

    available_functions = types.Tool(
        function_declarations=[
            schema_get_files_info,
            schema_get_file_content,
            schema_run_python_file,
            schema_write_file
        ]
    )
    config = types.GenerationConfig(

    )
    if len(sys.argv) <= 1:
        raise Exception("Please enter a prompt.")
        return 1
    verbose = len(sys.argv) > 2 and sys.argv[2] == "--verbose"
    model = genai.GenerativeModel("gemini-1.5-flash")
    for i in range(20):
        try:
            response = model.generate_content(
                messages,
                tools=available_functions,
                )

        # Check if response has function calls
            has_function_calls = False
            for candidate in response.candidates:
                for part in candidate.content.parts:
                    if hasattr(part, "function_call") and part.function_call.name: 
                        has_function_calls = True
                        break
                if has_function_calls:
                    break

        # ALWAYS add AI's response to conversation (move this here!)
            messages.append(response.candidates[0].content)

        # If no function calls, check for final text response
            if not has_function_calls:
                if verbose:
                    print(f"DEBUG: response.text = {getattr(response, 'text', 'NOT FOUND')}")
                    print(f"DEBUG: response dir = {[attr for attr in dir(response) if not attr.startswith('_')]}")
                    print(f"DEBUG: candidates[0].content.parts:")
                    for i, part in enumerate(response.candidates[0].content.parts):
                        print(f"  Part {i}: {type(part)} - {getattr(part, 'text', 'no text attr')}")

                # Try multiple ways to get text
                final_text = ""

                # Method 1: response.text
                if hasattr(response, 'text') and response.text:
                    final_text = response.text


                # Method 2: Look in parts
                else:
                    for candidate in response.candidates:
                        for part in candidate.content.parts:
                            if hasattr(part, "text") and part.text:
                                final_text += part.text

                if final_text:
                    print(f"Final response:\n{final_text}")
                    break
                else:
                    print("No final text found anywhere")
                    break
            else:
                # Handle function calls ONLY when they exist
                function_responses = []
                for candidate in response.candidates:
                    for part in candidate.content.parts:
                        if hasattr(part, "function_call"):
                            function_call_result = call_function(
                                part.function_call, verbose)
                            if function_call_result is not None:
                                messages.append(function_call_result)
                                if verbose and function_call_result["parts"][0]["function_response"]["response"]:
                                    print(
                                        f"-> {function_call_result['parts'][0]['function_response']['response']}")
                        elif hasattr(part, "text"):
                            print(part.text)

            if verbose:
                print(f"User prompt: {user_prompt}")
                print(
                    f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
                print(
                    f"Response tokens: {response.usage_metadata.candidates_token_count}")

        except Exception as e:
            print(f"Error in iteration {i}: {e}")
            break


if __name__ == "__main__":
    main()
