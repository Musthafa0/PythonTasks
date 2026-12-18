#Create a list of 10 numbers. Extract the even-indexed elements using slicing and print them using a for loop.
numbers=[10,11,12,13,14,15,16,17,18,19,20]
#print(numbers[0:10:2])
for num in range(len(numbers))[::2]:
    print(num,numbers[num])