from courses  import Category,Course
from users import Instructor,Student


def test_category():
    # 1st category
    programming_category= Category(name="Programming")

    assert programming_category.name  == "Programming"

    assert programming_category.print_category() == "Programming"

    #2nd Category 
    python_category = Category(name="Python",parent_category=programming_category)
    assert python_category.name == "Python"
    assert python_category.print_category() == "Programming > Python"


    #3rd category 
    fullstack_category = Category(name="Full Stack",parent_category=python_category)

    assert fullstack_category.name == "Full Stack"
    assert fullstack_category.print_category()== "Programming > Python > Full Stack"



def test_course():
    programming_category= Category(name="Programming")

    course =  Course("Python Programming",description="An Introductory Course to Python Programming Language" ,
                    category=programming_category)

    assert course.name == "Python Programming"
    assert course.course_id  ==  1

    ins1 = Instructor(name="Varsha",email="varsha@gmail.com",phone="9131043167",instructor_reg_no="21A35A0219")

    ins2 = Instructor(name="Stuthi",email="stuthi@gmail.com",phone="9131043168",instructor_reg_no="21A35A0216")

    stu1 = Student(name="Deepak",email="deepak@test.com",phone="7794554149",reg_no="21A35A0217")

    assert course.add_instructor(stu1) == False 
    assert course.add_instructor(ins1) == True

    course.add_instructor(ins2)
    assert len(course.instructors) == 2 
    assert course.remove_instructor(ins2) == True 
    assert len(course.instructors) == 1 

    computer_science_category= Category(name="Computer Science")

    assert course.update_category(computer_science_category) == True
    assert course.update_category(ins1) == False

 






    

    









