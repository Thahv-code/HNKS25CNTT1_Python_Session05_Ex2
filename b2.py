
branch_count = int(input( "Nhập sô lượng chi nhánh: "))
class_count = int(input( "Nhập sô lớp học của moi chi nhánh: "))



for branch in range(1, branch_count + 1):
    print(f"\nChi nhánh {branch}" )
    total_students = 0

    for classroom in range(1, class_count + 1):
        student_count = int( input(f"Nhập sô học viên lớp {classroom}: "))
        total_students += student_count

    print(f"Chi nhánh {branch}: {total_students} học viên")