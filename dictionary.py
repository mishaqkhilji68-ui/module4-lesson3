my_dict={'codingal': 2 ,'is':2  , 'best':2 , 'for': 2 , 'coding': 1}
print(my_dict)
K=1
c=0
for i in my_dict:
    if my_dict[i]==K:
        c=c+1
print(c)