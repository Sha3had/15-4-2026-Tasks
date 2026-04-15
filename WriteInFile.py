myFile = open("C:\\Users\\shaha\\Desktop\\Data.txt", 'w')
myFile.write("Hello dear\nMy name is Shahad")
print("\nHello world!", file = myFile)
myFile.close()