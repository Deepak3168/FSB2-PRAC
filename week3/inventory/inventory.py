

def add_product(inventory_list,**kwargs):
    inventory_list.append(kwargs)
    return inventory_list


def view_products(inventory_list):
    for id,product  in enumerate(inventory_list):
        print(f"ID : {id+1}  Name :  {product["name"]} ,  Price : {product["price"]}  Quantity : {product["quantity"]} Category : {product["category"]}   ")


def update_product(inventory_list,index, **kwargs):
    for k,v in kwargs.items():
        if v is not None : 
            inventory_list[index-1][k] = v 
    

def delete_product(inventory_list,index):
    del inventory_list[index-1]


def add_stock(inventory_list,index, stock):
    inventory_list[index-1]['quantity'] += stock  


def remove_stock(inventory_list,index, stock):
    inventory_list[index-1]['quantity'] -= stock  

def inventory_summary(inventory_list):
    total_products = len(inventory_list)
    total_items = 0 
    total_inventory_value = 0 

    for product in inventory_list : 
        total_items += product['quantity']
        total_inventory_value += product['quantity'] * product ['price']


    return {
        "total_products":total_products,
        "total_items":total_items,
        "total_inventory_value":total_inventory_value
    }

