# Сортировка выбором (Selection Sort) работает по простому принципу: на каждом шаге мы находим самый маленький элемент в неотсортированной части списка и ставим его в начало этой части.
#
# Алгоритм по шагам
#
# Представим, что у нас есть список чисел: [64, 25, 12, 22, 11]. Список условно делится на две части: отсортированную (слева, изначально пустая) и неотсортированную (справа, изначально весь список).
# 1. Поиск минимума: Начинаем с первого элемента (64) и считаем его временным минимумом. Проходим по всему списку в поисках числа, которое меньше. Находим 11.
# 2. Обмен (Swap): Меняем местами первый элемент (64) и найденный минимум (11). Теперь 11 стоит на своем законном месте — в самом начале.
# 	• Результат после 1-го прохода: [11] (отсортировано) + [25, 12, 22, 64] (осталось отсортировать).
# 3. Повторение для оставшейся части: Сдвигаем границу на один элемент вправо. Теперь ищем минимум среди [25, 12, 22, 64]. Находим 12.
# 4. Снова обмен: Меняем местами 25 и 12.
# 	• Результат после 2-го прохода: [11, 12] + [25, 22, 64].
# 5. Продолжаем до конца: На следующем шаге находим 22 и меняем с 25 -> [11, 12, 22, 25, 64].
# 6. Завершение: Когда в неотсортированной части остается всего один элемент (64), алгоритм останавливается — этот элемент автоматически оказывается самым большим и стоит на нужном месте.
#a!=b

from loguru import logger

def remove_duplicates(func):
    """
    Description:
    :param func:
    :return:
    """
    # 1. Method Wrapper
    logger.info(f"Wrapper init...")
    # 2. New method
    def inside_job(num):
        # 3.1 Call original method -> selection_sort
        numbers = func(num)

        # 3.2 Now  call -> remove_duplicates
        result = remove_duplicates(numbers)
        return result
    return inside_job


@remove_duplicates
def selection_sort(given_list: list) -> list:
    """
    SORTING numbers
    :param numbers: unsorted list of numbers
    :return: sorted list of numbers
    """
    numbers = given_list.copy()
    for i in range(len(numbers)):
        min_index = i
        # двигаем границу проверяем минимум

        for j in range(i + 1, len(numbers)):
            if numbers[j] < numbers[min_index]:
                min_index = j

        if i != min_index:
            numbers[i], numbers[min_index] = numbers[min_index], numbers[i]
    return numbers




def remove_duplicates(numbers: list) -> list:
    """
    REMOVE DUPLICATES
    :param numbers: list of numbers sorted
    :return: list without duplicated numbers
    """
    result = [numbers[0]]
    for number in numbers[1:]:
        if number != result[-1]:
            result.append(number)
    return result


if __name__ == "__main__":

    numbers = [64, 25, 12, 22,11,11, 11,45,6567,432,45,245,658,235,7,235,98]
    sorted_numbers = selection_sort(numbers)
    logger.info(sorted_numbers)





