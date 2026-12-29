sample={"name":"zidane","age":27,"place":"paris"}
print(sample)
sample["pincode"]=78783
sample["phone number"]=773308502
print(sample)
del sample["place"]
print(sample)

#sample.items() means key+value
for i,j in sample.items():
    print(i,"=>",j)

#Q1
student={
    "name":"anu",
    "age":20,
    "course":"python"
    }
for i,j in student.items():
    print(i,j)

#Q2
flex={
    "arshad":65,
    "rithul":70,
    "sinan": 60
}
for i in flex:
    print(i)

#Q3
marks={
    "python":80,
    "java":75,
    "HTML":90
    } 
count=0
for k,b in marks.items():
        print(b)
        count=count+b
        print(count)

#Q4
numbers={
     "a":10,
     "b":15,
     "c":20,
     "d":7,
     "e":8
}
for i,j in numbers.items():
     if j%2==0:
          print(j)

#Q5
student2={
     "sinan":21,
     "rithul":15,
     "savad":16,
     "diljit":20,
     "rashad":22
}
odd=[]
even=[]
for i,j in student2.items():
     if j%2==0:
        even.append((i,j))
     else:
        odd.append((i,j))

print("even",even)
print("odd",odd)