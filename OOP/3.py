class Phone:
    def __init__(self, name, model,year ):
        self.name =name
        self.model = model
        self.year=year
class Information:
    def __init__(self,name_phone, name_model, year_phone, phone):
        self.name_phone =name_phone
        self.name_model=name_model
        self.year_phone=year_phone
        self.phone=phone
    def info(self):
        print("name:",self.name_phone)
        print("model:",self.name_model)
        print("year:",self.year_phone)
p1=Phone("iphone",12,2018)
s2=Information("infinix","n11",2019,p1)
s2.info()

