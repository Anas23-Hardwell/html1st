
#q1
student=["jabir","savad","rithul","abu","aydhin"]
student1=(50,60,45,70,30)

print(student[0])
print(student[-1])

highest=[]
lowest=[]

for s in student1:
    if s>=70:
       highest.append(s)
    elif s<=30:
       lowest.append(s)


print("highest mark is",highest)
print("lowest mark is",lowest)

#Q2
numbers=[10,20,30,40,50]
values=(10,20,30,40,50)

numbers[1]=100
print(numbers)
change=list(values)
change[1]=100
values=tuple(change)
print(values)
numbers.append(60)
print(numbers)
#answer= tuple is a immutable

#Q3
sib=[1,2,3,4,5,6,7,8,9,10]
sub=(1,2,3,4,5,6,7,8,9,10)
sum=0
count=0
for i in range(len(sib)):
   if sib[i]%2==0:
      print(sib[i])

for n in sub:
    if n%2 == 0:
        print(n)


for i in sib:
     sum=sum+i
     print(sum)
for i in sib:
     if i>5:
       count=count+1
       print("count:",count)    

#Q4
fruits=["apple","banana","orange","mango"]
colors=("red","green","blue","yellow")

fruits1=tuple(fruits)
fruits2=list(fruits1)
print(fruits1)
colors1=list(colors)
print(colors1)
fruits2.append("grapes")
print(fruits2)

#Q5
list1 = [10,20,30,40,50]
tuple1 = (30,40,50,60,70)

common = []
onlyinlist = []
onlyintuple = []

for x in list1:
    if x in tuple1:
        common.append(x)
    else:
        onlyinlist.append(x)

for y in tuple1:
    if y not in list1:
        onlyintuple.append(y)

print("Common elements:", common)
print("Only in list1:", onlyinlist)
print("Only in tuple1:", onlyintuple)
print("Total common elements:", len(common))

