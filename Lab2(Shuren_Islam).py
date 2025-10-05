import hashlib

def find_hash_with_leading_zeros(iin, target_zeros=2):
    """
    Находит число, которое при добавлении к ИИН дает хэш SHA256 с заданным количеством ведущих нулей
    """
    counter = 1
    max_attempts = 1000000  # Ограничение на количество попыток
    
    print(f"Поиск хэша с {target_zeros} ведущими нулями для ИИН: {iin}")
    print("=" * 60)
    
    while counter <= max_attempts:
        # Формируем входную строку: ИИН + число
        input_string = f"{iin}+{counter}"
        
        # Вычисляем хэш SHA256
        hash_object = hashlib.sha256(input_string.encode())
        hash_hex = hash_object.hexdigest()
        
        # Проверяем количество ведущих нулей
        if hash_hex.startswith('0' * target_zeros):
            print(f"Найдено подходящее значение!")
            print(f"Входная строка: {input_string}")
            print(f"Хэш SHA256: {hash_hex}")
            print(f"Попытка №: {counter}")
            return input_string, hash_hex, counter
        
        # Выводим прогресс каждые 10000 попыток
        if counter % 10000 == 0:
            print(f"Проверено {counter} значений...")
        
        counter += 1
    
    print(f"Не удалось найти хэш с {target_zeros} ведущими нулями за {max_attempts} попыток")
    return None, None, counter

def verify_hash(input_string):
    """
    Проверяет хэш для заданной входной строки
    """
    hash_object = hashlib.sha256(input_string.encode())
    hash_hex = hash_object.hexdigest()
    
    print(f"\nПроверка хэша:")
    print(f"Входная строка: {input_string}")
    print(f"Хэш SHA256: {hash_hex}")
    
    # Подсчитываем количество ведущих нулей
    leading_zeros = 0
    for char in hash_hex:
        if char == '0':
            leading_zeros += 1
        else:
            break
    
    print(f"Количество ведущих нулей: {leading_zeros}")
    return hash_hex

def main():
    print("=== Лабораторная работа №2: Криптографическая хэш-функция SHA256 ===")
    print("Цель: Найти входное значение, дающее хэш с 2 ведущими нулями\n")
    
    # Ваш ИИН (замените на реальный)
    my_iin = "041007501643"
    
    # Поиск хэша с 2 ведущими нулями
    input_str, hash_result, attempts = find_hash_with_leading_zeros(my_iin, target_zeros=2)
    
    if input_str:
        print("\n" + "=" * 60)
        print("РЕЗУЛЬТАТЫ:")
        print("=" * 60)
        print(f"1. Входное значение: {input_str}")
        print(f"2. Хэш SHA256: {hash_result}")
        print(f"3. Количество попыток: {attempts}")
        print(f"4. Проверка на devmark.ru: https://devmark.ru/tools/sha256")
        print(f"   (введите '{input_str}' для проверки)")
    
    # Дополнительно: попробуем найти с 3 нулями
    print("\n" + "=" * 60)
    print("ПОИСК ХЭША С 3 ВЕДУЩИМИ НУЛЯМИ:")
    print("=" * 60)
    
    input_str_3, hash_result_3, attempts_3 = find_hash_with_leading_zeros(my_iin, target_zeros=3)
    
    if input_str_3:
        print("\n" + "=" * 60)
        print("РЕЗУЛЬТАТ ДЛЯ 3 НУЛЕЙ:")
        print("=" * 60)
        print(f"1. Входное значение: {input_str_3}")
        print(f"2. Хэш SHA256: {hash_result_3}")
        print(f"3. Количество попыток: {attempts_3}")

if __name__ == "__main__":
    main()
