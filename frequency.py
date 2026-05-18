dict = {'s1' : 30, 's2' : 32, 's3' : 30, 's4' : 30}             
n = 30
count = 0
for key in dict :
    if dict[key] == n:
        count = count + 1
print("Frequency of n is : " , count)        