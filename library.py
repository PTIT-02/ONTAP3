from book import Book
from student import Student

class Library:
    def __init__(self):
        self.books = []
        self.students = []

    # --- QUẢN LÝ SÁCH ---
    def add_book(self, book):
        # Kiểm tra trùng ID
        if any(b.id == book.id for b in self.books):
            print("❌ Lỗi: Mã sách đã tồn tại!")
            return
        self.books.append(book)
        print("✅ Thêm sách thành công!")

    def view_books(self):
        if not self.books:
            print("📭 Thư viện hiện không có sách!")
            return
        print("\n--- DANH SÁCH SÁCH ---")
        for book in self.books:
            book.show_info() # Polymorphism: Gọi hàm show_info của Book

    def search_book(self, book_id, show_msg=True):
        for book in self.books:
            if book.id == book_id:
                if show_msg:
                    print("✅ Đã tìm thấy sách:")
                    book.show_info()
                return book
        if show_msg:
            print("❌ Không tìm thấy thông báo (Book not found)!")
        return None

    def delete_book(self, book_id):
        book = self.search_book(book_id, show_msg=False)
        if book:
            self.books.remove(book)
            print("✅ Xóa sách thành công!")
        else:
            print("❌ Không tìm thấy thông báo (Book not found)!")

    # --- QUẢN LÝ SINH VIÊN ---
    def add_student(self, student):
        if any(s.id == student.id for s in self.students):
            print("❌ Lỗi: Mã sinh viên đã tồn tại!")
            return
        self.students.append(student)
        print("✅ Thêm sinh viên thành công!")

    def view_students(self):
        if not self.students:
            print("📭 Thư viện chưa có dữ liệu sinh viên!")
            return
        print("\n--- DANH SÁCH SINH VIÊN ---")
        for student in self.students:
            student.show_info() # Polymorphism: Gọi hàm show_info của Student

    def search_student(self, student_id, show_msg=True):
        for student in self.students:
            if student.id == student_id:
                if show_msg:
                    print("✅ Đã tìm thấy sinh viên:")
                    student.show_info()
                return student
        if show_msg:
            print("❌ Không tìm thấy sinh viên!")
        return None

    def delete_student(self, student_id):
        student = self.search_student(student_id, show_msg=False)
        if student:
            self.students.remove(student)
            print("✅ Xóa sinh viên thành công!")
        else:
            print("❌ Không tìm thấy sinh viên!")

    # --- MƯỢN / TRẢ SÁCH ---
    def borrow_book(self, student_id, book_id):
        student = self.search_student(student_id, show_msg=False)
        if not student:
            print("❌ Không tìm thấy sinh viên!")
            return

        book = self.search_book(book_id, show_msg=False)
        if not book:
            print("❌ Mã sách không tồn tại (Book not found)!")
            return

        if book.quantity > 0:
            book.quantity -= 1
            print(f"✅ Sinh viên {student.name} mượn sách '{book.title}' thành công!")
        else:
            print("❌ Số lượng sách này đã hết!")

    def return_book(self, student_id, book_id):
        student = self.search_student(student_id, show_msg=False)
        book = self.search_book(book_id, show_msg=False)

        if not student or not book:
            print("❌ Thông tin sinh viên hoặc sách không hợp lệ!")
            return

        book.quantity += 1
        print(f"✅ Sinh viên {student.name} trả sách '{book.title}' thành công!")