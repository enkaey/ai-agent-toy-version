import os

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