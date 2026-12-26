from loguru import logger
import pytest


# Как работает алгоритм (пошагово)
# Представьте, что у вас есть список чисел: [8, 3, 1, 7, 0, 10, 2].
# 1. Выбор опорного элемента (Pivot). Из списка выбирается один любой элемент, который называют опорным.
# Часто берут средний, первый или последний элемент. Допустим, мы выбрали число 7.
# 2. Разделение (Partitioning). Все остальные элементы списка сравниваются с опорным и распределяются на две группы:
# 	• Меньше опорного (идут влево): [3, 1, 0, 2]
# 	• Равные опорному (остаются в центре): [7]
# 	• Больше опорного (идут вправо): [8, 10]
# 3. Рекурсия. Теперь алгоритм повторяет шаги 1 и 2 отдельно для левой группы [3, 1, 0, 2] и отдельно для правой [8, 10].
# 4. Базовый случай (остановка). Деление прекращается, когда в подсписке остается 0 или 1 элемент — такой список уже считается отсортированным.
# 5. Сборка. Отсортированные левая часть, опорный элемент и правая часть склеиваются обратно в один список: [0, 1, 2, 3] + [7] + [8, 10] = [0, 1, 2, 3, 7, 8, 10].
#



def remove_dups(arr):
    result = []
    for x in arr:
        if x not in result:
            result.append(x)
    return result


def quick_sort(arr):
    nums = []
    for x in arr:
        if type(x) in (int, float):
            nums.append(x)

    if len(nums) <= 1:
        return nums

    pivot = nums[0]

    smaller = []
    equal = []
    bigger = []
    for x in nums:
        if x < pivot:
            smaller.append(x)
        elif x > pivot:
            bigger.append(x)
        else:
            equal.append(x)

    sorted_left = quick_sort(smaller)
    sorted_right = quick_sort(bigger)

    combined = sorted_left + equal + sorted_right
    return remove_dups(combined)


def test_one():
    result = quick_sort([8, 3, 1, 7, 0, 10, 2])
    print("test_one:", result)
    assert result == [0, 1, 2, 3, 7, 8, 10]


def test_two():
    result = quick_sort([])
    print("test_two:", result)
    assert result == []


def test_three():
    result = quick_sort([5, 5, "a", 2, 1])
    print("test_three:", result)
    assert result == [1, 2, 5]


if __name__ == "__main__":
    ans = quick_sort([8, 3, 1, 7, 0, 10, 2, 7])
    logger.info(ans)
    print("Ответ:", ans)