# STRING :-
#     It mean Text
#     Str write into double quotes.
#     Str is sequences of character which is write in single,double or tripple quotes.
# EXAMPLE :-
# name = "Zeeshan"
# marks = "2387"  : Whole nomber write in double quotes called string.

# STRING INDEXING :-
#     It is a method which access single character of string by using position nomber.
#     From left to right : 0,1,2,3,4
#     From right to left : -4,-3,-2,-1
# SYNTAX :-
#   Str[]

name = "Zeeshan Khan"
print(name)
print(name[4])
print(name[9])
print(name[-5])
print(name[-6])

# STRING SLICING :-
#          Cutting out the part of string.
# SYNTAX :-
#    Str[start:End]

product = "Iphone 13 Promax"
print(product[3:7])
print(product[9:12]) 
print(product[-7:-2])