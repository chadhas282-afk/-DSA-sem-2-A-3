import time
import random
import sys

sys.setrecursionlimit(20000)

def insertion_sort(arr):

    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and key < arr[j]:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr

def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    
    return merge(left, right)

def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result

def quick_sort(arr, low, high):
    if low < high:
        pi = partition(arr, low, high)
        quick_sort(arr, low, pi - 1)
        quick_sort(arr, pi + 1, high)

def partition(arr, low, high):
    pivot = arr[high]
    i = low - 1
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1

def measure_time(sort_func, arr, is_quick_sort=False):
    data_copy = arr.copy()
    start_time = time.perf_counter()
    
    if is_quick_sort:
        sort_func(data_copy, 0, len(data_copy) - 1)
    else:
        sort_func(data_copy)
        
    end_time = time.perf_counter()
    return (end_time - start_time) * 1000

def generate_datasets(size):
    random.seed(42)
    random_list = [random.randint(1, 100000) for _ in range(size)]
    sorted_list = sorted(random_list)
    reverse_sorted_list = sorted_list[::-1]
    return random_list, sorted_list, reverse_sorted_list

def run_experiments():
    sizes = [1000, 5000, 10000]
    types = ["Random", "Sorted", "Reverse-Sorted"]
    results = []

    print("-" * 65)
    print(f"{'Dataset Type':<15} | {'Size':<8} | {'Insertion (ms)':<15} | {'Merge (ms)':<12} | {'Quick (ms)':<10}")
    print("-" * 65)

    for size in sizes:
        datasets = generate_datasets(size)
        for i, data in enumerate(datasets):
            t_insertion = measure_time(insertion_sort, data)
            t_merge = measure_time(merge_sort, data)
            
            try:
                t_quick = measure_time(quick_sort, data, is_quick_sort=True)
            except RecursionError:
                t_quick = float('inf')

            row = [types[i], size, t_insertion, t_merge, t_quick]
            results.append(row)
            
            quick_str = f"{t_quick:>10.2f}" if t_quick != float('inf') else "Limit Exceeded"
            print(f"{types[i]:<15} | {size:<8} | {t_insertion:>14.2f} | {t_merge:>10.2f} | {quick_str}")

    return results

if __name__ == "__main__":
    test_arr = [5, 2, 9, 1, 5, 6]
    expected = [1, 2, 5, 5, 6, 9]
    print(f"Correctness Check: Input {test_arr}")
    print(f"Insertion Sort: {insertion_sort(test_arr.copy()) == expected}")
    print(f"Merge Sort: {merge_sort(test_arr.copy()) == expected}")
    
    qs_test = test_arr.copy()
    quick_sort(qs_test, 0, len(qs_test) - 1)
    print(f"Quick Sort: {qs_test == expected}")
    print("-" * 65)
    
    run_experiments()