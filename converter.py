# Автор: Рамзаев Ш.А.
# Этот файл является частью проекта 'hello-engineer'

# chmod_analyzer.py

permissions_map = {
    '0': '---',
    '1': '--x',
    '2': '-w-',
    '3': '-wx',
    '4': 'r--',
    '5': 'r-x',
    '6': 'rw-',
    '7': 'rwx'
}

octal = input("Введите трехзначное восьмеричное число: ")

result = ''
for digit in octal:
    result += permissions_map[digit]

print("Права доступа:", result)
