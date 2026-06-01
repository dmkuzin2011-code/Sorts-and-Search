def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    arr= quick_sort(left) + middle + quick_sort(right)
    return arr
#O(nlogn)
#O(n) but in internet you can search variant O(logn)