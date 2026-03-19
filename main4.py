file=open("sample.txt", 'a')
file.write("\nthis is added content...")
file.close()

file=open("sample.txt", 'r')
print(file.read())
file.close()