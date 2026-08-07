# print("Om Namah Shivay!!!")

# mon_own = 50
# exp = 15
# expenses = exp * 1.03
# print(f"Money left = {mon_own-expenses}")

# user = input("Enter name: ")
# daysToBday = input("How many days until your birthday: ")
# print(f"Hi {user} you are {int(int(daysToBday)/7)+1} weeks away from your bday")

from operator import le
from traceback import print_tb
from functions import ret_names
import random

# zoo: list[str] = list()
# zoo.append("A")
# zoo.append("B")
# zoo.append("C")
# zoo.append("D")
# zoo.append("E")
# print(zoo)

# zoo.pop(3)
# print(zoo)

# zoo.append("F")
# print(zoo)

# zoo.pop(0)
# print(zoo)

# print(zoo[0:3])

# print(ret_names(firstname="f", lastname="l", age=2))

print(random.randint(0,100))
listval: list[int] = [1,2,4,2,1,3,4,5]

freqofnum_in_list: dict[int, int] = {}

for i in listval:
    freqofnum_in_list[i] = freqofnum_in_list.get(i,0)+1

#print(freqofnum_in_list)
prob_dict: dict[int,float] = {}

for k,v in freqofnum_in_list.items():
    prob_dict[k] = round((v/len(freqofnum_in_list))*100,2)
    
#print(prob_dict)

num_of_turns = 8
for k,v in prob_dict.items():
    print(f"Value of {k} will come {v*num_of_turns/100} times")