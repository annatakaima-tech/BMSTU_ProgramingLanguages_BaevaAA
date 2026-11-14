import re

text = input("Введите строку: ")

date = r"\b(0[1-9]|[12]\d|3[01])[./-](0[1-9]|1[0-2])[./-](\d{4}|\d{2})\b"
time = r"\b([01]?\d|2[0-3])[.:][0-5]\d\b"
integer = r"[+-]?\d+"
real = r"[+-]?(\d+\.\d*|\.\d+|\d+)([eE][+-]?\d+)?"
natural = r"\d+"
capital = r"[А-ЯЁA-Z]+"
letter_digit = r"\b\w*[А-Яа-яЁё]\w*\d\w*\b"
big_word = r"\b[А-ЯЁA-Z]\w*"
vowel_word = r"\b[АЕЁИОУЫЭЮЯаеёиоуыэюяAEIOUaeiou]\w*"

print("Дата:", re.findall(date, text))
print("Время:", re.findall(time, text))
print("Целые числа:", re.findall(integer, text))
print("Вещественные числа:", re.findall(real, text))
print("Натуральные числа:", re.findall(natural, text))
print("Заглавные буквы:", re.findall(capital, text))
print("Слова с цифрой:", re.findall(letter_digit, text))
print("Слова с большой буквы:", re.findall(big_word, text))
print("Слова на гласную:", re.findall(vowel_word, text))