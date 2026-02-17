import os
from config import SIZE_LIMIT
from google import genai
from google.genai import types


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


schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Read file contents",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to read file, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)
