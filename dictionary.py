# Collection of key value pairs
# myDict={
    # "Fast":"In a quick manner",
    # "Chandra":"A Coder",
    # "Marks": [1,2,3],
    # "anotherdict":{'Chandra':'Player'}
# }
# print(myDict["Fast"])
# print(myDict["Chandra"])
# print(myDict["Marks"])

# myDict['Marks']=[45,78]
# print(myDict["Marks"])
# print(myDict["anotherdict"]['Chandra'])
# myDict["anotherdict"]=["Sumit Chandra"]
# print(myDict["anotherdict"])
# print("*"*50)

# Dictionary Method same as upper dict:
myDict={
    "fast":"In a quick manner",
    "chandra":"A Coder",
    "marks": [1,2,3],
    "anotherdict":{'fast':'Player'},
    1: 2
}
print(list(myDict.keys()))
print(type(myDict.keys()))
print(myDict["marks"])

print(myDict.items())
print("*"*50)
print(myDict)
updateDict={               #update value in privious# Dict me items update key ye 3 hota hai.....
    "Divya":"Friend",
    "Sumit":"Chandra",
    "Kajal":"frnd",
    "chandra":"A dancer"
}
myDict.update(updateDict)
print(myDict)
print(myDict.get("chandra2")) #error se bachne ke liye get ka use krte hai.
