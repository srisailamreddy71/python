#TYPE CONVERSION
print("type conversion")
print("1.Implicity type conversion")
n1=10
n2=5.25
n3=n1+n2
print(n3)
print(type(n1),type(n2),type(n3))

print("*******************************")
print("2.EXPLICITY TYPE CONVERSION")
a,b=10,4
c=a/b
print(c)
print(int(c))#CONVERTING INTO INTEGER
#after decimal if more than 16 9's it will round
print(int(2.9999999999999))
print("Integer to another data type")
num=10
print(type(num),num)
float_val=float(num)
str_val=str(num)
bool_val=bool(num)
print(float_val,type(float_val))
print(str_val,type(str_val))
print(bool_val,type(bool_val))
#print(list(num))-type error
print("float to int,str,boolean type conversions")
val=4.56
print(val,type(val))
int_val=int(val)
print(int_val,type(int_val))
str_val=str(val)
print(str_val,type(str_val))
bool_val=bool(val)
print(bool_val,type(bool_val))
print("--------------------------------------------")
print("string type integer value to int,float,bool,list,tuple and set type")
s="45633"
print(s,type(s))
print(int(s))
print(float(s))
print(bool(s))
print(list(s))
print(tuple(s))
print(set(s))

print("--------------------------------------------")
print("string type str value to list,tuple and set type conversion")
s="codegnan"
print(s,type(s))

print(bool(s))
print(list(s))
print(tuple(s))
print(set(s))

print("list type value to str,tuple and set type conversion")
list=[10,20,20,30,]
print(list,type(list))
print(tuple(list))
print(set(list))








