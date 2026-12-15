import json 


def read_inventory():
    with open('inventory.json' , "r") as f  :
        inventory_list = json.load(f)
    return inventory_list 


def write_inventory(inventory_list):
    with open('inventory.json',"w") as  f : 
        json.dump(inventory_list,f)
        
