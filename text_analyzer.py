import string_utils as su


def main():
    choice = input("Enter 1 to type text manually, or 2 to use sample.txt: ")
    if choice == "2":
        try:
            with open("sample.txt", "r", encoding="utf-8") as file:
                text = file.read()
        except FileNotFoundError:
            print("sample.txt not found.")
            return
    else:
        text = input("Enter your text: ")

    print(f"Characters: {len(text)}")
    print(f"Words: {su.count_words(text)}")
    print(f"Vowels: {su.count_vowels(text)}")

    words = text.split()
    longest_word = max(words, key=len) if words else ""
    print(f"Longest word: {longest_word or 'N/A'}")

    palindromes = [w for w in words if su.is_palindrome(w)]
    print(f"Palindromes: {', '.join(palindromes) if palindromes else 'None'}")

    cleaned = su.remove_punctuation(text)
    capitalized = su.capitalize_words(cleaned)
    print("\nText without punctuation (capitalized):")
    print(capitalized)


if __name__ == "__main__":
    main()
