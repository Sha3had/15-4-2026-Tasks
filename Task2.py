dic = {
    'Sunday' : [30, 31],
    'Mondsy' : [29, 30],
    'Tuesday' : [31, 30],
    'Wednesday' : [33,32],
    'Thursday' : [35,33],
    'Friday' : [28,30],
    'Saturday' : [25,27]
    }
'''
#the index refer to the week number 0 is week1, 1is week2 and so on(index -1)
for day, temps in dic.items():
    print(day, temps[0])
   
    
total = 0
for day, temps in dic.items():
    total += temps[1]
print(total)
avg = total / len(dic)
print(avg)'''


#adding temps for week3 by list
week3 = [30,31,33,32,29,28,30]
i =0
for key in dic.keys():
        dic[key].append(week3[i])
        i +=1
print(dic)

#adding temps for week4 by user input 
for day, temps in dic.items():
    temp = int(input(f"Enter the temp for {day} for week{len(temps)+1}: "))
    temps.append(temp)
print(dic)