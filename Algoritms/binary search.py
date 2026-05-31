def binar_search(arr,target):
    low=0
    high=len(arr)-1
    while low<=high:
        mid=high+low//2
        guess=arr[mid]
        if target == guess:
            return mid
        if guess>target:
            high=mid-1
        else:
            low=mid+1
    return "This value not in massiv                                                                                                                                          "