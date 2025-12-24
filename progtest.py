#!/usr/bin/env python
# -*- coding: utf-8 -*-

import os
import time

file = 'bool.txt'

file_writer = open(file, 'w')
file_writer.close()
time.sleep(5)
os.remove(file)
print("file created and deleted successfully")
