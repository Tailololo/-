class Stack:
    """Класс, реализующий стек (LIFO)"""

    def __init__(self):
        """Инициализация пустого стека"""
        self.items = []

    def is_empty(self):
        """Проверка стека на пустоту"""
        return len(self.items) == 0

    def push(self, item):
        """Добавляет элемент на вершину стека"""
        self.items.append(item)

    def pop(self):
        """Удаляет и возвращает верхний элемент стека"""
        if not self.is_empty():
            return self.items.pop()
        return None

    def peek(self):
        """Возвращает верхний элемент стека без удаления"""
        if not self.is_empty():
            return self.items[-1]
        return None

    def size(self):
        """Возвращает количество элементов в стеке"""
        return len(self.items)

    def __str__(self):
        """Строковое представление стека"""
        return f"Stack: {self.items}"


def is_balanced(sequence):
    """
    Проверяет сбалансированность скобок в строке

    Args:
        sequence: строка со скобками для проверки

    Returns:
        bool: True если скобки сбалансированы, False в противном случае
    """
    # Создаем стек
    stack = Stack()

    # Словарь соответствия открывающих и закрывающих скобок
    brackets = {
        '(': ')',
        '[': ']',
        '{': '}'
    }

    # Множество открывающих скобок
    opening_brackets = set(brackets.keys())

    # Множество закрывающих скобок
    closing_brackets = set(brackets.values())

    # Проходим по каждому символу в строке
    for char in sequence:
        # Если символ - открывающая скобка, помещаем её в стек
        if char in opening_brackets:
            stack.push(char)

        # Если символ - закрывающая скобка
        elif char in closing_brackets:
            # Если стек пуст, значит закрывающая скобка без открывающей
            if stack.is_empty():
                return False

            # Получаем верхний элемент стека (последнюю открывающую скобку)
            last_opening = stack.pop()

            # Проверяем, соответствует ли закрывающая скобка открывающей
            if brackets[last_opening] != char:
                return False

    # В конце проверяем, что стек пуст (все скобки закрыты)
    return stack.is_empty()


def check_balance_with_message(sequence):
    """
    Проверяет сбалансированность и возвращает сообщение

    Args:
        sequence: строка со скобками для проверки

    Returns:
        str: сообщение о результате проверки
    """
    if is_balanced(sequence):
        return "Сбалансированно"
    else:
        return "Несбалансированно"


def main():
    """Основная функция программы"""
    print("=" * 50)
    print("ПРОВЕРКА СБАЛАНСИРОВАННОСТИ СКОБОК")
    print("=" * 50)
    print("Поддерживаемые скобки: ( ) [ ] { }")
    print("-" * 50)

    while True:
        print("\n1. Проверить строку")
        print("2. Проверить примеры")
        print("3. Выход")

        choice = input("\nВыберите действие (1-3): ").strip()

        if choice == "1":
            sequence = input("Введите строку со скобками: ").strip()
            result = check_balance_with_message(sequence)
            print(f"\nРезультат: {result}")

        elif choice == "2":
            test_cases = [
                "(((([{}]))))",
                "[([])((([[[]]])))]{()}",
                "{{[()]}}",
                "}{}",
                "{{[(])]}}",
                "[[{())}]"
            ]

            print("\nТестовые примеры:")
            print("-" * 30)
            for test in test_cases:
                result = check_balance_with_message(test)
                print(f"{test:30} → {result}")

        elif choice == "3":
            print("\nПрограмма завершена.")
            break

        else:
            print("Неверный выбор. Попробуйте снова.")


def test_stack():
    """Функция для тестирования класса Stack"""
    print("\nТЕСТИРОВАНИЕ КЛАССА STACK")
    print("-" * 30)

    stack = Stack()
    print(f"Создан пустой стек")
    print(f"is_empty(): {stack.is_empty()} (должно быть True)")

    stack.push(1)
    stack.push(2)
    stack.push(3)
    print(f"\nПосле push(1), push(2), push(3):")
    print(f"Стек: {stack}")
    print(f"size(): {stack.size()} (должно быть 3)")
    print(f"is_empty(): {stack.is_empty()} (должно быть False)")

    top = stack.peek()
    print(f"\npeek(): {top} (должно быть 3)")
    print(f"Стек после peek(): {stack} (не изменился)")

    popped = stack.pop()
    print(f"\npop(): {popped} (должно быть 3)")
    print(f"Стек после pop(): {stack}")
    print(f"size(): {stack.size()} (должно быть 2)")

    stack.pop()
    stack.pop()
    print(f"\nПосле двух pop():")
    print(f"is_empty(): {stack.is_empty()} (должно быть True)")
    print(f"pop() из пустого стека: {stack.pop()} (должно быть None)")


if __name__ == "__main__":
    # Раскомментируйте для тестирования класса Stack
    # test_stack()

    # Запуск основной программы
    main()