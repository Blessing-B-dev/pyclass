studentNames = []
maxentry = 5
currentEntry = 0
for n in range (maxentry):
    name = input ("Enter your Name: ")
    currentEntry +=1
    studentNames.append(name)
    print(f"available students: {", ".join(studentNames)}")
    print(f"entries: {currentEntry} out of {maxentry}, {maxentry-currentEntry} enteries left")
   
studentNames.sort()
print(f"rearranged student names: {studentNames}") 