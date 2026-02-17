from google import genai
from google.genai import types
from functions import get_files_info as gfi
from functions import get_file_content as gfc
from functions import run_python_file as rpf
from functions import write_file as wf


available_functions = types.Tool(
    function_declarations=[
        gfi.schema_get_files_info,
        gfc.schema_get_file_content,
        rpf.schema_run_python_file,
        wf.schema_write_file,
    ],
)


def call_function(function_call, verbose=False):
    if verbose:
        print(f"Calling function: {function_call.name}({function_call.args})")
    else:
        print(f" - Calling function: {function_call.name}")

    functionMap = {
        "get_file_content": gfc.get_file_content,
        "get_files_info": gfi.get_files_info,
        "run_python_file": rpf.run_python_file,
        "write_file": wf.write_file,
    }

    functionName = function_call.name or ""

    if functionName not in functionMap:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=functionName,
                    response={"error": f"Unknown function: {functionName}"},
                )
            ],
        )

    args = dict(function_call.args) if function_call.args else {}
    args["working_directory"] = "./calculator"

    functionResult = functionMap[functionName](**args)

    return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=functionName,
                response={"result": functionResult},
            )
        ],
    )
