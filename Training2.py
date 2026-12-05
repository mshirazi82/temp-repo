class Person :
    def __init__(self,name,family): # مقادیر مشترک در هر کلاس
        self.name = name 
        self.family = family

    def __str__(self): # نمایش رشته ای شی
        return f"{self.name}\t{self.family}"
    
    def _toCapital(self): # تابع بزرگ کردن حرف اول نام و نام خانوادگی 
        list1 = list(self.name)
        list2 = list(self.family)
        if not 65<=ord(list1[0])<=91 :
            list1[0] = chr(ord(list1[0])-32)
        if not 65<=ord(list2[0])<=91 :
            list2[0] = chr(ord(list2[0])-32)
        self.name = ''.join(list1)
        self.family = ''.join(list2)
        print(self.name,end=" ")
        print(self.family)
#--------------------------------------------------
class Manager(Person): # کلاس مدیر
    _counter = 0 # متغیر کلاس
    def __init__(self, name, family,managerCode , salary):
        super().__init__(name, family) # فراخوانی سازنده کلاس پدر و همچنین مقدار دهی به فیلد های کلاس مدیر
        self.__managerCode= managerCode
        self.__salary = salary
        self.increaseCounter() # بعد ساخت هر نمونه شی از مدیر یک واحد افزایش می یابد

    def __str__(self):
        return super().__str__()

    def increaseCounter(self):
        self._counter+=1
        return self._counter
    
    def getSalary(self):
        return self.__salary
    
    def getManagerCode(self) : 
        return self.managerCode
#---------------------------------------------------
class Employee(Person):
    _counter = 0
    def __init__(self, name, family,employeeCode , grade):
        super().__init__(name, family)
        self.__employeeCode= employeeCode
        self.__grade = grade
        self.increaseCounter()

    def __str__(self):
        return super().__str__()

    def increaseCounter(self):
        self._counter+=1
        return self._counter
    
    def getSalary(self):
        return self.__employeeCode

    def getManagerCode(self) : 
        return self.__grade
#--------------------------------------------------
class Intern(Person):
    _counter = 0
    def __init__(self, name, family):
        super().__init__(name, family)
        self.__period = 12 # for every intern we set 12 months
        self.increaseCounter()

    def __str__(self):
        return super().__str__()

    def increaseCounter(self):
        self._counter+=1
        return self._counter
    
    def getPeriod(self):
        return self.__period
    
    def setPeriod(self,period):
        self.__period = period


manager = Manager("mahdi","shirazi",1,10000)
#--------------------------
intern = Intern("ali","shirazi")
#--------------------------
employee = Employee("reza","asadi",1,'A')
#--------------------------
objectList = [] # ایجاد لیست
objectList.append(manager) 
objectList.append(intern)
objectList.append(employee)

print(manager._counter)
print(employee._counter)
print(intern._counter)

for items in objectList :
    print(items)
print("--------Capital function result---------")
manager._toCapital() # نشان دادن بزرگ کردن حروف اول نام و نام خانوادگی