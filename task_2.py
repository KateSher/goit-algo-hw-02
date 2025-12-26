from collections import deque


def is_palindrome(s: str) -> bool:
    # нормалізуємо: ігноруємо пробіли, регістр та розділові знаки
    d = deque(ch.lower() for ch in s if ch.isalnum())

    # порівнюємо символи з обох кінців
    while len(d) > 1:
        if d.popleft() != d.pop():
            return False
    return True


def main() -> None:
    examples = [
        "Level",        # паліндром
        "Привіт світ",  # не паліндром
    ]

    for text in examples:
        print(f'"{text}" -> {is_palindrome(text)}')


if __name__ == "__main__":
    main()