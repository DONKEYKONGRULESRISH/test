names = {"Bob":100, "Timmy":94, "Sally":87, "Billy":88, "David":3}
average = 0
total = 0
for score in names.values():
    total = total+score
average = total/5
print(average)
top = max(names, key=names.get)
print(top)
low = min(names, key=names.get)
print(low)
choice = str(input("who's score do you want? "))
name = names.get(choice)
print(name)