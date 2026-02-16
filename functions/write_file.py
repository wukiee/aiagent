import os


def write_file(working_directory, file_path, content):
    try:
        cwd = os.path.abspath(working_directory)
        targetPath = os.path.normpath(
            os.path.join(cwd, file_path)
        )

        if not os.path.commonpath([cwd, targetPath]) == cwd:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        if os.path.isdir(targetPath):
            return f'Error: Cannot write to "{file_path}" as it is a directory'

        os.makedirs(os.path.dirname(targetPath), exist_ok=True)

        with open(targetPath, "w") as file:
            file.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f"Error: {e}"
