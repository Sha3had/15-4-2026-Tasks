#Sapareted based on The 
myFile = open("C:\\Users\\shaha\\Desktop\\Data.txt")
para = myFile.read().split()
print("Tha words are: ",para)
print("The total number of words is: ", len(para))
theList = []
rep = 0
for i in range(len(para)):
    if para[i].lower().strip() == "the":
        rep +=1
        theList.append(i)
print(theList)
print("The number of 'the' in the paragraph is = ", rep)
for j in range(len(theList)):
    if j == len(theList)-1:
        print(para[theList[j]:])
    else:
        print(para[theList[j]:theList[j+1]])    
myFile.close()