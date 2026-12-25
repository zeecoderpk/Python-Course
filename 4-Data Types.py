# DATA TYPES :-
#       > Data types tells python what types of information that you are storing.
#       > Types of value which hold by variable and determine how python will
#         process on value. 


# 1) STRING DATA TYPES :-     (also called text data types)
#               Which Store value in form of text.
# EXAMPLE :-
customername = "Khalil"
print("Customername is :",customername)
print("Data Types of customername is :",type(customername))


# 2) INT DATA TYPES :-      
#             Which Store value in form of nomber.
# EXAMPLE :-
marks = 566
position = 2
print("Data Types of marks is ", type(marks))
print("Data Types of position is ", type(position))


# 3) FLOAT DATA TYPES :- 
#               Which store value in form of decimal.
# EXAMPLE :-
Gravity = 9.8
Percentage = 89.45
print("Data Types of Gravity is ", type(Gravity))
print("Data Types of Percentage is ", type(Percentage))


# 3) COMPLEX DATA TYPES :- 
#               Which store value in form of complex.
# EXAMPLE :-
a = 4+7j
print("Data Types of a is ", type(a))


# 3) BOOLIAN DATA TYPES :- 
#               Which store value in form of True or False.
# EXAMPLE :-
is_pass = True
is_fail = False
print("Data Types of is-pass is :", type(is_pass))
print("Data Types of is-fail is :", type(is_fail))


# 3) LIST DATA TYPES :- 
#               Which store value in form of List.
#               List data types is changeable.
#               it write in Square bracket [].
# EXAMPLE :-
Colleges = ["Readers","Quaid-e-Azem","Glorios","Peak","Hadaf"]
print(Colleges)
print(type(Colleges))


# 3) TUPLE DATA TYPES :- 
#               Which store value in form of tule.
#               Tuple data types is not changeable.
#               it write in round bracket ().
# EXAMPLE :-
Marks = (543,590,420,540,350)
print(Marks)
print(type(Marks))


# 3) RANGE DATA TYPES :- 
#               Which store value in form of range.
# EX                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     AMPLE :-
num = range(6)
Student_rollno =range(5,25)
print(list(num))
print(list(Student_rollno))
print(type(num))
print(type(Student_rollno))


# 3) DICTONARY DATA TYPES :- 
#               Which store value in form of key pair.
# EXAMPLE :-
Employ = {
    "name": "Latif",
    "Age" : 17,
    "Sallary" : 55000,
    "Rank" : "Employ",
}
print(Employ)
print(type(Employ ))



# 3) SET DATA TYPES :- 
#               Which store value in form of Set.
#               It skip repeated nomber.
# EXAMPLE :-
Num = {1,2,3,3,4,5,6,6}
print(Num)
print(type(Num))