from file import read_inventory,write_inventory
from exceptions import InvalidOperation,ProductNotFound
from inventory import add_product,view_products,update_product,delete_product,add_stock,remove_stock,inventory_summary


inventory_list = read_inventory()
run = True 



def set_operation(n):
    if n<1 :
        raise InvalidOperation("Enter an operation greater than 1")
    elif n>9 :
        raise   InvalidOperation("Enter an Operator Lessthan 8 ")
    else:
        return n 

def set_index(i):
    if i>len(inventory_list):
        raise ProductNotFound("Invalid Index Product not exist with that index")
    elif i<=0 :
        raise ProductNotFound("Invalid Index Enter value more than 0")
    else:
        return i 

    
def exit():
    global run 
    write_inventory(inventory_list)
    run = False 


while run : 

    print(""" 
        1. Add Product
        2. View Products
        3. Update Product
        4. Delete Product
        5. Add Stock
        6. Remove Stock
        7. Inventory Summary
        8. Exit
            """)

    op = int(input("Enter your Operation"))
    try:
        op = set_operation(op)
    except InvalidOperation as e  : 
        print(e)
    else:
        if op == 1 :
            #Add product 
            name = input("Enter the product Name")
            category = input("Enter your category")
            price = float(input("Enter price "))
            quantity = float(input("Enter quantity"))

            add_product(inventory_list,name=name,category=category,price=price,quantity=quantity)


        elif op == 2 : 
            # view Products 

            view_products(inventory_list)
        elif op == 3 : 
            view_products(inventory_list)
            update_index = int(input("Enter the ID of the product you want to update "))
            try: 
                update_index = set_index(update_index)
            except ProductNotFound as e :
                print(e)
            else:
                name = None 
                price = None
                quantity = None
                category = None 
                update_name = input("Enter Y to update Name")
                if update_name == "Y":
                    name=input("Enter the name")
                update_category = input("Enter Y to update Category")
                if update_category == "Y":
                    category=input("Enter the Category")
                update_price = input("Enter Y to update Price")
                if update_price == "Y":
                    price =float(input("Enter the Price"))
                update_quantity = input("Enter Y to update quantity")
                if update_quantity == "Y":
                    quantity=float(input("Enter the name"))
                update_product(inventory_list,update_index,name=name,category=category,price=price,quantity=quantity)
        elif op == 4 : 
            #DELETE PRODUCT
            view_products(inventory_list)
            delete_index = int(input("Enter the ID of the product you want to delete "))
            try: 
                delete_index = set_index(delete_index)
            except ProductNotFound as e :
                print(e)
            else:
                delete_product(inventory_list,delete_index)

        elif op == 5 :
            #ADD STOCK
            view_products(inventory_list)
            stock_index = int(input("Enter the ID of the product you want to increment stock "))
            try: 
                stock_index = set_index(stock_index)
            except ProductNotFound as e :
                print(e)
            else:
                stock = float(input("Enter the stock you want to increase or add"))

                add_stock(inventory_list,stock_index,stock)

        elif op == 6  : 
            view_products(inventory_list)
            stock_index = int(input("Enter the ID of the product you want to decrement stock "))
            try: 
                stock_index = set_index(stock_index)
            except ProductNotFound as e :
                print(e)
            else:
                stock = float(input("Enter the stock you want to increase or add"))
                remove_stock(inventory_list,stock_index,stock)
        elif op == 7 :
            summary = inventory_summary(inventory_list)
            for k,v in summary.items():
                print(k,v)
        elif  op == 8 : 
            exit()
            





            







            






            


            





    
