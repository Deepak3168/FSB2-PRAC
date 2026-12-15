from inventory import add_stock,add_product,remove_stock,update_product,delete_product,inventory_summary


def test_add_product():
    inventory_list = []
    add_product(inventory_list,name="Pen",price=5.0,quantity=10.0,category="Stationary")
    assert len(inventory_list) == 1 
    print(inventory_list)
    assert inventory_list == [{"name":"Pen","price":5.0,"quantity":10.0,"category":"Stationary"}]


