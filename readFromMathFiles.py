from pathlib import Path
folderPath = Path('C:/Users/shaha/Desktop/Maths')
for file in folderPath.iterdir():
    if file.is_file():
            myFile = open(file)
            print('\nName is : ',myFile.readline().strip())
            print('Number is : ', myFile.readline().strip(),'\n')
            line = myFile.readline().strip()
            while line != '':
                print(line)
                line = myFile.readline().strip()
                if "Example" in line:
                    print("\n--- New Example ---\n")
            myFile.close()
