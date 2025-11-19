# START
# INIT user_num, computer_num, answer
# READ user_num
# SET computer_num = 10
# IF user_num == computer_num
# SET answer = True
# ELSE
# 	SET answer = False
# PRINT answer
# END

computer_num, answer = None
user_num = input("What is your number?")
computer_num = 10
if user_num == computer_num:
    answer = True
else:
    answer = False
print(answer)

print("1")
    