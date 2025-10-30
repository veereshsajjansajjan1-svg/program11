def count_even(numbers):
    return sum(1 for num in numbers if num % 2 == 0)

if __name__ == "__main__":
    sample_list = [1, 2, 3, 4, 5, 6]
    print("Number of even numbers:", count_even(sample_list)
          

def is_prime(n):
    if n < 2:
    return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
      return False
    return True

def count_primes(numbers):
    return sum(1 for num in numbers if is_prime(num))

