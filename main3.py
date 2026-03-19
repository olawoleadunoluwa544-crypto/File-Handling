file=open("sample.txt", 'w')
file.write("This content has been overwritten...")
file.close()

file=open("sample.txt", 'r')
print(file.read())
file.close()