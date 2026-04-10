class User:
    def __init__(self,name,possword,role_user):
        self.name = name
        self.__possword = possword
        self.__role_user = role_user

    def




class Admin(User):
    def __init__(self,name,possword,role_user):
        super.__init__(name,possword,role_user)