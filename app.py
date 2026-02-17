

# Time Complaxity 


# What does O mean?

# The O in time complexity is from Big-O notation

n = 10
print(n)   # constant time O(1)

for i in range(0,n):
    print("Hello",n)   # Linear time O(n)

for j in range(0 , n):
    for k in range(0,n):
        print("dsa in python",n)   # Quadratic time O(n²)

while (n >= 1):
    print('afzal soomro',n)    # Logaritmic time O(log n)   
    n = n //2


nums = [2, 7, 11, 15]
target = 9

result = None
for i in range(len(nums)):
    for j in range(i+1, len(nums)):
        if nums[i] + nums[j] == target:
            result = [i, j]
            break
    if result:
        break

print(result)



n = 10
#  answer: O(1) constant time
print(n)  


for i in range(n):
    print(i)   # MY answer O(n) Linear time


for i in range(n):
    for j in range(n):
        print(i, j) # my answer O(n²) quadratic time

i = n
while i > 1 :
    print(i)
    i = n // 2 # answer O(log n)




