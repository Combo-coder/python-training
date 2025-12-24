# -*- coding:utf-8 -*-

""" ABOUT ME ?

		@Autor : Bob_dev
		email: ... $!£ state secret @!%! ...

"""

""" WHAT DOES THIS SCRIPT DO ??

			This script allows you to "encrypt" the data of a folder

"""


""" HOW CAN YOU USE IT ?

	Go to the folder where you want your files to be encrypted, Copy the path and Paste it in 'encrypted_path' variable

	You  can also change the 'encryption extension' to put what you want, BUT DON'T FORGET THE "."(dot) 

	RM : change all '\' in the path by '/'

"""


"""
	I put a lot of comments to help everyone
"""

import os

# path where you want data to be crypted
encrypted_path = "D:/Developpement/PyProject/Projets simple/test" # Path

# default = c:/users/.../desktop/encrypted_path

# encryption extension
encryption_extension = ".bobCryption"

end = "\a"

# list that take all files and folders in your given path
list_all = []

# split files from folders
list_files = []

list_paths = []

# is it crypted ?
file_data = encrypted_path + '/crypteddata.binary'  # file to keep the last crypted value as boolean (file name = "encrypted data.binary")
last_crypted_value = ''

if os.path.exists(file_data):
	bool_file = open(file_data, 'r')
	last_crypted_value = bool_file.read()
	bool_file.close() 

crypted = bool(last_crypted_value) # False if 'last_crypted_value' is empty, then all files are de-crypted


def write_in_file(text):
	bool_file = open(file_data, 'w')
	bool_file.write(text)
	bool_file.close()



def encrypt_file(file):

	"""
		this function ADD another EXTENSION to files then they cannot be opened by default program

	"""

	# check if it's not already crypted

	if not file.endswith(encryption_extension):
		new_file_name = file + encryption_extension
		os.rename(file, new_file_name)
		#         crypted is True
		write_in_file("crypted") # non-empty string means True

		print("file encrypted successfully")

	else:
		print ("file is already crypted")

def decrypt_file(file):

	"""
		this function REMOVE EXTENSION to files then, they return to their ORIGINAL STATE

	"""

	# check if it's not already decrypted

	if encryption_extension in file:
		new_file_name = file.replace(encryption_extension, "")
		os.rename(file, new_file_name)
		#         crypted is False
		if os.path.exists(file_data):
			os.remove(file_data)

		print("file decrypted successfully")

	else:
		print("file is already de-crypted")
		
def list_files_and_paths (directory):


	""" 
		this function separates files from folders
	"""
	
	# get all files and folders from 'directory'
	if not os.path.exists(directory):
		print("check the given directory, be sure you changed the '\\' by '/' in encrypted_path"  )
		return
	

	list_all = os.listdir(directory)

	for vl in list_all:

		# get the obsolute path of a files/folders
		path_or_file = os.path.join(directory, vl)

		# then if it's a folder, add it in the paths list
		if os.path.isdir(path_or_file):
			list_paths.append(path_or_file)
		
		# ...  in the files list otherwise
		elif os.path.isfile(path_or_file) :
			list_files.append(path_or_file)


list_files_and_paths(encrypted_path)

# while a folder is not checked yet to get the files/folders inside, 
while len(list_paths) != 0:
	for path in list_paths:
		# ... check it
		list_files_and_paths(path)
		# ... and remove it to be sure that it's checked 
		list_paths.remove(path)

"""
				if we get out from while loop, then all folders in my 'encrypted_path' are checked and
		 			their files are all in the files list

"""

# So we can encrypt/decrypt all of them
if crypted is True:
	for files in list_files:
		decrypt_file(files)

else:
	for files in list_files:
		encrypt_file(files)
# make a sound to signal end of encryption
print(end)