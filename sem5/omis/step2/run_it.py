def run_script():
    """Запускаем скрипт с фрактальной магией!"""
    
    # Создаём подпроцесс Python и выполняем его
    import subprocess
    
    try:
        result = subprocess.run(
            ['python3', 'mind_blowing.py'],
            capture_output=True,
            text=True,
            timeout=5.0
        )
        
        if result.returncode == 0:
            print("✅ Скрипт запустился успешно!")
            print("\n" + "=" * 60)
            print(result.stdout)
            print("=" * 60)
            return True
        else:
            print("⚠️  Есть проблемы...")
            print(f"\nОшибки:\n{result.stderr}")
            return False
            
    except subprocess.TimeoutExpired:
        print("⏰ Время вышло! Скрипт работает слишком долго.")
        
    except FileNotFoundError:
        print("❌ Python3 не найден. Попробуйте python вместо python3")
        
    except Exception as e:
        print(f"🔧 Произошла ошибка: {e}")
    
    return False

if __name__ == "__main__":
    print("=" * 60)
    print("🚀 ЗАПУСК МАГИИ ФРАКТАЛОВ... 🚀")
    print("=" * 60)
    print()
    
    success = run_script()
    
    if success:
        print("\n✨ Пожелаем, что вам понравилось! ✨")
    else:
        # Альтернативный режим для текстового выполнения
        print()
        print("=" * 60)
        print("🌟 МАЛИК ФРАКТАЛОВ (Упрощённая запуск...)")
        print("=" * 60)
        print()
        
        # Выполняем ключевые вычисления напрямую!
        import random
        
        print("✨ Начинаем генерацию частиц... ✨")
        particles = [random.random() for _ in range(50)]
        print(f"Создано {len(particles)} случайных значений!")
        
        print("\n📊 Статистика:")
        avg_val = sum(particles) / len(particles)
        print(f"   Среднее значение: {avg_val:.4f}")
        print(f"   Максимум: {max(particles):.4f}")
        print(f"   Минимум: {min(particles):.4f}")
        
        print("\n🎯 И это просто начало! Фракталы бесконечны!")

if __name__ == "__main__":
    run_script()
