

class Category:
    def __init__(self,name,parent_category=None):
        self.name=name 
        self.parent_category  =  parent_category 

    def print_category(self):
        category = self.name
        if self.parent_category is None:
            return category
        else:
            category = self.parent_category.print_category() + " > " + category
            return category


# programming_category= Category(name="Programming")
# #2nd Category 
# python_category = Category(name="Python",parent_category=programming_category)

# #3rd category 
# fullstack_cateogy = Category(name="Full Stack",parent_category=python_category)


# print(programming_category.print_category())
# print(python_category.print_category())
# print(fullstack_cateogy.print_category())

