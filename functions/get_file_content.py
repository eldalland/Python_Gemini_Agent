import os
from pathlib import Path
from google.generativeai import types

def get_file_content(working_directory, file_path):
    try:
        full_path = os.path.join(working_directory, file_path)
        abs_path = os.path.abspath(full_path)
        abs_dir = os.path.abspath(working_directory)
        if not abs_path.startswith(abs_dir):
            return(f'Error: Cannot read "{file_path}" as it is outside the permitted working directory')
        if not os.path.isfile(abs_path):
            return(f'Error: Cannot read "{file_path}" as it is outside the permitted working directory')
        MAX_CHARS = 10000
        with open(abs_path, "r") as f:
            file_content_string = f.read(MAX_CHARS)
            file_content_string += f'[...File "{file_path}" truncated at 10000 characters]'
            return file_content_string
    
    except FileNotFoundError:
        return "Error: File or directory not found"
    except PermissionError:
        return "Error: Permission denied"
    except OSError as e:
        return f"Error: Operating system error - {str(e)}"
    except Exception as e:
        return f"Error: {str(e)}"
    
schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Returns file content as string up to 10000 characters",
    parameters={
        "type": "object",
        "properties": {
            "file_path": { 
                "type": "string",
                "description": "Path to the Python file to execute, relative to working directory.",
            }
        }
    }
)

