class XYZ :
    def __init__(self,name,managerName,address,employeeCount,revenue): # تابع سازنده و دریافت مقادیر
        self.name = name
        self.managerName = managerName
        self.address = address
        self.employeeCount = employeeCount
        self.revenue = revenue
    
    def productivity(self): # تابع بهره وری
        productivityPerEmployee = self.revenue/self.employeeCount
        return productivityPerEmployee
    
    def __str__(self): # تابع str
        return f"{self.name}\t{self.managerName}\t{self.address}\t{self.employeeCount}\t{self.revenue}"
    


xyz = XYZ("test_name","mr.Ahmadi","shohada squere",100,25000000) # ساخت نمونه از کلاس
print("-------------")
print(xyz.productivity()) # چاپ مقدار بازگشتی از تابع بهره وری
print(xyz) #  نمایش رشته ای شی ساخته شده از کلاس 
