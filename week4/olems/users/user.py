


class User:
    CURRENT_USER_ID =  0 

    def __init__(self,name,email,phone):
        self.name = name 
        self.email = email 
        self.phone = phone 
        self.__user_id = User.CURRENT_USER_ID+1


    def update(self,name=None,email=None,phone=None):
        if name is not None :
            self.name = name 
        if email is not None :
            self.email = email
        if phone is not None : 
            self.phone= phone 
        return "Update Successfull"


    @property
    def user_id (self):
        return self.__user_id


    def get(self):
        return f"{self.__user_id} - {self.name}  - {self.email} - {self.phone}"




