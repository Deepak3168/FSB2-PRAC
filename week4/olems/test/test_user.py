from users import User,Student,Instructor


def test_register_student():
    name  = "Varsha"
    email = "varsha@test.com"
    phone = "9909909977"
    reg_no = "23A31A04E4"

    student_varsha = Student(name,email,phone,reg_no)
    assert student_varsha.reg_no == "23A31A04E4"
    assert student_varsha.phone == "9909909977" 
    assert student_varsha.email ==  "varsha@test.com"
    assert student_varsha.name == "Varsha"
    assert student_varsha.user_id == 1 


def test_register_instructor():
    name  = "Stuthi"
    email = "stuthi@test.com"
    phone = "9909909988"
    reg_no = "23A31A04E5"

    instructor_stuthi = Instructor(name,email,phone,instructor_reg_no=reg_no)
    assert instructor_stuthi.instructor_reg_no == "23A31A04E5"
    assert instructor_stuthi.phone == "9909909988" 
    assert instructor_stuthi.email ==  "stuthi@test.com"
    assert instructor_stuthi.name == "Stuthi"
    assert instructor_stuthi.user_id == 1


def test_update_student():
    name  = "Varsha"
    email = "varsha@test.com"
    phone = "9909909977"
    reg_no = "23A31A04E4"

    student_varsha = Student(name,email,phone,reg_no)

    student_varsha.update(name="Naga Sri Varsha")
    
    #updating name
    student_varsha.name == "Naga Sri Varsha"










