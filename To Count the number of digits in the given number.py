To Count the number of digits in the given number
n=input()
count=0
for i in n:
    if i.isdigit():
        count+=1
print(count)
