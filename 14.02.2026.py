import itertools, time

def benchmark(func):
    def wrapper(*args, **kwargs):
        time1 = time.time()
        func(*args, **kwargs)
        print((time.time() - time1) * 1_000_000_000, "наносек")
    return wrapper

@benchmark
def next_permutation(a):
    while True:
        """Генерирует следующую лексикографическую перестановку (Алгоритм Нарайаны)"""
        i = len(a) - 2
        # 1. Найти наибольший i, такой что a[i] < a[i + 1]
        while i >= 0 and a[i] >= a[i + 1]:
            i -= 1

        if i == -1:
            break

        # 2. Найти наибольший j > i, такой что a[j] > a[i]
        j = len(a) - 1
        while a[j] <= a[i]:
            j -= 1

        # 3. Поменять местами a[i] и a[j]
        a[i], a[j] = a[j], a[i]

        # 4. Перевернуть хвост (после i)
        a[i + 1:] = reversed(a[i + 1:])
        print(a)

@benchmark
def johnson_trotter(a, n):
    # Инициализация: числа от 1 до n
    # Каждое число имеет направление: -1 (влево) или 1 (вправо)
    directions = [-1] * n

    def get_mobile_idx():
        max_mobile = -1
        mobile_idx = -1
        for i in range(n):
            # Проверяем, куда указывает стрелка и меньше ли сосед
            neighbor_idx = i + directions[i]
            if 0 <= neighbor_idx < n:
                if a[i] > a[neighbor_idx]:
                    if a[i] > max_mobile:
                        max_mobile = a[i]
                        mobile_idx = i
        return mobile_idx

    print(list(a))  # Первая перестановка

    while True:
        idx = get_mobile_idx()
        if idx == -1:
            break

        mobile_val = a[idx]
        target_idx = idx + directions[idx]

        # 1. Меняем местами подвижный элемент с соседом
        a[idx], a[target_idx] = a[target_idx], a[idx]
        directions[idx], directions[target_idx] = directions[target_idx], directions[idx]

        # 2. Меняем направление всех элементов, которые больше текущего подвижного
        for i in range(n):
            if a[i] > mobile_val:
                directions[i] *= -1

        print(list(a))


def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n-1)

# 1
classes = ["музыка", "математика", "русский язык", "литература", "история"]
for i in itertools.permutations(classes, 5):
    print(*i)

# 2
print()
nums = [1, 4, 7]
for i in itertools.permutations(nums, 3):
    for j in i:
        print(j, end="")
    print()

# 3
print()
nums = [3, 4, 7, 6]
for i in itertools.permutations(nums, 4):
    if i[-1] % 2 != 0:
        for j in i:
            print(j, end="")
        print()
# 4
print()
nums = [3, 4, 7, 6]
for i in itertools.permutations(nums, 4):
    if i[-1] % 2 == 0:
        for j in i:
            print(j, end="")
        print()

lst = [i for i in range(3)]
next_permutation(list(lst))

johnson_trotter(list(lst), len(lst))

words = []
with open("russian.txt", "rb") as f:
    for line in f.readlines():
        words.append(line.decode("cp1251")[:-2])

lst = "толпа"
for i in range(1, len(lst) + 1):
    for j in itertools.combinations_with_replacement(lst, i):
        word = "".join(j)
        if word in words:
            print(word)

lst = "топот"
for i in range(1, len(lst) + 1):
    for j in itertools.combinations_with_replacement(lst, i):
        word = "".join(j)
        if word in words:
            print(word)
