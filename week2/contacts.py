contacts = []

def delete_contact(id):
    del contacts[id]

def add_contact(**kwargs):
    contacts.append(kwargs)

def list_contacts():
    print(contacts)
    for id,value in enumerate(contacts):
        print(id,value['name'])



# print(list_contacts())

# delete_contact(3)


print(list_contacts())

# contacts[1]["name"] = "Naga sri Varsha"

print(list_contacts())
id = -1
loop = True
while loop : 
    print("""
            1. Add Contact
            2.  Delete Contact
            3. Search Contact
            4.  Update Contact
            5.  List Contacts
    """)
    n = int(input("Enter an operation"))
    if n  == 1 : 
        name = input("enter your name")
        email = input("enter your email")
        phone = input("enter your phone")
        id+=1
        add_contact(id=id,name=name,email=email,phone=phone)
    elif n == 2 :
        list_contacts()
        n = int(input("enter the number of contact you want delete "))
        delete_contact(n)
    elif n == 5: 
        list_contacts()
    else:
        loop = False 
        

