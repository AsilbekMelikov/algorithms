
example = [20, 7, 8, 14, 2,6 , 22, 1]


def quick_sort(array):
    left = []
    right = []
    n = len(array)
    if n <=1:
        return array
    pivot = array[n//2]


    for num in array:
        if pivot > num:
            left.append(num)
        elif pivot < num:
            right.append(num)
    
    return quick_sort(left) + [pivot] + quick_sort(right)

print("quick sort test", quick_sort(example))

def lomuto_partitioning(array, low, high):
    n = len(array)
    pivot = array[high]

    i = j = low

    while j <= high:
        if array[j] <= pivot:
            array[i], array[j] = array[j], array[i]
            i += 1
        j += 1

    return [i-1, array]
n = len(example)

# print("lomuto partitioning", lomuto_partitioning(example, 0, n-1))

def partition(arr, low, high):

    # Choose the pivot
    pivot = arr[high]

    # Index of smaller element and indicates
    # the right position of pivot found so far
    i = low - 1

    # Traverse arr[low..high] and move all smaller
    # elements to the left side. Elements from low to
    # i are smaller after every iteration
    for j in range(low, high):
        if arr[j] < pivot:
            i += 1
            swap(arr, i, j)

    # Move pivot after smaller elements and
    # return its position
    swap(arr, i + 1, high)
    return [i+1, arr]

def swap(arr, i, j):
    arr[i], arr[j] = arr[j], arr[i]

print("new partition", partition(example, 0, n -1))

def quick_sort_with_partitioning(array, low, high):
    if low < high:
        # i, partitioning =partition(array, low, high)
        i, partitioning = lomuto_partitioning(array, low, high)
        print('i', i)
        print("parti", partitioning)
        quick_sort_with_partitioning(array, low, i-1)
        quick_sort_with_partitioning(array, i+1, high)

n = len(example)
print("quick sorting with partitioning", quick_sort_with_partitioning(example, 0, n-1))
print('example', example)

