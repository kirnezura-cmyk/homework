from contextlib import AbstractAsyncContextManager

from loguru import logger

# 1. Сравнивает первый и второй элементы. Если первый больше второго — меняет их местами.
# 2. Переходит к следующей паре (второй и третий элементы) и повторяет сравнение и обмен.
# 3. Доходит до конца неотсортированной части массива. После первого прохода самый большой элемент оказывается на своем месте в конце.
# 4. Повторяет проходы, уменьшая границу неотсортированной части на один элемент, пока массив не будет отсортирован полностью.

if __name__ == '__main__':

    example_list = [4,6,10,2,1,7,9,5]

    lange=len(example_list)


    for h in range(len(example_list)):

        for a in range(0, lange - 1 - h):

            if example_list[a] > example_list[a + 1]:
                        c = example_list[a]
                        d = example_list[a + 1]

                        example_list[a] = d
                        example_list[a + 1] = c


print(example_list)





