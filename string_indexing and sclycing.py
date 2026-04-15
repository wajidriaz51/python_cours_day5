# # # #moduals
# # # #their are three famous moduals in python
# # # #1. math    
# # # #2. random
# # # #3. os
# # # # import math
# # # import math
# # # print(math.pi)
# # # print(math.sqrt(16))
# # # print(math.factorial(5))
# # # import random
# # # import random   
# # # print(random.randint(1, 10))
# # # print(random.choice(['apple', 'banana', 'cherry']))
# # # a = [1, 2, 3, 4, 5]
# # # random.shuffle(a)
# # # print(list(a))
# # # import os
# # import os
# # print(os.getcwd())
# # os.O_BINARY

# # # #String indexing and slicing
# # # string is a seqence of characters and it is immutable.
# # c = "Hello, World!"
# # print(c)  
# # a = 'Python is a great programming language.'
# # print(a)
# # wajid = '''This is a multi-line string.
# # It can span multiple lines.'''
# # print(wajid)
# #String indexing and slicing
# #indexing is used to access individual characters in a string, 
# # while slicing is used to access a range of characters in a string.
# c = "Hello, World!"
# print(c[2:5])
# print(c[0])  # H        
# print(c[-1]) # !
# print(c[7:]) # World!
# #slicing with step
# print(c[0:12:2]) # Hlo ol   
# print(c[::3]) # Hl r!
# print(c[::-1]) # !dlroW ,olleH