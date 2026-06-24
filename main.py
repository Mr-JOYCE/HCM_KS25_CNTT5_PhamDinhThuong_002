class Student:
    def __init__(self, id, name, theory_score, practice_score, assignment_score, average_score, academic_type):
        self.id = id
        self.name = name
        self.theory_score = float(theory_score)
        self.practice_score = float(practice_score)
        self.assignment_score = float(assignment_score)
        self._average_score = float(average_score)
        self._academic_type = academic_type

    def calculate_average(self):
        self._average_score = (self.theory_score * 0.4) + (self.practice_score * 0.4) + (self.assignment_score * 0.2)
        return self._average_score
    
    def classify_academic(self):
        if self._average_score > 8.0:
            self._academic_type = "Giỏi"

        elif self._average_score > 6.5:
            self._academic_type = "Khá"

        elif self._average_score > 5.0:
            self._academic_type = "Trung bình"
        
        else:
            self._academic_type = "Yếu"

class StudentManager:
    def __init__(self):
        self.students = []

    def add_student(self):
        id = input('Nhập mã sinh viên: ')
        name = input('Nhập tên sinh viên: ')
        theory_score = input('Điểm lí thuyết: ')
        practice_score = input('Điểm thực hành: ')
        assignment_score = input('Điểm Bài tập: ')

        self.students.append({
            "id" : id,
            "name" : name,
            "theory_score" : theory_score,
            "practice_score" : practice_score,
            "assignment_score" : assignment_score
        })
    
    def show_all(self):
        print(f"{'Mã sinh viên':>20} | {'Họ và tên sinh viên':>30} | {'Điểm lý thuyết':>20} | {'Điểm thực hành':>20} | {'Điểm Bài tập':>20}")

        for i in range(len(self.students)):
            print(f"{self.students[i]['id']:>20} | {self.students[i]['name']:>30} | {self.students[i]['practice_score']:>20} | {self.students[i]['practice_score']:>20} | {self.students[i]['assignment_score']:>20}")

    def find_student_id(self, id):
        for i, item in enumerate(self.students, start= 0 ):
            if item['id'] == id:
                return i
        return

    def update_student(self):
        id = input('Nhập mã sinh viên cần cập nhật: ')
        index = self.find_student_id(id)
        if index is None:
            raise ValueError('Không tìm thấy mã sinh viên:')

        else:
            theory_score = input('Điểm lí thuyết mới: ')
            practice_score = input('Điểm thực hành mới: ')
            assignment_score = input('Điểm Bài tập mới: ')

            self.students[index]['theory_score'] = theory_score
            self.students[index]['practice_score'] = practice_score
            self.students[index]['assignment_score'] = assignment_score

    def delete_student(self):
        id = input('Nhập mã sinh viên cần xóa: ')
        index = self.find_student_id(id)
        if index is None:
            raise ValueError('Không tìm thấy mã sinh viên:')

        else:
            self.students.pop(index)
            print(f'Đã xóa sinh viên với ID: {id}')


def main():
    stu = StudentManager()
    while True:
        print(' MENU '.center(50, "="))
        print('1. Hiện thị danh sách sinh viên')
        print('2. Thêm sinh viên mới')
        print('3. Cập nhật điểm sinh viên')
        print('4. Xóa sinh viên')
        print('5. Tìm kiếm sinh viên')
        print('6. Thoát')
        print('=' * 50)

        try:
            choice = int(input("Nhập lựa chọn của bạn: "))

        except ValueError:
            print('Bạn nhập không đúng yêu cầu. Vui lòng nhập lại')
            continue

        match choice:
            case 1:
                stu.show_all()
            
            case 2:
                stu.add_student()

            case 3:
                stu.update_student()

            case 4:
                stu.delete_student()

            case 6:
                print('Bạn đã thoát chương trình. Hẹn gặp lại!')
                break
    
if __name__ == "__main__":
    main()

        