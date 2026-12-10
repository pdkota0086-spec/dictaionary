my_dictonairy={"name":"mehul","class":"7th"}
print(my_dictonairy["name"])
print(my_dictonairy["class"])

my_dictonairy["class"]=8
my_dictonairy["gender"]="male"
my_dictonairy["age"]=12
print(my_dictonairy)

print(my_dictonairy.pop("age"))
print(my_dictonairy)

print(len(my_dictonairy))
print(my_dictonairy)

for i in my_dictonairy:
    print(my_dictonairy[i])