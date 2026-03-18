import time
t_start = time.perf_counter()
with open("input.txt", "r", encoding="utf-8") as file:
    n = int(file.readline())#после того, как перестал запрашивать input от пользователя, время выполнения сократилось в сотни раз...

def calc_fib(n):
    if n <= 1:#для любого однозначного числа. нет, потому что на повторении меньше девятого выход на двухзначные
        return n
    previous = 0
    current = 1
    for iter in range(n-1):#это и есть алгоритм "от меньшего к большему", кот. хранит всего два числа?
        oldPrevious = previous%10#на первой итерации 0
        previous = current%10
        current = oldPrevious + previous#излишняя операция. складывай только остатки
    return current

with open("output.txt", "w") as file:
    file.write(str(calc_fib(n)%10))#ограничение по времени проебано. попробуй хранить двухзначное число - сумму последних цифр previous и current.

print("Exec time: %s seconds " % (time.perf_counter() - t_start)) #куда печатать время выполнения, и нужно ли?

#как тестировать загрузку памяти - ответь сначала на уже записанные вопросы, а потом думай

