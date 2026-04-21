
example = [5, 13, 6, 9, 12, 11, 8]

# Last Element in Partitioning

def partition_last_element(array):
    
    n = len(array)
    pivot = array[n-1]

    temp = [0] * n
    idx = 0


    for i in range(n):
        if pivot >= array[i]:
            temp[idx] = array[i]
            idx += 1

    for i in range(n):
        if pivot < array[i]:
            temp[idx] = array[i]
            idx += 1

    return temp

print(f'Partitioning Array With Last Element 8', partition_last_element(example))
    
# Lomuto Partitioning with Last Element and two Pointers

def lomuto_partitioning(array):
    n = len(array)
    pivot = array[n-1]
    i = j = 0

    while j < n:
        if array[j] <= pivot:
            array[i], array[j] = array[j], array[i]
            i += 1
        j += 1
            
    return [i, array]

print("Lomuto partitioning", lomuto_partitioning(example))


# Hoare's Partition Algorith with First ELement with two pointers

def hoare_partitioning(array):
    n = len(array)
    if n < 1:
        return None
    pivot = array[0]

    j = n - 1

#    for i in range(n):

 #       if array[i] <= pivot:

        












