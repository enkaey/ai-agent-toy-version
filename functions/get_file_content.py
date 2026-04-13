import os
from config import MAX_CHARS
from google.genai import types

def get_file_content(working_directory, file_path):
    try:    
        wd_abs_path = os.path.abspath(working_directory)
        target_path = os.path.normpath(os.path.join(wd_abs_path, file_path.strip()))

        is_path_valid = os.path.commonpath([wd_abs_path, target_path]) == wd_abs_path

        if not is_path_valid:
                raise PermissionError(f'Cannot read "{file_path}" as it is outside the permitted working directory')
            
        if not os.path.isfile(target_path):
                raise ValueError(f'File not found or is not a regular file: "{file_path}"')

        #Open file in read-only mode:
        with open(target_path, 'r', encoding='utf-8') as file:
            #Truncate to MAX_CHAR when reading the file
            content = file.read(MAX_CHARS)

            #file.read(MAX_CHARS) moves the pointer to the last character,
            if file.read(1):
                content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
            
        return content
    except Exception as e:
        return f"Error: {e}"

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Read the contents of a file from the local filesystem within the allowed working directory. Returns the text content or an error message if the file is missing or inaccessible.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
             "file_path": types.Schema(
                  type=types.Type.STRING,
                  description="The relative path to the file you want to read (e.g., 'src/main.py')."
             )
        },
        required=["file_path"]
    ),
)
