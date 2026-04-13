import os
from google.genai import types

def write_file(working_directory, file_path, content):
    try:    
        wd_abs_path = os.path.abspath(working_directory)
        target_path = os.path.normpath(os.path.join(wd_abs_path, file_path.strip()))

        is_valid_path = os.path.commonpath([wd_abs_path, target_path]) == wd_abs_path

        if not is_valid_path:
            raise PermissionError(f'Cannot write to "{file_path}" as it is outside the permitted working directory')
        
        if os.path.isdir(target_path):
            raise IsADirectoryError(f'Cannot write to "{file_path}" as it is a directory')
        
        os.makedirs(os.path.dirname(target_path), exist_ok=True)
        
        with open (target_path, mode='w', encoding='utf-8') as file:
            file.write(content)
        
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f'Error: {e}'

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Use this tool when the user wants to create a new file, save code, or overwrite an existing file. It extracts the intended 'file_path' and the full string 'content' from the request. This allows the system to structure a write operation for manual approval.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The relative destination path, including filename and extension (e.g., 'src/utils.py')."
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The complete, verbatim text or code to be written into the file."
            )
        },
        required=["file_path", "content"]
    )
)