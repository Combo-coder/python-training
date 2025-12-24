import os

all_list = [i**2 for i in range(20)]

other_list = all_list[4:]

for d in all_list:
	print(d)

print("---------------------------------------------------------------------------------")

for d in other_list:
	print(d)


os.system('pause')