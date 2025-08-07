# Задание.
# 🦄 “Превращение единорогов в радугу”

# Вам дан список единорогов, каждый представлен в виде словаря с полем color.
# Напишите функцию unicorns_to_rainbows(unicorns: list[dict]) -> list[str], которая превращает каждого единорога в строку:
# "🌈 Rainbow unicorn of color COLOR", где COLOR — цвет единорога.

unicorns = [{'color': 'pink'}, {'color': 'blue'}, {'color': 'sparkly'}]

def unicorns_to_rainbows(unicorns: list[dict]) -> list[str]:
    print('[')
    for i in unicorns:
        for key, value in i.items():
            print(f'  "🌈 Rainbow unicorn of {key} {value}"')
    print(']')

print(unicorns_to_rainbows(unicorns))
