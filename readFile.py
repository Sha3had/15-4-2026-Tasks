#deal with txt files (Read)
myFile = open("C:\\Users\\shaha\\Desktop\\Data.txt")
#Read all lines in the file
line = myFile.readline()
count = 1 # To count number of lines 
while line != '':
    print(line)
    line = myFile.readline()
    count +=1
print(count)

#using another way
lines = myFile.readlines()
for line in range(len(lines)):
    lines[line] = int(lines[line].strip())
print(sum(lines) / len(lines))
print(myFile.read())
#must close the file
myFile.close()