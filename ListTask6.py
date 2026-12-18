#Create a list of numbers and print the last 4 elements in reverse order using slicing and a for loop.
numbers=[5,10,15,20,25,30,35,40]
#print(numbers[-4:][::-1])
for num in numbers[-4:][::-1]:
    print(num)