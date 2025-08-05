import os 
import subprocess
from pathlib import Path
from google.generativeai import types

def run_python_file(working_directory, file_path):
    full_path = os.path.join(working_directory, file_path)
    abs_path = os.path.abspath(full_path)
    abs_dir = os.path.abspath(working_directory)
    
    if not abs_path.startswith(abs_dir):
        return f'Error: Cannot execute "{abs_path}" as it is outside the permitted working directory'
    if not os.path.exists(abs_path):
        return f'Error: File "{abs_path}" not found.'
    if not abs_path.endswith(".py"):
        return f'Error: "{abs_path}" is not a Python file.'
    
    try:
        result = subprocess.run(
            ["python", abs_path], 
            capture_output=True, 
            text=True, 
            timeout=30, 
            cwd=abs_dir
        )
        
        if result.stdout == "" and result.stderr == "":
            return "No output produced."
        
        formatted_output = f"""STDOUT:
{result.stdout.strip() if result.stdout else '(empty)'}

STDERR:
{result.stderr.strip() if result.stderr else '(empty)'}"""
        
        if result.returncode != 0:
            formatted_output += f"\n\nProcess exited with code {result.returncode}"
            
        return formatted_output

    except Exception as e:
        return f"Error executing Python file: {e}"

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a Python file and returns its output. Use this when the user asks to run, execute, or start a Python file.",
    parameters={
        "type": "object",
        "properties": {
            "file_path": {
                "type": "string",
                "description": "Name of the Python file to execute (e.g., 'tests.py', 'main.py')",
            }
        },
        "required": ["file_path"]
    }
)