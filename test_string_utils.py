import unittest
import string_utils as su
    
    # Создаёт класс для тестирования функций из string_utils.py с помощью модуля unittest.
    # Каждый метод test_* проверяет определённую функцию:
    # test_reverse_string - проверяет переворот строки
    # test_is_palindrome - проверяет определение палиндромов
    # test_count_words - проверяет подсчёт слов
    # test_count_vowels - проверяет подсчёт гласных
    # test_capitalize_words - проверяет капитализацию слов
    # test_remove_punctuation - проверяет удаление пунктуации
     
class TestStringUtils(unittest.TestCase):

    def test_reverse_string(self):
        self.assertEqual(su.reverse_string("Python"), "nohtyP")

    def test_is_palindrome(self):
        self.assertTrue(su.is_palindrome("A man a plan a canal Panama"))
        self.assertFalse(su.is_palindrome("Hello"))

    def test_count_words(self):
        self.assertEqual(su.count_words("Hello world"), 2)

    def test_count_vowels(self):
        self.assertEqual(su.count_vowels("Hello"), 2)

    def test_capitalize_words(self):
        self.assertEqual(su.capitalize_words("hello world"), "Hello World")

    def test_remove_punctuation(self):
        self.assertEqual(su.remove_punctuation("Hello, world!"), "Hello world")


if __name__ == '__main__':
    unittest.main()

