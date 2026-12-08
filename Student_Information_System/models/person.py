class Person:
    def __init__(self, person_id, name, gender, date_of_birth, email, phone, address):
        self.__person_id = person_id
        self.__name = name 
        self.__gender = gender 
        self.__date_of_birth = date_of_birth
        self.__email = email
        self.__phone = phone
        self.__address = address

    # Create getter
    def get_person_id(self):
        return self.__person_id
    def get_name(self):
        return self.__name
    def get_gender(self):
        return self.__gender
    def get_date_of_birth(self):
        return self.__date_of_birth
    def get_email(self):
        return self.__email
    def get_phone(self):
        return self.__phone
    def get_address(self):
        return self.__address

    #Create setter the attribute that can be updated
    def set_name(self, new_name):
        self.__name = new_name
    def set_gender(self, new_gender):
        self.__gender = new_gender
    def set_date_of_birth(self, new_date_of_birth):
        self.__date_of_birth = new_date_of_birth