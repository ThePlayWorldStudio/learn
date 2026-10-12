import random
import time
import matplotlib.pyplot as plt

ALPHABET = "абвгдеёжзийклмнопрстуфхцчшщъыьэюя"


def srand(seed: float) -> None:
    """Инициализация генератора псевдослучайных чисел от таймера."""
    random.seed(seed)


def rand() -> int:
    """Генерация случайного числа."""
    return random.randint(0, 2**31 - 1)


def generate_indices(length: int) -> list[int]:
    """Генерация случайной последовательности индексов алфавита через rand() % n."""
    n = len(ALPHABET)
    return [rand() % n for _ in range(length)]


def build_string(indices: list[int], limit: int = 100) -> str:
    """Сборка строки из сгенерированных индексов."""
    return "".join(ALPHABET[i] for i in indices[:limit])


def format_time(seconds: float) -> str:
    """Перевод секунд в удобочитаемый вид для подписей на графике."""
    minute, hour, day = 60, 3600, 86400
    year = 365.25 * day

    if seconds < 1e-3:
        return f"{seconds * 1e6:.1f} мкс"
    if seconds < 1:
        return f"{seconds * 1000:.1f} мс"
    if seconds < minute:
        return f"{seconds:.2f} сек"
    if seconds < hour:
        return f"{seconds / minute:.2f} мин"
    if seconds < day:
        return f"{seconds / hour:.2f} час"
    if seconds < year:
        return f"{seconds / day:.2f} дн"
    return f"{seconds / year:.2e} лет"


def plot_frequency_analysis(indices: list[int]) -> None:
    """Проверка равномерности распределения символов и построение гистограммы."""
    n = len(ALPHABET)
    freq = [0] * n
    for i in indices:
        freq[i] += 1

    total = len(indices)
    expected = total / n

    print(f"Ожидаемая частота на символ: {expected:.2f}")

    plt.figure(figsize=(12, 5))
    chars = list(ALPHABET)
    plt.bar(chars, freq, color='skyblue', edgecolor='black', alpha=0.8, label='Фактическая частота')
    plt.axhline(y=expected, color='red', linestyle='--', linewidth=1.5, label=f'Равномерное ожидание ({expected:.1f})')

    plt.title(f'Проверка равномерности распределения символов (N = {total})')
    plt.xlabel('Символы алфавита')
    plt.ylabel('Количество вхождений')
    plt.grid(axis='y', linestyle=':', alpha=0.6)
    plt.legend()
    plt.tight_layout()
    plt.show()


def average_crack_time(n: int, length: int, speed: float) -> float:
    """Вычисление среднего времени подбора в секундах."""
    total_combinations = n ** length
    return (total_combinations / 2) / speed


def plot_crack_time(n: int, max_length: int = 12) -> None:
    """Построение графика зависимости времени подбора."""
    lengths = list(range(1, max_length + 1))
    
    speed = 8642335
    speed_label = f"v = {speed:,} оп/с".replace(',', ' ')
    
    times = [average_crack_time(n, length, speed) for length in lengths]

    plt.figure(figsize=(12, 7))
    plt.plot(lengths, times, marker='o', linewidth=2, label=speed_label)

    for i, (l, t) in enumerate(zip(lengths, times)):
        if i % 2 == 0 or l == max_length:
            plt.annotate(format_time(t), (l, t), textcoords="offset points", xytext=(0, 10),
                         ha='center', fontsize=8,
                         bbox=dict(boxstyle="round,pad=0.3", fc="white", ec="gray", lw=0.5))

    plt.title(f'Зависимость времени подбора от длины пароля (Алфавит = {n})')
    plt.xlabel('Длина пароля (L)')
    plt.ylabel('Среднее время подбора (секунды)')
    plt.xticks(lengths)
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.legend()
    plt.tight_layout()
    plt.show()


def main() -> None:
    srand(time.time())
    
    length = int(input("Введите длину генерируемой строки (рекомендуется >= 1000): "))

    indices = generate_indices(length)
    print(f"\nСгенерированная строка (первые 100 символов):\n{build_string(indices)}")

    plot_frequency_analysis(indices)
    plot_crack_time(len(ALPHABET))


if __name__ == "__main__":
    main()