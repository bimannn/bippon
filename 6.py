#string

a = " Hello, World! "
print(a.strip()) # returns "Hello, World!"



#example
word = "Programming"

print(word[0])   # первый символ → 'P'
print(word[3])   # четвертый символ → 'g'
print(word[-1])  # последний символ → 'g'

# Срезы
print(word[0:6])  # символы с 0 по 5 → 'Progra'
print(word[3:])   # с 3 до конца → 'gramming'
print(word[:6])   # с начала до 5 → 'Progra'
print(word[-6:-1])# с конца → 'ammin'

#2example
name = "python"

print(name.upper())   # 'PYTHON'
print(name.lower())   # 'python'
print(name.title())   # 'Python'


