import input_module as im
import logic_module as lm
import output_module as om
data=im.get_student_data()
finGrade=lm.calculate_grade(data[1])
print()
om.display_result(data[0], data[1], finGrade)

