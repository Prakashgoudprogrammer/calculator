#terminal
'''arr=[1,3,4,2,6]
arr.reverse()
print("after reverse:",arr)'''

#searching 
'''arr=[22,31,2,5,1,9]
key=1
for i in range(len(arr)):
    if arr[i]==key:
        print("found key at index:",i)
        break'''

# 2d array
'''arr=[
[1,2,3],
[5,6,7],
[6,4,3]
]
for row in arr:
    print(row)'''

#two sum prb
'''arr=[1,3,5,3]
key=6
for i in range(len(arr)):
    for j in range(i+1,len(arr)):
        if arr[i]+arr[j]==key:
            print(i,j)'''
# buy and sell stock
'''prices = [7,1,5,3,6,4]

buy = prices[0]
profit = 0

for price in prices:
    if price < buy:
        buy = price

    if price - buy > profit:
        profit = price - buy

print("Maximum Profit =", profit)'''

#duplicate
'''arr=[1,2,3,4]
if len(arr)!=len(set(arr)):
    print("true")
else:
    print("false")   '''   

#program
nums=[0,1,2,0,22]
for i in nums:
    if i==0:
        nums.remove(0)
        nums.append(0)
        print(nums)

     