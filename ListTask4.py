#Create a list of numbers from 1 to 10. Find the sum of the first 5 elements using slicing and a for loop.
numbers=[1,2,3,4,5,6,7,8,9,10]
sum=0
for num in numbers[:5]:
    sum=sum+num
print("Sum=",sum)