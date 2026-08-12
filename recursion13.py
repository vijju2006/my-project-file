def binary_search(arr,low,high,key):
    if low>high:
        return -1
    mid=(low+high)//2
    if arr[mid]==key:
        return mid
    elif arr[mid]<key:
        return binary_search(arr,mid+1,high,key)
    else:
        return binary_search(arr,low,mid-1,key)
n=int(input("enter number of elements:"))
arr=list(map(int,input("enter elements:").split()))
key=int(input("enter key element to search:"))
result=binary_search(arr,0,n-1,key) 
if result!=-1:
    print(f"element {key} found at index {result}")
else:
    print(f"element {key} not found in the array")       