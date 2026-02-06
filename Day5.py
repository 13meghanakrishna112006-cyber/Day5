def calc_rectangle(length, width):
    area = length * width
    perimeter = 2 * (length + width)
    return area, perimeter
# Taking user input
length = float(input("Enter length: "))
width = float(input("Enter width: "))
# Function call
area, perimeter = calc_rectangle(length, width)
# Output
print(f"Area: {area}, Perimeter: {perimeter}")


def power(base, exp):
    return base ** exp


def average(numbers_list):
    return sum(numbers_list) / len(numbers_list)
import math_operations

# Calculate 2^10
result_power = math_operations.power(2, 10)

# Calculate average of the list
nums = [10, 20, 30, 40]
result_avg = math_operations.average(nums)

print("2^10 =", result_power)
print("Average =", result_avg)