# n = 10 

# def change_value(i):
#     global n
#     n  = i  
#     return n 

# print(n)
# print(change_value(5))
# print(n)

l = [1,2,3,4]

print(l)

def add_item(i):
    l.append(i)
    return l


print(add_item(5))

print(l)


# *args 


# def total(*args):
#     print(args)
#     return sum(list(args))


# print(total(1,2,3,4,5,6,7))/


# name = "Swathi"
# city = "Korukonda"

# def self_intro(name,city , **kwargs):
#     # print(kwargs)
#     print(f"Hello im {name} im from {city}")
#     for i in kwargs : 
#         print(i,kwargs[i])
#     return "Thankyou"


# print(self_intro(city=city,name=name,school="ZPPHS",college="Nuzuveedu Polytechnic"))









