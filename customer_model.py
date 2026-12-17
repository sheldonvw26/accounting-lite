class Customer:
    def __init__(self, id=None, name="", vat_number="", email="", phone=""):          #det id to none for defualt
        self.id = id
        self.name = name
        self.vat_number = vat_number
        self.email = email
        self.phone = phone

    def customer_details(self):                                                                #returns the details of the customers as a string
        return (
            f"{self.id},"
            f"{self.name},"                                                                    #notice no spaces for better sorting later
            f"{self.vat_number},"
            f"{self.email},"
            f"{self.phone}"
        )

    def display_name(self):
        print(self.name)

    def update_email(self,new_email):
        self.email = new_email

    def update_name(self, new_name):
        self.name = new_name

    def update_vat_number(self, new_vat_number):
        self.vat_number = new_vat_number

    def update_phone(self,new_phone):
        self.phone = new_phone

    def to_dict(self):                                                                            #customer.to_dict() converts customers objects to dict format
        return{     
            "id": self.id,                                                                              #{} creates a dictionary
            "name": self.name,
            "vat_number": self.vat_number,
            "email": self.email,
            "phone": self.phone   
        } 
    
    @classmethod
    def from_dict(cls, data):                                                    #oppostite of to_dict()
                                                                                 #converts dict to customers objects
        return cls(
            data["id"],
            data["name"],
            data["vat_number"],
            data["email"],
            data["phone"]
        )

        

