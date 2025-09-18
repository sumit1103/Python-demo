# fruits=['Banana','Manogo']
# for i in fruits:
    # print(i)
# print("*"*50)
# for i in range(8):
    # print(i)
# print("*"*50)
# for i in range(10):
    # print(i)
# else:
    # print("this is inside else of for")
# print("*"*50)
# Break statement
# for i in range(1,10):
    # print(i)
    # if i==6:
        # break
# print("*"*50)
# for i in range(10):
    # if i==6:
        # continue
    # print(i)
# print("*"*50)
# i=4
# if i>0:
    # pass
# print("Sumit is good coder")    
# print("*"*50)

# Practice__problem
# num=int(input("Enter the number:"))
# for i in range(1,11):
    # print(str(num)+"X"+str(i)+"="+str(i*num))
                    # or
    # print(f"{num}x{i}={num*i}")
# print("*"*50)
# l1=["Sumit", "Harry", "Raju", "Sachin", "Sarvesh"]
# for name in l1:
    # if name.lower().startswith("s"):
        # print(" Hello " + name)
        # print("Hello " + name)
# l1 = ["Sumit", "Harry", "Raju", "Sachin", "Sarvesh"]
# for name in l1:
#     if name.lower().startswith("s"):
#         print("Hello " + name)
# print("*"*50)
# num = int(input("Enter the number:"))
# for i in range(2,num):
    # if num%i==0:
        # prime=False
        # break
# if prime:
    # print("This number is prime")
# else:
    # print("This is not prime number")
# print("*"*50)
# num=int(input("Enter the number:"))
# factorial =1
# for i in range(1,num+1):
    # factorial= factorial*i
# # print(f"The factorial number of {num} is {factorial}")
# print("*"*50)

# print star 
# n=4
# for i in range(4):
    # print("*" * (i+1))
# print("*"*50)
n=3
for i in range(3):
    print(" "* (n-i-1), end="")
    print("*"* (2*i+1), end="")
    print(" "* (n-i-1))
print("_"*50)
n = 3
gap = 5 
for i in range(n):
    for j in range(n):
        if i == 0 or i == n - 1 or j == 0 or j == n - 1:
            print("*", end=" " * gap)
        else:
            print(" ", end=" " * gap)
    print()
print("!"*40)
print("*     *     *")
print("*           *")
print("*     *     *")
