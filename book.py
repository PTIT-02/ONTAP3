from abc import ABC, abstractmethod

# Abstraction: Lớp cha trừu tượng cho các vật phẩm trong thư viện


class LibraryItem(ABC):
    @abstractmethod
    def show_info(self):
        pass


class Book(LibraryItem):
    def __init__(self, book_id, title, author, quantity):
        self.id = book_id
        self.title = title
        self.author = author
        # Encapsulation: Biến private, được kiểm duyệt qua setter
        self.quantity = quantity

    # Getter
    @property
    def quantity(self):
        return self.__quantity

    # Setter: Nơi xử lý ngoại lệ số lượng âm
    @quantity.setter
    def quantity(self, value):
        if not isinstance(value, int):
            raise ValueError("Số lượng sách phải là một số nguyên!")
        if value < 0:
            raise ValueError("Số lượng sách không được là số âm!")
        self.__quantity = value

    # Polymorphism: Ghi đè phương thức hiển thị
    def show_info(self):
        print(f"{self.id} | {self.title} | {self.author} | {self.quantity}")
