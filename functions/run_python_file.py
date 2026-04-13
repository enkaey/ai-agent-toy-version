import os
import subprocess
import sys
from google.genai import types

def run_python_file(working_directory, file_path, args=None):
    try:
        wd_abs_path = os.path.abspath(working_directory)
        target_path = os.path.normpath(os.path.join(wd_abs_path, file_path))

        is_valid_path = os.path.commonpath([wd_abs_path, target_path]) == wd_abs_path

        if not is_valid_path:
            raise PermissionError(f'Cannot execute "{file_path}" as it is outside the permitted working directory')
        
        if not os.path.isfile(target_path):
            raise ValueError(f'"{file_path}" does not exist or is not a regular file')
        
        if not target_path.endswith(".py"):
            raise ValueError(f'"{file_path}" is not a Python file')
        
        command = [sys.executable, target_path]
        #If there are additional arguments, on top of the command specified:
        if args:
            command.extend(args)
        completed_process = subprocess.run(command, timeout=30, capture_output=True, text=True, check=True)

        to_return = ''
        if completed_process.returncode:
            to_return += f"Process exited with code {completed_process.returncode}\n"
        
        if not completed_process.stdout and not completed_process.stderr:
            to_return += f"No output produced\n"
        else:
            to_return += f"STDOUT: {completed_process.stdout}\nSTDERR: {completed_process.stderr}"


        return to_return
        
    except subprocess.TimeoutExpired:
        return "Error: Process timed out after 30 seconds."
    except subprocess.CalledProcessError as e:
        return f"Process exited with code {e.returncode}\nSTDERR: {e.stderr}"
    except Exception as e:
        return f"Error executing Python file: {e}"

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Invoked when the user wants to execute or run a specific Python script. Use this to extract the 'file_path' and any optional 'args' (list of strings) from requests like 'run the cleanup script' or 'execute test.py --verbose'. This structures the execution request for manual system verification.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The relative path to the .py file that needs to be executed (e.g., 'scripts/process_data.py')."
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="An optional list of command-line arguments to pass to the script.",
            )
        },
        required=["file_path"]
    )
)