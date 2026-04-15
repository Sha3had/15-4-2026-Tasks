dic = {
    'Sunday' : 30,
    'Mondsy' : 29,
    'Tuesday' : 31,
    'Wednesday' : 33,
    'Thursday' : 35,
    'Friday' : 28,
    'Saturday' : 25
    }


#calculate the avrg of the Temp
print(round(sum(dic.values()) / len(dic)))
maxm = max(dic.values())
print('Min Temp',min(dic.values()))
#iterate the value of the max value
for item in dic.items():
    if item[1] == maxm:
        print(item[0])
#way2 to iterate the value of the max value        
for day, temp in dic.items():
    if temp == maxm:
        print(day)

print(len(dic))
#first way to iterate key, value
for key in dic:
    print(key, dic[key])
#put these data in a list as tuples
lastWeekTemp = []    
for key in dic:
    lastWeekTemp.append((key, dic[key]))
print(lastWeekTemp)    