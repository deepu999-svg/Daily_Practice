lists = [1, 2, 3, 4, 5, 6]

if len(lists) < 2:
    print("List must contain at least two numbers")
else:
    largest = float('-inf')
    second_largest = float('-inf')
    print(largest)
    print(second_largest)

    for number in lists:
        if number > largest:
            second_largest = largest
            largest = number
            print(largest)
            print(second_largest)
        elif number > second_largest:
            second_largest = number
            print(largest)
            print(second_largest)

    product = largest * second_largest
    print("maximum product of two numbers in the list:", product)
