"""
Given the array of numbers, identify the logest spike. 
Spike is - Strickly increasing and then strickly decreasing. 

inpArr = [1,2,3,4,5,6,5,4,3,2,1]
result = 11

inpArr = [1,2,3,4]
result = 4
"""

def findLongestSpike(inputArr: list[int]) -> int:
    if len(inpArr)==1:
        return 1
    
    if not inpArr:
        return 0
    
    result = 1
    # 1. Sort the array in ascending order. 
    sortArr = sorted(inpArr)
    
    # find unique elements: 
    uniqele: set[int] = set()
    uniqele = set(sortArr)
    
    # 2. Find the frequency of each element. 
    freqMap: dict[int,int] = {}
    for i in sortArr:
        freqMap[i] = freqMap.get(i,0) + 1
    
    # 3. Find the highest element - anchor.
    anchorHigh = sortArr[len(sortArr)-1]
     
    # 4. Iterate each element, find the one with freq 2 or more and set to left and right of anchor element. 
    for i in uniqele:
        if i != anchorHigh:
            if freqMap.get(i) == 1:
                result+=1
            if freqMap.get(i) >= 2:
                result+=2
        
    return result
    

if __name__ == "__main__":
    n = int(input().strip())
    inpArr = [ int(input().strip()) for _ in range(n)]
    result = findLongestSpike(inputArr=inpArr)
    print(result)