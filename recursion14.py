def subsets(arr,index=0,current=[]):
    if index==len(arr):
        print(current)
        return
    subsets(arr,index+1,current+[arr[index]])
    subsets(arr,index+1,current)
arr=list(map(int,input("enter array elements:").split()))
subsets(arr) 