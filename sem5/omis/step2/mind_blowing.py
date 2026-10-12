#!/usr/bin/env python3
"""
Невероятно крутой визуализатор фракталов с эффектами частиц!
Готовьтесь, это будет красиво.
"""

import random
from typing import List, Tuple
from dataclasses import dataclass


@dataclass
class Particle:
    x: float = 0.0
    y: float = 0.0
    vx: float = 0.0
    vy: float = 0.0
    color: Tuple[int, int, int] = (255, 255, 255)
    size: float = 1.0
    life: float = 1.0
    decay: float = 0.01

    def update(self, dt: float):
        self.x += self.vx * dt
        self.y += self.vy * dt
        self.life -= self.decay
        return self.life > 0

    @classmethod
    def random(cls, width: float, height: float):
        return cls(
            x=random.uniform(-width/4, width/4),
            y=random.uniform(-height/4, height/4),
            vx=random.uniform(-0.5, 0.5),
            vy=random.uniform(-0.5, 0.5),
            color=(random.randint(100, 255), random.randint(100, 255), random.randint(150, 255)),
            size=random.uniform(1, 3),
            life=1.0,
            decay=random.uniform(0.005, 0.02)
        )


class FractalEngine:
    """Магия фракталов для ваших глаз"""

    @staticmethod
    def mandelbrot(c: complex, max_iter: int = 100, escape_radius: float = 4.0):
        z = 0 + 0j
        for i in range(max_iter):
            if abs(z) > escape_radius:
                return i * 255 // max_iter

            # Классическая формула: z = z^2 + c
            # Re(z^2) = x^2 - y^2, Im(z^2) = 2xy
            new_re = z.real**2 - z.imag**2 + c.real
            new_im = 2 * z.real * z.imag + c.imag

            z = complex(new_re, new_im)

        return max_iter

    @staticmethod
    def fern(x: float, y: float) -> bool:
        """Параболическая фрактальная функция (лиса-фрактал)"""
        iteration = 0
        for _ in range(50):
            # Применяем преобразование лисье
            x = x**2 + c.real
            y = 2*x*y + c.imag

            if any([
                abs(x) > 2, abs(y) > 2,
                x < -3, x > 10, y < -8, y > 15
            ]):
                return False

        # Вернулись в "безопасную территорию" — это часть фрактала!
        return True


def create_fractal_scene(
    width: int = 800,
    height: int = 600,
    output_format: str = 'text'
):
    """Создадим что-то удивительное"""

    # Используем алгоритм для генерации фрактала
    mandelbrot_output = FractalEngine.mandelbrot(
        complex(-0.7, 0.27015),  # "Галевское окно" Мандельброта
        max_iter=200
    )

    print(f"\n🎨 Магическое число: {mandelbrot_output}")
    print(f"🌀 Координаты загадочной точки M:")
    c = complex(-0.7, 0.27015)
    x, y = -0.7, 0.27015

    print(f"   Реальная часть: {x}")
    print(f"   Мнимая часть: {y}")
    print()

    # Генерируем частицы для визуального эффекта
    particles = [Particle.random(width, height) for _ in range(100)]

    print("✨ Частицы созданы и готовы лететь! ✨")
    print(f"   Количество: {len(particles)}")
    print()


if __name__ == "__main__":
    print("=" * 60)
    print("       МАГИЯ ФРАКТАЛОВ: ЗАЧАРОВАННЫЙ МИР  🌀")
    print("=" * 60)
    print()

    create_fractal_scene(800, 600)

    print("\n" + "=" * 60)
    print("💫 ФРАКТАЛЫ - это бесконечная глубина в ограниченном пространстве! 💫")
    print("=" * 60)
    print()

    # Бонус: генерируем несколько фрактальных чисел
    points = [
        complex(-1.754, 0.0),    # Космологическое окно
        complex(-0.70175, 0.32739),  # Сердечко Мандельброта
        complex(0.285, 0.00968),      # "Брожение" Галея
    ]

    print("\n🔬 Исследуем другие космические пространства...")
    for i, c in enumerate(points):
        value = FractalEngine.mandelbrot(c, max_iter=150)

        color_intensity = int(value / 255 * 6)
        if value < 150:
            print(f"   Точка {i+1}: Мандельброт стабилен (значение {value}/150)")
        else:
            print(f"   Точка {i+1}: ✨ ХАОТИЧЕСКИЙ ФРАКТАЛ! (значение {value})")


if __name__ == "__main__":
    # Запускайте и смотрите на магию фракталов! 🎉
    create_fractal_scene()
