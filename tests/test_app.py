from app import add

def test_add_success():
    # Проверяем, что функция работает правильно
    assert add(10, 5) == 15

def test_add_fail():
    # Раскомментируй строку ниже, чтобы увидеть, как падает Pipeline
    # assert add(2, 2) == 5
    pass