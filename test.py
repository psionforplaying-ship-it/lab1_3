from lib import count_common_elements


def test_count_common_elements():
    """Тестирование функции count_common_elements"""

    # Тест 1: Обычный случай (из примера)
    result = count_common_elements([1, 2, 3, 4], [2, 3, 5], [0, 2, 3, 7])
    assert result == 2, f"Ожидалось 2, получено {result}"
    print("✔ Тест 1 пройден: обычный случай")

    # Тест 2: Все элементы одинаковые
    result = count_common_elements([1, 2, 3], [1, 2, 3], [1, 2, 3])
    assert result == 3, f"Ожидалось 3, получено {result}"
    print("✔ Тест 2 пройден: все элементы одинаковые")

    # Тест 3: Нет общих элементов
    result = count_common_elements([1, 2], [3, 4], [5, 6])
    assert result == 0, f"Ожидалось 0, получено {result}"
    print("✔ Тест 3 пройден: нет общих элементов")

    # Тест 4: Один из списков пустой
    result = count_common_elements([1, 2, 3], [], [2, 3])
    assert result == 0, f"Ожидалось 0, получено {result}"
    print("✔ Тест 4 пройден: один список пустой")

    # Тест 5: Только один список
    result = count_common_elements([1, 2, 3])
    assert result == 3, f"Ожидалось 3, получено {result}"
    print("✔ Тест 5 пройден: один список")


if __name__ == "__main__":
    test_count_common_elements()
    print("\n✅ Все тесты пройдены успешно!")
