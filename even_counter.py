def count_even(numbers):
    return sum(1 for num in numbers if num % 2 == 0)

if __name__ == "__main__":
    sample_list = [1, 2, 3, 4, 5, 6]
    print("Number of even numbers:", count_even(sample_list)