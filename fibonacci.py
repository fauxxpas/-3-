import time
t_start = time.perf_counter()
with open("input.txt", "r", encoding="utf-8") as file:
    n = int(file.readline())#после того, как перестал запрашивать input от пользователя, время выполнения сократилось в сотни раз...

def calc_fib(n):
    if n <= 1:
        return n
    previous = 0#если бы не первая итерация, можно было бы обойтись current += previous?
    current = 1
    for iter in range(n-1):#это и есть алгоритм "от меньшего к большему", кот. хранит всего два числа?
        oldPrevious = previous#просто переименовываю 0, 1, заданные на первом шаге
        previous = current
        current = oldPrevious + previous
    return current

with open("output.txt", "w") as file:
    file.write(str(calc_fib(n)))#ограничение по времени проебано. попробуй хранить двухзначное число - сумму последних цифр previous и current.

print("Exec time: %s seconds " % (time.perf_counter() - t_start)) #куда печатать время выполнения, и нужно ли?

