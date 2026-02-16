from google import genai
from google.genai import types
from functions import get_files_info as gfi


available_functions = types.Tool(
    function_declarations=[gfi.schema_get_files_info],
)
