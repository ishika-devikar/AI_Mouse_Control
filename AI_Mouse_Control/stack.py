# cook your dish here
def right_smallest(array):
    n=len(array)
    right=[n]*n
    stack=[]
    for i in range(n-1,-1,-1):
        while stack and array[stack[-1]] >= array[i]:
            stack.pop()
            
        if stack:
            right[i]=(stack[-1])
            
        
        stack.append(i)
    print("right")      
    print(right)
    
    return right
    
def left_smallest(array):
    n=len(array)
    left=[-1]*n    
    
    stack=[]
    for i in range(n):
        while stack and array[stack[-1]] >= array[i]:
            stack.pop()
            
        if stack:
            left[i]=(stack[-1])
        
        stack.append(i)
    return left        
    

def largest(array):
    left = left_smallest(array)
    right = right_smallest(array)
    res=0
    for i in range(len(array)):
        ans = array[i] * (right[i] + left[i])
        width = right[i] - left[i] - 1
        ans = array[i] * width
        res=max(ans,res)
    
    return res
    
    
    
arr=[2,1,5,6,2,3]  
print(largest(arr))