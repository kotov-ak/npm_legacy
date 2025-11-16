def reorder_range(x):
    """
    Переставляет числа от 0 до x-1, чередуя первую и вторую половину.
    Например: [0,1,2,3,4] -> [0,3,1,4,2]
    """
    lst = list(range(x))
    mid = (x + 1) // 2
    result = []
    for i in range(mid):
        result.append(lst[i])
        if mid + i < x:
            result.append(lst[mid + i])
    return result

print(reorder_range(8))