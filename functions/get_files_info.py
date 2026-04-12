import os
from google.genai import types

def summarise_dir_list(target_dir, item):
    item_path = os.path.join(target_dir, item)
    file_size = os.path.getsize(item_path)
    is_dir = os.path.isdir(item_path)
    return f"- {item}: file_size={file_size} bytes, is_dir={is_dir}"

def get_files_info(working_directory, directory = "."):
    #Initialising it here, so it can safely be called in the except block
    summary_header = f"Result for '{"current" if directory == "." else directory}' directory:"

    try:
        #Get absolute path of the working directory
        wd_abs_path = os.path.abspath(working_directory)
        #Normalise and join the directory to the absolute path.
        #This is a static join. Even if the path doesn't exist yet.
        target_dir = os.path.normpath(os.path.join(wd_abs_path, directory.strip()))

        #Actually check if the target_dir is in the wd_abs_path
        #Commonpath finds the longest common path between the two paths
        #So, we identify if the target_dir is within wd_abs_path
        valid_target_dir = os.path.commonpath([wd_abs_path, target_dir]) == wd_abs_path


        if not valid_target_dir:
            raise PermissionError(f'Cannot list "{directory}" as it is outside the permitted working directory')
        
        if not os.path.isdir(target_dir):
            raise ValueError(f'"{directory}" is not a directory')
        
        target_dir_list = os.listdir(target_dir)
        dir_summary = "\n".join([summarise_dir_list(target_dir, item) for item in target_dir_list])
        
        
        return f"{summary_header}\n{dir_summary}"
    except Exception as e:
        return f"{summary_header}\nError: {e}"
    
schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)