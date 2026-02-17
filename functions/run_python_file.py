import os
import subprocess
from google import genai
from google.genai import types


def run_python_file(working_directory, file_path, args=None):
    try:
        cwd = os.path.abspath(working_directory)
        targetPath = os.path.normpath(
            os.path.join(cwd, file_path)
        )

        if not os.path.commonpath([cwd, targetPath]) == cwd:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(targetPath):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if file_path.split(".")[-1] != "py":
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", targetPath]
        if args:
            command.extend(args)
        runner = subprocess.run(
            command, cwd=cwd, capture_output=True, text=True, timeout=30)
        if runner.returncode != 0:
            return f"Process exited with code {runner.returncode}"
        if runner.stderr is None and runner.stdout is None:
            return "No output produced"
        if runner.stdout:
            return f"STDOUT: {runner.stdout}"
        if runner.stderr:
            return f"STDERR: {runner.stderr}"

    except Exception as e:
        return f"Error: {e}"


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Execute Python files with optional arguments",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to the file to execute, relative to the working directory (default is the working directory itself)",
            ),
            "args": types.Schema(
                type=types.Type.STRING,
                description="List of arguments to pass to the file to run ( default is  None)",
            ),
        },
    ),
)
