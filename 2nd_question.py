student_marks= [78,35,92,40,61]
Marks_tuple= tuple(student_marks)
print("student_marks:",type(student_marks))
print("Marks_tuple:",type(Marks_tuple))

#highest and lowest marks 
print("Highest marks:",max(Marks_tuple))
print("Lowest marks:",min(Marks_tuple))

count = student_marks.count(40)+ student_marks.count(61)+ student_marks.count(78)+ student_marks.count(92)
print("Total number of students scoring above 40:",count)

student_marks[0]=80
Marks_tuple=(90,35,92,40,61)
#Marks_tuple[0]=27
print("new list:",student_marks)
print("new tuple:",Marks_tuple)
#list is mutable but tuple is immutable
