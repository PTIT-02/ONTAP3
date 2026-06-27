from library import Library
from book import Book
from student import Student

def get_valid_integer(prompt):
    """Hàm hỗ trợ bẫy lỗi khi người dùng nhập chuỗi thay vì số nguyên"""
    while True:
        try:
            value = int(input(prompt))
            return value
        except ValueError:
            print("❌ Lỗi: Vui lòng nhập số nguyên hợp lệ (VD: 10, không nhập chữ)!")

def main():
    lib = Library()

    while True:
        print("\n========== LIBRARY MANAGEMENT ==========")
        print("1. Add Book")
        print("2. View Books")
        print("3. Search Book")
        print("4. Delete Book")
        print("5. Add Student")
        print("6. View Students")
        print("7. Search Student")
        print("8. Delete Student")
        print("9. Borrow Book")
        print("10. Return Book")
        print("0. Exit")
        print("========================================")
        
        choice = get_valid_integer("Chọn chức năng (0-10): ")

        if choice == 0:
            print("Cảm ơn bạn đã sử dụng hệ thống. Hẹn gặp lại!")
            break
            
        elif choice == 1:
            b_id = input("Mã sách: ").strip()
            title = input("Tên sách: ").strip()
            author = input("Tác giả: ").strip()
            qty = get_valid_integer("Số lượng: ")
            try:
                # Nếu qty âm, class Book sẽ ném ra ValueError
                new_book = Book(b_id, title, author, qty)
                lib.add_book(new_book)
            except ValueError as e:
                print(f"❌ Lỗi: {e}")

        elif choice == 2:
            lib.view_books()

        elif choice == 3:
            b_id = input("Nhập mã sách cần tìm: ").strip()
            lib.search_book(b_id)

        elif choice == 4:
            b_id = input("Nhập mã sách cần xóa: ").strip()
            lib.delete_book(b_id)

        elif choice == 5:
            s_id = input("Mã sinh viên: ").strip()
            name = input("Họ tên: ").strip()
            cls_name = input("Lớp: ").strip()
            new_student = Student(s_id, name, cls_name)
            lib.add_student(new_student)

        elif choice == 6:
            lib.view_students()

        elif choice == 7:
            s_id = input("Nhập mã sinh viên cần tìm: ").strip()
            lib.search_student(s_id)

        elif choice == 8:
            s_id = input("Nhập mã sinh viên cần xóa: ").strip()
            lib.delete_student(s_id)

        elif choice == 9:
            s_id = input("Nhập mã sinh viên mượn: ").strip()
            b_id = input("Nhập mã sách mượn: ").strip()
            lib.borrow_book(s_id, b_id)

        elif choice == 10:
            s_id = input("Nhập mã sinh viên trả: ").strip()
            b_id = input("Nhập mã sách trả: ").strip()
            lib.return_book(s_id, b_id)

        else:
            print("❌ Lựa chọn không hợp lệ, vui lòng chọn từ 0 đến 10.")

if __name__ == "__main__":
    main()