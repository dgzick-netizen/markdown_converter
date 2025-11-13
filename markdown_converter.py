# markdown_converter.py (в ветке feature-itallic)

def bold(s: str) -> str: # Осталось без изменений после merge feature-bold
    """
    Преобразует текст, обрамлённый двумя звёздочками (**), в тег <strong>.
    Если формат не соблюдён, возвращает исходную строку.
    """
    if len(s) >= 4 and s.startswith('**') and s.endswith('**'):
        potential_inner = s[2:-2]
        if f"**{potential_inner}**" == s:
             return f"<strong>{potential_inner}</strong>"
    return s


def itallic(s: str) -> str: # --- Реализация для itallic ---
    """
    Преобразует текст, обрамлённый одной звёздочкой (*), в тег <em>.
    Если формат не соблюдён, возвращает исходную строку.
    """
    # Проверяем, начинается ли строка с * и заканчивается ли на *,
    # и состоит ли строка более чем из 2 символов (минимум *...*).
    if len(s) >= 2 and s.startswith('*') and s.endswith('*'):
        potential_inner = s[1:-1] # Извлекаем содержимое между *
        # Проверим, что строка имеет вид *...* целиком.
        if f"*{potential_inner}*" == s:
             return f"<em>{potential_inner}</em>"
    # Если формат не соблюдён, возвращаем исходную строку
    return s

if __name__ == "__main__":
    # Примеры использования
    print("--- Заглушки функций ---")
    print(f"bold('**test**') -> {bold('**test**')}")
    print(f"itallic('*test*') -> {itallic('*test*')}") # Результат изменится
    print("--- Конец заглушек ---")

    # Тесты для bold
    print("\n--- Тесты для bold ---")
    print(f"bold('**bold text**') -> {bold('**bold text**')}")
    print(f"bold('*not bold*') -> {bold('*not bold*')}")
    print(f"bold('**') -> {bold('**')}")
    print(f"bold('text') -> {bold('text')}")
    print(f"bold('**text') -> {bold('**text')}")
    print(f"bold('text**') -> {bold('text**')}")
    print(f"bold('**a**b**') -> {bold('**a**b**')}")
    print("--- Конец тестов для bold ---")

    # Тесты для itallic
    print("\n--- Тесты для itallic ---")
    print(f"itallic('*italic text*') -> {itallic('*italic text*')}")
    print(f"itallic('**not italic**') -> {itallic('**not italic**')}")
    print(f"itallic('*') -> {itallic('*')}")
    print(f"itallic('text') -> {itallic('text')}")
    print(f"itallic('*text') -> {itallic('*text')}")
    print(f"itallic('text*') -> {itallic('text*')}")
    print(f"itallic('*a*b*') -> {itallic('*a*b*')}") # Доп. тест
    print("--- Конец тестов для itallic ---")
