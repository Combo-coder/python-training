import os


"""
	remove all .exe file in specify path 
(situation: there was a '.exe virus" that infected my PC and that of my friends)
"""
list_all_files = []

list_folder = []

list_files = []


def scanner(directory):
	list_all_files = os.listdir(directory)

	for files in list_all_files:
		dir_or_file = os.path.join(directory, files)
		
		if os.path.isdir(dir_or_file):
			list_folder.append(dir_or_file)

		else:
			list_files.append(dir_or_file)

folder = "E:/"

scanner(folder)

while len(list_folder) != 0:
	for path in list_folder:
		scanner(path)
		list_folder.remove(path)

for file in list_files:
	if (file.endswith('.exe')):
		os.remove(file)

print('fin de scanne et suppression')