# markdown_converter.py (в ветке feature-bold)

def bold(s: str) -> str:
    """
    Преобразует текст, обрамлённый двумя звёздочками (**), в тег <strong>.
    Если формат не соблюдён, возвращает исходную строку.
    """
    # Проверяем, начинается ли строка с ** и заканчивается ли на **,
    # и состоит ли строка более чем из 4 символов (минимум **...**).
    if len(s) >= 4 and s.startswith('**') and s.endswith('**'):
        potential_inner = s[2:-2] # Извлекаем содержимое между **
        # Проверим, что строка имеет вид **...** целиком.
        # Это нужно, чтобы не обрабатывать строки вроде "**a**b**" как "<strong>a</strong>b**".
        if f"**{potential_inner}**" == s:
             return f"<strong>{potential_inner}</strong>"
    # Если формат не соблюдён, возвращаем исходную строку
    return s


def itallic(s: str) -> str: # Осталось без изменений
    """
    Преобразует текст, обрамлённый одной звёздочкой (*), в тег <em>.
    Если формат не соблюдён, возвращает исходную строку.
    """
    # Пока что просто возвращаем исходную строку
    return s

if __name__ == "__main__":
    # Примеры использования
    print("--- Заглушки функций ---")
    print(f"bold('**test**') -> {bold('**test**')}") # Результат изменится
    print(f"itallic('*test*') -> {itallic('*test*')}")
    print("--- Конец заглушек ---")

    # Тесты для bold
    print("\n--- Тесты для bold ---")
    print(f"bold('**bold text**') -> {bold('**bold text**')}")
    print(f"bold('*not bold*') -> {bold('*not bold*')}")
    print(f"bold('**') -> {bold('**')}")
    print(f"bold('text') -> {bold('text')}")
    print(f"bold('**text') -> {bold('**text')}")
    print(f"bold('text**') -> {bold('text**')}")
    print(f"bold('**a**b**') -> {bold('**a**b**')}") # Доп. тест
    print("--- Конец тестов для bold ---")
