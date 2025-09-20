greeting = "Hello, World!"
print(greeting)

greeting=10
print(greeting)


a=10.5
b=20
print(a,b)
print(type(a))

print(a//b)
print(a/b)
print(a%b)
print(a*b)

a=int(a)
print(a)

print(type(a))

print(type(b))

print(complex(2,3))



x=5
y=2

print(x//y)

is_valid=True

print(type(is_valid))
print(is_valid)


numbers=[1,2,3,4,5,5]
print(type(numbers))
print(numbers)

print(numbers)

print(type(numbers))

number1=(1,2,3,4,5,5)

print(type(number1))



number2={1,2,3,4,5,5}



number3={1,2,3,4,5,5}

number_3y = numbers + list(number2) 
print(number_3y)

number4=number1+tuple(number2)
print(number4)

number5=list(number2)+list(number3)
print(number5)


ex= 1 in number1
print(ex)


count=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15]

print(len(count))

print(count[0])
print(count[2:7])
print(count[2:12:7])
print(count[3:4:5])


massage=["hello" for i in range(1,21)]
massage=[i for i in count]

print(massage)




a=31
b=20

is_number=(a==b)

is_grater=(a>=b)

if is_number:
    print("a is equal to b")
    pass
else:
     print("a is not equal to b")

     if is_grater:
         print("a is greater than b")         
     elif is_grater:
            print("a is less than b")

     else:
        print("a is not greater than b")

        print("Numbers are equal" if is_number else "Numbers are not equal" if is_grater else "a is less than b")

name_List=["Alice", "Bob", "Charlie", "David", "Eve"]

for name in name_List:
    print(name)


    sicence_mark=[85, 90, 78, 92, 88]





   
    


# students=[
#   [1, "Alice", 85],
#   [2, "Bob", 90],
#   [3, "Charlie", 78],
#   [4, "David", 92],
#   [5, "Eve", 88]
# ]

# for i in students:

#     if i[y] > 80:
#         print(i)
   
#     else:
#         print("No student found with marks greater than 80")


#         print([i for i in students if i[2] > 80])

    
print((10**0.5)*2)
perfect_squares = [i**2 for i in range(1, 11)]
print(perfect_squares)

all_even_numbers=[i for i in range(1,21)if i%2==0]

print(all_even_numbers)


student={
    'name': 'Alice',
    'age': 20,
    'marks': 85
}

print(type(student) )
print(student['name']if "name" in student else "Not found")

for key in student:
    print(key, student[key])




