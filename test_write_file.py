from functions import write_file as gfi

print(gfi.write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum"))
print(gfi.write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"))
print(gfi.write_file("calculator", "/tmp/temp.txt", "this should not be allowed"))
