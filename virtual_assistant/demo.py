x = 1
if x > 0:
    print(bool(x))
else:
    print(bool(x))

x = "Thinh" 
print(x.upper()) # in hoa

x = "Thinh" 
print(x.replace("T","H")) # thay

x = "Thinh, Ngu" 
print(x.split(","))  #ddong goi



txt = "Thinh Ngu {}"
age = 33 
print(txt.format(age)) 

m = "Anh "
n = "Có "
y = "Yêu"
Totinh = "Thế {0}{1}{2} em không ?" # chen nhieu
print(Totinh.format(m,n,y))

x = 1
if x > 0:
    print(bool(x)) # kiem tra
    

x = ["banana","Nun","Min"] # thay the
x[0:2] = ["Ca","Mi"]
print(x)

x = ["banana","Nun","Min"] # lay
print(x[0:2])

x = ["banana","Nun","Min"] # chen
x.insert(0, "min")
print(x)

x = ["banana","Nun","Min"]
y = ["banana","Nun","Min"]  # noi
x.extend(y)
print(x)


thislist = ["apple", "banana", "cherry"] # lap while
i = 0
while i < len(thislist):
 print(thislist[i])
 i = i + 1
 
thislist = ["apple", "banana", "cherry"] # lap dung for
for x in thislist:
 print(x)

fruits = ["apple", "banana", "cherry", "kiwi", "mango"]
newlist = []
for x in fruits:
 if "a" in x:
    newlist.append(x)  # liet ke
print(newlist)

thislist = ["orange", "mango", "kiwi", "pineapple",
"banana"]
 #thislist = [10,20,28,29]
thislist.sort(reverse = True)    # DAO abc, dao nguoc
print(thislist)


thislist = ["apple", "banana", "cherry"]
mylist = list(thislist)
print(mylist)

thislist = ["apple", "banana", "cherry"]
mylist = thislist.copy()
print(mylist)

list1 = ["a", "b" , "c"]
list2 = [1, 2, 3]
for x in list2:
 list1.append(x)
print(list1)

#Trên là tất cả function

#Hàm 
def my_man():
     print("Hay qua") # in ra
my_man()

def my_function(fname):
 print(fname + " Refsnes") # gan voi tham so fname
my_function("Emil")
my_function("Tobias")
my_function("Linus")

class MyClass:
 x = 5
p1 = MyClass()
print(p1.x)

class Person:
 def __init__(mysillyobject, name, age):
    mysillyobject.name = name
    mysillyobject.age = age
 def myfunc(abc):
    print("Hello my name is " + abc.name)
 def myfunx(abb):
     print("Hello my name is " , abb.age)
p1 = Person("John", 36)
p1.myfunc()
p1.myfunx()


class Person:
 def __init__(self, fname, lname):
    self.firstname = fname
    self.lastname = lname
 def printname(self):
    print(self.firstname, self.lastname)
class Student(Person):
 def __init__(self, fname, lname, year):
    super().__init__(fname, lname)
    self.graduationyear = year
 def welcome(self):
    print("Welcome", self.firstname, self.lastname,
"to the class of", self.graduationyear)
x = Student("Mike", "Olsen", 2019)
x.welcome()

x = ("apple", "banana", "cherry")
y = list(x)
y[1] = "kiwi"
x = tuple(y)
print(x)