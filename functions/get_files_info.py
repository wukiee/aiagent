import os
from google import genai
from google.genai import types


def get_files_info(working_directory, directory="."):
    try:
        cwd = os.path.abspath(working_directory)
        targetPath = os.path.normpath(
            os.path.join(cwd, directory)
        )

        if not os.path.commonpath([cwd, targetPath]) == cwd:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        dirContentsReport = []

        listDirItems = os.listdir(targetPath)
        for item in listDirItems:
            fileSize = os.path.getsize(f"{targetPath}/{item}")
            isDir = os.path.isdir(f"{targetPath}/{item}")
            dirContentsReport.append(
                f"- {item}: file_size={fileSize} bytes, is_dir={isDir}"
            )
    except Exception as e:
        return f"Error: {e}"

    return "\n".join(dirContentsReport)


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
