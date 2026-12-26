# OPERATORS :-
#       Word or symbol which perform operation on value or variable.


# TYPES :- 

# ARITHMETIC OPERATORS :-
#                 Used for mathematical operation.
# EXAMPLE :-
#       +,-,/,*,%,**

# Addition :-
x = 5
y = 4
print( x + y )
print("Sum =",x+y)

# Subtraction :-
num1 = 9
num2 = 5
num3 = 2
print(num1-num2-num3)
print("Subtraction =",num1-num3)

# Multiplication :-
a = 3
b = 5
print(a*b)
print("Multiplication =",a*b)

# Devision :-
x1 = 6
x2 = 3
print(x1/x2)
print("Dividion =",x1/x2)

# Modulus :-   (Remainder)
#      Denoted by %.
a1 = 17
a2 = 5
print("Modulus =",a1 % a2)

# Exponent :-    (Power)
#      Denoted by **.
b1 = 3
b2 = 3
print("Exponen = ",b1**b2)


# ASSIGNMENT OPERATORS :-
#                 Used to assigned value in a variable.
# EXAMPLE :-
#       =,+=,-=,*=,/=

X = 5           # value 5 assigned to X.
# X += 3        # X = X + 3 => X = 5 + 3 => X = 8
# X -= 2        # X = X - 2 => X = 5 - 2 => X = 3
# X *= 3        # X = X * 3 => X = 5 * 3 => X = 15
X /= 3          # X = X / 3 => X = 5 / 3 => X = 1.66 
print(X)     


# COMPARISON OPERATORS :-
#                  Used to compare two values.
#                  Give result True or False.
#EXAMPLE :-
#      ==,!=,>,<,>=,<=.
# == : Equal to
# != : Not Equal To
# >  : Greather than
# <  : Less than
# >= : Greather than or Equal to
# <= : Less than or Equal to

p1 = 7
p2 = 9
print(p1==p2)      # False
print(p1<p2)       # True
print(p1>p2)       # False
print(p1!=p2)      # True
print(p1>=p2)      # False
print(p1<=p2)      # True


# LOGICAL OPERATORS :-
#               Used to combine multiple condition.
#               Result give true or false.
# EXAMPLE :-
#      AND,OR,NOT.

# and : True if both condition true.  (5>3 and 4>1)   :    True
# or  : True if one condition is true. (5<3 or 4>1)   :    True
# not : Opposite of the condition.     not(5>3)       :    False

Y1 = 12
Y2 = 26
Y3 = 19
Y4 = 35
# And :-
print("And Result :", Y1 < Y2 and Y2 > Y3 )    # True
print("And Result :",Y1 > Y2 and Y3 < Y4)      # False
print("And Result :",Y1 > Y2 and Y3 > Y4)      # True
# Or :-
print("Or Result :", Y1 < Y2 or Y2 > Y3 )      # True
print("Or Result :", Y3 < Y2 or Y1 > Y2)       # True
print("Or Result :",Y1 > Y2 or Y3 > Y4)        # False
# Not :-
print("Not Result :",not(Y1>Y2))


# IDENTITY OPERATOR :-
#               Check two variables point to the same memory location.
# EXAMPLE :-
#      is,is not.

t = 45
y = 45
print(t is y)

c = 23
v = 34
print(c is v)