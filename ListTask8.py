#Create a list of 10 numbers. Find the sum of alternate elements using slicing and a for loop.
numbers=[1,2,3,4,5,6,7,8,9,10]
print(numbers[1:10:2])
sum=0
for num in numbers[1:10:2]:
    sum=sum+num
print("Sum=",sum)