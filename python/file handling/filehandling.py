'''file=open("text_file.txt",'r')
data=file.read()
print(data)
file.close()'''

'''with open("text_file.txt",'r')as file:
    data = file.read()
print(data)'''

with open("text_file.txt",'r')as file:
    for line in file:
        print(line)
        
with open("text_file.txt",'r')as file:
    data = file.read()
print(data)
for line in file:
    for word in line:
            print(word)


with open("text_file.txt",'w') as file:
    file.write("python")

    


