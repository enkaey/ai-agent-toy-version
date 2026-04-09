import os
from config import MAX_CHARS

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


