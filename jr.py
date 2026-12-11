t=("apple","banana","cheese","dates")
for i in t:
    print(i)
print(t[0])
print(t[-1])
print(t[2])
search =input("enter element to search:")
if search in t:
    print(search,"present")
else:
    print(search,"not present")
print(t*2)
