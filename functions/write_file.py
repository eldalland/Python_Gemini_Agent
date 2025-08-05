import os
from pathlib import Path
from google.generativeai import types

def write_file(working_directory, file_path, content):
    try:
        full_path = os.path.join(working_directory, file_path)
        abs_path = os.path.abspath(full_path)
        abs_dir = os.path.abspath(working_directory)

        if not abs_path.startswith(abs_dir):
            return(f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory')
        if not os.path.exists(abs_path):
            os.makedirs(abs_path)
        with open(abs_path, "w") as f:
            f.write(content)
            return(f'Successfully wrote to "{file_path}" ({len(content)} characters written)')
    except FileNotFoundError:
        return "Error: File or directory not found"
    except PermissionError:
        return "Error: Permission denied"
    except OSError as e:
        return f"Error: Operating system error - {str(e)}"
    except Exception as e:
        return f"Error: {str(e)}"
    
schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Takes in working directory, filepath, and a string, then writes the content of the supplied string to the content of the file.",
    parameters={
        "type": "object",
        "properties": {

            "file_path": { 
                "type": "string",
                "description": "Path to the Python file to execute, relative to working directory.",
            },
            "content" : {
                "type" : "string",
                "description" : "supplied string argument."
            }
        }
    }
)
