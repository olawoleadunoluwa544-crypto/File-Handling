file=open("intoduction.txt", 'w')
file.write("I am 14 years old and in year 9. For me GCSE subjects, I chose computer science, geography, business, french and triple science. \nI enjoy learning physics and maths and I like playng basketball and badminton. I also enjoy playing online games. \nAlthough I am not very good yet, I would like to learn french.")
file.close()

file=open("intoduction.txt", 'a')
file.write("\n Mary")
file.close()

file=open("intoduction.txt", 'r')
print(file.read())
file.close()