from .get_file_content import get_file_content
from .get_files_info import get_files_info
from .run_python_file import run_python_file
from .write_file import write_file
from google.generativeai import types

def call_function(function_call_part, verbose=False):
    if not function_call_part.name or function_call_part.name.strip() == "":
        if verbose:
            print(f"Warning: Empty function name received")
        return None  # Don't return anything for invalid calls
    
    # Create a mapping of function names to actual functions
    function_map = {
        "get_files_info": get_files_info,
        "get_file_content": get_file_content,
        "run_python_file": run_python_file,
        "write_file": write_file
    }

    function_name = function_call_part.name
    function_args = {}  # Initialize ONCE, outside the loop
    
    if function_call_part.args:
        for key, value in function_call_part.args.items():
            # Extract the actual value from the protobuf Value structure
            if hasattr(value, 'string_value'):
                function_args[key] = value.string_value
            elif hasattr(value, 'number_value'):
                function_args[key] = value.number_value
            elif hasattr(value, 'bool_value'):
                function_args[key] = value.bool_value
            else:
                function_args[key] = str(value)  # fallback

    function_args["working_directory"] = "./calculator"  # Add working_directory ONCE
   
    
    if verbose:
        print(f"Calling function: {function_call_part.name}({function_call_part.args})")
    else:
        print(f" - Calling function: {function_call_part.name}")
    
    if function_call_part.name in function_map:
        result = function_map[function_name](**function_args)
  
        call_content = {
            'role': "tool",
            'parts': [{
                "function_response": {
                    "name": function_name,
                    "response": {"result": f"{result}"},
                }
            }],
        }
        return call_content
    else:
        content = {
            "role": "tool",
            "parts": [{
                "function_response": {
                    "name": function_name,
                    "response": {"error": f"Unknown function: {function_name}"}
                }
            }]   
        }  
        return content