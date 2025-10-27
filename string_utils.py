import string
#"переводчик" для удаления знаков препинания.
TRANSLATOR = str.maketrans('', '', string.punctuation)

def _ensure_string(s):
    if not isinstance(s, str):
        raise TypeError("Input must be a string")
# Вспомогательная функция проверяет, что переданный аргумент - строка. Если нет - вызывает ошибку.
def reverse_string(s): 
# Меняет местами пример PYTHON БУДЕТ NOHTYP
    _ensure_string(s)
    return s[::-1]
    """Переворачивает строку.

    Пример:
        >>> reverse_string("Python")
        'nohtyP'
    """
def is_palindrome(s):
    """Проверяет, является ли строка палиндромом (игнорирует пробелы и пунктуацию).

    Пример:
        >>> is_palindrome("А роза упала на лапу Азора")
        True
    """
    _ensure_string(s)
    s = s.translate(TRANSLATOR).replace(" ", "").lower()
    return s == s[::-1]

def count_words(s):
    """
    Считает количество слов в строке.
    Поддерживает Unicode (русский, английский и т.д.)

    Пример:
        >>> count_words("Привет мир!")
        2
    """
    _ensure_string(s)
    """Скчитывает количество слов"""
    return len(s.split())


def count_vowels(s):
    """Считает количество гласных (русские и английские буквы).

    Пример:
        >>> count_vowels("Hello мир")
        3
    """
    _ensure_string(s)
    vowels = "aeiouаеёиоуыэюя"
    return sum(1 for char in s.lower() if char in vowels)

def capitalize_words(s):
    """Делает первую букву каждого слова заглавной.

    Пример:
        >>> capitalize_words("hello world")
        'Hello World'
    """
    _ensure_string(s)
    return s.title()

def remove_punctuation(s):
    """Удаляет всю пунктуацию (латиницу, кириллицу и прочие символы Юникода).

    Пример:
        >>> remove_punctuation("Привет, мир!")
        'Привет мир'
    """
    _ensure_string(s)
    return s.translate(TRANSLATOR)
# Удаляет все знаки препинания из строки.

