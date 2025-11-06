class Student:
    def __init__(self, surname, name, phone):
        self.surname = surname
        self.name = name
        self.phone = phone
    
    def __lt__(self, other):
        return self.surname < other.surname
    
    def __eq__(self, other):
        if not isinstance(other, Student):
            return False
        return (self.surname == other.surname and 
                self.name == other.name and 
                self.phone == other.phone)
    
    def __str__(self):
        return f"{self.surname} {self.name}: {self.phone}"

class TreeNode:
    def __init__(self, student):
        self.data = student
        self.left = None
        self.right = None

class BinarySearchTree:
    def __init__(self):
        self.root = None
    
    def insert(self, student):
        self.root = self._insert(self.root, student)
    
    def _insert(self, node, student):
        if node is None:
            return TreeNode(student)
        
        if student < node.data:
            node.left = self._insert(node.left, student)
        elif node.data < student:
            node.right = self._insert(node.right, student)
        
        return node
    
    def delete(self, student):
        self.root = self._delete(self.root, student)
    
    def _delete(self, node, student):
        if node is None:
            return None
        
        if student < node.data:
            node.left = self._delete(node.left, student)
        elif node.data < student:
            node.right = self._delete(node.right, student)
        else:
            if node.left is None:
                return node.right
            elif node.right is None:
                return node.left
            
            min_node = self._find_min(node.right)
            node.data = min_node.data
            node.right = self._delete(node.right, min_node.data)
        
        return node
    
    def _find_min(self, node):
        while node and node.left:
            node = node.left
        return node
    
    def search(self, surname):
        return self._search(self.root, surname)
    
    def _search(self, node, surname):
        if node is None:
            return None
        
        if surname < node.data.surname:
            return self._search(node.left, surname)
        elif node.data.surname < surname:
            return self._search(node.right, surname)
        else:
            return node.data
    
    def search_all_by_surname(self, surname):
        results = []
        self._search_all_by_surname(self.root, surname, results)
        return results
    
    def _search_all_by_surname(self, node, surname, results):
        if node:
            self._search_all_by_surname(node.left, surname, results)
            if node.data.surname == surname:
                results.append(node.data)
            self._search_all_by_surname(node.right, surname, results)
    
    def display_all(self):
        print("Телефонний довідник:")
        self._inorder(self.root)
    
    def _inorder(self, node):
        if node:
            self._inorder(node.left)
            print(node.data)
            self._inorder(node.right)
    
    def is_empty(self):
        return self.root is None

def input_student():
    surname = input("Введіть прізвище: ").strip()
    name = input("Введіть ім'я: ").strip()
    phone = input("Введіть телефон: ").strip()
    return Student(surname, name, phone)

def display_menu():
    print("\n Телефонний довідник групи ")
    print("1. Додати здобувача")
    print("2. Видалити здобувача")
    print("3. Знайти здобувача за прізвищем")
    print("4. Знайти всіх здобувачів з прізвищем")
    print("5. Показати весь довідник")
    print("6. Вийти")

def main():
    phone_book = BinarySearchTree()
    
    test_students = [
        Student("Іваненко", "Петро", "+380501234567"),
        Student("Петренко", "Марія", "+380671234568"),
        Student("Сидоренко", "Олексій", "+380631234569"),
        Student("Коваленко", "Анна", "+380501234570"),
        Student("Іваненко", "Оксана", "+380671234571")
    ]
    
    for student in test_students:
        phone_book.insert(student)
    
    while True:
        display_menu()
        choice = input("Оберіть опцію (1-6): ").strip()
        
        if choice == '1':
            print("\nДодавання нового здобувача")
            student = input_student()
            phone_book.insert(student)
            print("Здобувача додано успішно!")
            
        elif choice == '2':
            print("\nВидалення здобувача")
            if phone_book.is_empty():
                print("Довідник порожній!")
                continue
            
            surname = input("Введіть прізвище для видалення: ").strip()
            results = phone_book.search_all_by_surname(surname)
            
            if not results:
                print("Здобувачів з таким прізвищем не знайдено.")
            elif len(results) == 1:
                phone_book.delete(results[0])
                print("Здобувача видалено успішно!")
            else:
                print("Знайдено кілька здобувачів:")
                for i, student in enumerate(results, 1):
                    print(f"{i}. {student}")
                
                try:
                    index = int(input("Введіть номер для видалення: ")) - 1
                    if 0 <= index < len(results):
                        phone_book.delete(results[index])
                        print("Здобувача видалено успішно!")
                    else:
                        print("Невірний номер!")
                except ValueError:
                    print("Невірний ввід!")
        
        elif choice == '3':
            print("\nПошук здобувача за прізвищем")
            surname = input("Введіть прізвище: ").strip()
            result = phone_book.search(surname)
            
            if result:
                print("Знайдено:")
                print(result)
            else:
                print("Здобувача з таким прізвищем не знайдено.")
        
        elif choice == '4':
            print("\nПошук всіх здобувачів з прізвищем")
            surname = input("Введіть прізвище: ").strip()
            results = phone_book.search_all_by_surname(surname)
            
            if results:
                print(f"Знайдено {len(results)} здобувачів:")
                for student in results:
                    print(student)
            else:
                print("Здобувачів з таким прізвищем не знайдено.")
        
        elif choice == '5':
            print("\nВесь телефонний довідник")
            if phone_book.is_empty():
                print("Довідник порожній!")
            else:
                phone_book.display_all()
        
        elif choice == '6':
            print("Вихід з програми")
            break
        
        else:
            print("Невірний вибір! Спробуйте ще раз.")

if __name__ == "__main__":
    main()