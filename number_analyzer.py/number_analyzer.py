def get_even_numbers(nums):
    even = []
    for n in nums:
        if n % 2 == 0:
            even.append(n)
    return even

def get_odd_numbers(nums):
    odd = []
    for n in nums:
        if n % 2 != 0:
            odd.append(n)
    return odd

def count_even(nums):
    count = 0
    for n in nums:
        if n % 2 == 0:
            count += 1
    return count

def sum_of_odds(nums):
    total = 0
    for n in nums:
        if n % 2 != 0:
            total += n
    return total

def find_max(nums):
    max_num = nums[0]
    for n in nums:
        if n > max_num:
            max_num = n
    return max_num

 
numbers = [3, 8, 5, 12, 7, 10, 4]

print("Even numbers:", get_even_numbers(numbers))
print("Odd numbers:", get_odd_numbers(numbers))
print("Count of even numbers:", count_even(numbers))
print("Sum of odd numbers:", sum_of_odds(numbers))
print("Largest number:", find_max(numbers))
}
