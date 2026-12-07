import random
def losowanie():
	szuk=[]
	for i in range(4):
		szuk.append(random.randint(0,9))
	return szuk
print(losowanie())

