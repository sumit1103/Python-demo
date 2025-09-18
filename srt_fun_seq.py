# story = "Sumit is good boy. \nit score\ go\od CGPA"
# print(story)
# Practice set problem
# 1.print good afternoon using input
# name=input("Enter your name:\n ")
# print("Good afternoon " +name)
# 2.repalce
letter='''Dear <|Name|>,
You are Selected!

Date :<|Date|>
'''
name= input("Enter your name:\n")
date= input("Enter Date:\n")
letter=letter.replace("<|Name|>", name)
letter=letter.replace("<|Date|>", date)
print(letter)
# letter in profeesional  way
letter= "Dear Sumit, This python course is nice! Thanks!"
print(letter)
formatted_letter = "Dear Sumit,\n\t This python course is nice!\n Thanks!"
print(formatted_letter)
# chapter end 2:35:10