import os
from pathlib import Path
from google.generativeai import types
def get_files_info(working_directory, directory="."):
    full_path = os.path.join(working_directory, directory)
    abs_path = os.path.abspath(full_path)
    abs_dir = os.path.abspath(working_directory)

    if not abs_path.startswith(abs_dir):
        return(f'Error: Cannot list "{directory}" as it is outside the permitted working directory')
    if not os.path.isdir(abs_path):
        return(f'Error: "{directory}" is not a directory')
    infolist = []
    for file in os.listdir(abs_path):
        abs_file_path = os.path.join(abs_path, file)
        filesize = os.path.getsize(abs_file_path)
        isdir = os.path.isdir(abs_file_path)
        filestring = f"{file}: file_size={filesize} bytes, is_dir={isdir}"
        infolist.append(filestring)
        dir_data ="\n - ".join(infolist)
    if directory == ".":
        result = f"\nResult for current directory:\n - {dir_data}\n"
    else:
        result = f"\nResult for '{directory}' directory:\n{dir_data}"
    return result

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters={
        "type": "object",
        "properties": {
            "directory": {
                "type": "string",
                "description": "The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            }
        }
    }
)

