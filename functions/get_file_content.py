import os
from config import SIZE_LIMIT


def get_file_content(working_directory, file_path):
    try:
        cwd = os.path.abspath(working_directory)
        targetPath = os.path.normpath(
            os.path.join(cwd, file_path)
        )

        if not os.path.commonpath([cwd, targetPath]) == cwd:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(targetPath):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        file = open(targetPath, "r")
        content = file.read(SIZE_LIMIT)
        if file.seek(10001):
            content += f'[...File "{targetPath}" truncated at {SIZE_LIMIT} characters]'
        return content

    except Exception as e:
        return f"Error: {e}"
