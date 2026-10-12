ALPHABET = "абвгдеёжзийклмнопрстуфхцчшщъыьэюя" 
N = len(ALPHABET)
INDEX = {ch: i for i, ch in enumerate(ALPHABET)}


def shift_text(text: str, key: int) -> str:
    """Циклический сдвиг каждой буквы на key позиций. Регистр и прочие символы сохраняются."""
    result = []
    for ch in text:
        low = ch.lower()
        if low in INDEX:
            new = ALPHABET[(INDEX[low] + key) % N]
            result.append(new.upper() if ch.isupper() else new)
        else:
            result.append(ch)
    return "".join(result)


def encrypt(text: str, key: int) -> str:
    """C = (P + k) mod N"""
    return shift_text(text, key)


def decrypt(text: str, key: int) -> str:
    """P = (C - k) mod N"""
    return shift_text(text, -key)



def brute_force(cipher_text: str):
    """Перебор всех ключей 1..N-1. Возвращает список (key, text)."""
    results = []
    for k in range(1, N):
        plain = decrypt(cipher_text, k)
        results.append((k, plain))
    return results


def attack_visual(cipher_text: str, preview: int = 60):
    """Визуальный метод: печатаем вариант для каждого ключа, человек выбирает осмысленный."""
    print(f"\n{'Ключ':>4} | Результат расшифрования (первые {preview} симв.)")
    print("-" * 4 + "-+-" + "-" * (preview + 10))
    for k, plain in brute_force(cipher_text):
        print(f"{k:>4} | {plain[:preview]}")



def read_key() -> int:
    while True:
        try:
            return int(input(f"Ключ (целое число, 1..{N - 1}): ")) % N
        except ValueError:
            print("Нужно ввести целое число.")


def main():
    while True:
        print("1 - зашифровать")
        print("2 - расшифровать")
        print("3 - атака перебором")
        print("0 - выход")
        choice = input("Выбор: ").strip()
        if choice == "1":
            text = input("Исходный текст: ")
            print("Шифртекст:", encrypt(text, read_key()))
        elif choice == "2":
            text = input("Шифртекст: ")
            print("Открытый текст:", decrypt(text, read_key()))
        elif choice == "3":
            attack_visual(input("Шифртекст: "))
        elif choice == "0":
            break
        else:
            print("Неверный пункт меню.")


if __name__ == "__main__":
    main()