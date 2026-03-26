import time
import random
import matplotlib.pyplot as plt


def bubble_sort(arr): # Сортировка пузырьком
    arr = arr.copy()
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr

def selection_sort(arr): # Сортировка выбором
    arr = arr.copy()
    n = len(arr)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr

def insertion_sort(arr): # Сортировка вставками
    arr = arr.copy()
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr

# Примеры работы
example_1 = [5, 3, 8, 1, 2]
example_2 = [64, 25, 12, 22, 11]
example_3 = [9, 1, 15, 28, 6]

print("Bubble sort:")
print("Вход:", example_1)
print("Выход:", bubble_sort(example_1))

print("\nSelection sort:")
print("Вход:", example_2)
print("Выход:", selection_sort(example_2))

print("\nInsertion sort:")
print("Вход:", example_3)
print("Выход:", insertion_sort(example_3))


# Сравнение времени выполнения
sizes = [100, 500, 1000, 2000, 5000]
times = {
    'Пузырьком': [],
    'Выбором': [],
    'Вставками': []
}

for size in sizes:
    test_list = [random.randint(0, 10000) for _ in range(size)]

    arr1 = test_list.copy()
    start = time.perf_counter()
    bubble_sort(arr1)
    times['Пузырьком'].append(time.perf_counter() - start)

    arr2 = test_list.copy()
    start = time.perf_counter()
    selection_sort(arr2)
    times['Выбором'].append(time.perf_counter() - start)

    arr3 = test_list.copy()
    start = time.perf_counter()
    insertion_sort(arr3)
    times['Вставками'].append(time.perf_counter() - start)
    
print("\nРазмер | Пузырьком, (с) | Выбором, (с) | Вставками (с)")
for i, size in enumerate(sizes):
    print(f"{size:5} | {times['Пузырьком'][i]:.6f} | {times['Выбором'][i]:.6f} | {times['Вставками'][i]:.6f}")

# График
plt.figure(figsize=(10, 6))
for algo, t in times.items():
    plt.plot(sizes, t, marker='o', label=algo)

plt.xlabel('Размер списка')
plt.ylabel('Время выполнения, сек')
plt.title('Сравнение сортировок: пузырёк, выбором, вставками')
plt.legend()
plt.grid(True)
plt.savefig('sorting_comparison.png', dpi=300, bbox_inches='tight')
plt.show()