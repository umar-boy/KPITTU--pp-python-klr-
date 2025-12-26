import random


def generate_attendance(days=30):
    """Генерирует список посещаемости 0/1 за days дней"""
    return [random.choice([0, 1]) for _ in range(days)]


def calculate_attendance_percentage(attendance):
    """Вычисляет процент посещаемости"""
    if not attendance:
        return 0
    total_present = sum(attendance)
    return total_present / len(attendance) * 100

def max_consecutive_attendance(attendance):
    """Находит максимальную серию последовательных посещений"""
    max_streak = 0
    current_streak = 0
    for day in attendance:
        if day == 1:
            current_streak += 1
            max_streak = max(max_streak, current_streak)
        else:
            current_streak = 0
    return max_streak


if __name__ == "__main__":
    print("=== Мини-проект: Учебная нагрузка (посещаемость) ===")
    

    attendance = generate_attendance()
    print("Посещаемость по дням (1 - присутствовал, 0 - отсутствовал):")
    print(attendance)
    

    percentage = calculate_attendance_percentage(attendance)
    max_streak = max_consecutive_attendance(attendance)
  
    print(f"Процент посещаемости: {percentage:.2f}%")
    print(f"Максимальная серия посещений: {max_streak} дней")
