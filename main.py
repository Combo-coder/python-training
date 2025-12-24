import json

"""
exercise to help myself know how serialization is done (JSON serialization)

"""

class Character:

	def __init__(self, name, age, adress):
		self.name = name
		self.age = age
		self.adress = adress

	def change_name(self, new_name):
		self.name = new_name

	def change_age(self, new_age):
		self.age = new_age

	def change_adress(self, new_adress):
		self.adress = new_adress

def main():

	characters_list = []
	for i in range(10):
		new_char = Character("user"+str(i+1), 10+i, "residence"+str(i+1))
		characters_list.append(new_char)

	with open("data.json", 'w') as fic:
		
		for character in characters_list:
			
			data = {
				"name" : character.name,
				"age" : character.age,
				"adress" : character.adress
			}
			json.dump(data, fic, indent=4, separators=(',', ":"))

if __name__ == '__main__':
	main()