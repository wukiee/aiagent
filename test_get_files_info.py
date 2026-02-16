from functions import get_files_info as gfi

print("Results for current dircotry:")
print(gfi.get_files_info("calculator", "."))

print("Results for 'pkg' dircotry:")
print(gfi.get_files_info("calculator", "pkg"))

print("Results for '/bin' dircotry:")
print(gfi.get_files_info("calculator", "/bin"))

print("Results for '../' dircotry:")
print(gfi.get_files_info("calculator", "../"))
