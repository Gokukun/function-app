def greet(name):
    return f"Hello, {name}!"

def add(a, b):
    return a + b

def reverse_text(text):
    return text[::-1]

def square(num):
    return num ** 2

def find_second_largest(numbers):
    try:
        nums = [float(x) for x in numbers.split()]
        unique_nums = sorted(set(nums), reverse=True)
        if len(unique_nums) < 2:
            return "❌ Need at least two unique numbers!"
        return f"Second largest number: {unique_nums[1]}"
    except:
        return "❌ Enter valid numbers separated by spaces."

def rem_char(a, n):
    return a[n+1:]

def divby5(numbers):
    try:
        nums = [int(i.strip()) for i in numbers.split(",")]
        ans = [i for i in nums if i % 5 == 0]
        return f"Numbers divisible by 5: {ans}" if ans else "No numbers divisible by 5."
    except:
        return "❌ Enter valid numbers separated by commas."

def currprevsum(n, m):
    prev = 0
    results = []
    for i in range(n, m):
        results.append(prev + i)
        prev = i
    return "\n".join(str(x) for x in results)

def is_alphanumeric(s):
    x = ord(s)
    return (48 <= x <= 57) or (65 <= x <= 90) or (97 <= x <= 122)

def palindrom(s):
    s = s.lower()
    i, j = 0, len(s) - 1

    while i < j:
        if not is_alphanumeric(s[i]):
            i += 1
        elif not is_alphanumeric(s[j]):
            j -= 1
        elif s[i] == s[j]:
            i += 1
            j -= 1
        else:
            return f"'{s}' is NOT a palindrome"
    return f"'{s}' is a palindrome"

def anagram(s1, s2):
    s1 = s1.replace(" ", "").lower()
    s2 = s2.replace(" ", "").lower()
    return "Anagram" if sorted(s1) == sorted(s2) else "Not Anagram"

def frequency(sent):
    sent = sent.lower().replace(".", "").replace(",", "")
    words = sent.split()
    freq = {}
    for w in words:
        freq[w] = freq.get(w, 0) + 1
    return "\n".join(f"{word}: {count}" for word, count in freq.items())

def primenum(m, n):
    primes = []
    for i in range(m, n + 1):
        if i < 2:
            continue
        for j in range(2, int(i ** 0.5) + 1):
            if i % j == 0:
                break
        else:
            primes.append(i)
    return f"Prime numbers: {primes}"

def vow_con(text):
    text = text.replace(" ", "")
    vowels = sum(1 for c in text if c.lower() in 'aeiou')
    consonants = len(text) - vowels
    return f"Vowels = {vowels}, Consonants = {consonants}"

def is_prime(n):
    if n < 2:
        return f"{n} is NOT a prime number"
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return f"{n} is NOT a prime number"
    return f"{n} IS a prime number"

def leap_year(n):
    return f"{n} is a leap year" if (n % 4 == 0 and (n % 100 != 0 or n % 400 == 0)) else f"{n} is NOT a leap year"

def num_palin(n):
    temp = n
    rev = 0
    while n > 0:
        d = n % 10
        rev = rev * 10 + d
        n //= 10
    return f"{temp} IS palindrome" if temp == rev else f"{temp} is NOT palindrome"

def fact(n):
    if n == 0 or n == 1:
        return 1
    return n * fact(n - 1)

def fibonacci_series(n):
    def fib(k):
        return fib(k-1) + fib(k-2) if k > 1 else k
    return ", ".join(str(fib(i)) for i in range(n))

def multi_table(n, m):
    return "\n".join(f"{n} x {i} = {n * i}" for i in range(1, m + 1))

def sum_nums(n):
    return sum(range(1, n + 1))

def count_digits(a):
    return f"Total digits = {len(str(a))}"



def to_list(s):
    """Convert comma-separated string to list of integers"""
    return [int(i.strip()) for i in s.split(",") if i.strip()]


def armstrong(n: int):
    s = str(n)
    power = len(s)
    total = sum(int(d) ** power for d in s)
    
    return f"{n} is an Armstrong number" if total == n else f"{n} is NOT an Armstrong number"


def bubble_sort(arr: str):
    a = to_list(arr)
    n = len(a)
    for i in range(n):
        for j in range(0, n - i - 1):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
    return a


def selection_sort(arr: str):
    a = to_list(arr)
    n = len(a)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if a[j] < a[min_idx]:
                min_idx = j
        a[i], a[min_idx] = a[min_idx], a[i]
    return a


def insertion_sort(arr: str):
    a = to_list(arr)
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key
    return a


def merge_sort(arr: str):
    a = to_list(arr)
    return merge_sort_recursive(a)

def merge_sort_recursive(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = merge_sort_recursive(arr[:mid])
    right = merge_sort_recursive(arr[mid:])

    return merge(left, right)

def merge(left, right):
    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result


def quick_sort(arr: str):
    a = to_list(arr)
    return quick_sort_recursive(a)

def quick_sort_recursive(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quick_sort_recursive(left) + middle + quick_sort_recursive(right)


def builtin_sort(arr: str):
    a = to_list(arr)
    return sorted(a)

def odd_even(n):
    if n%2==0:
        return f"{n} is even"
    else:
        return f"{n} is odd"

def odd(n, m):
    return [i for i in range(n, m + 1) if i % 2 != 0]

def even(n,m):
    return [i for i in range(n,m+1)if i%2==0]

def linear_search(arr, target):
    arr = [int(x.strip()) for x in arr.split(",")]
    target = int(target)
    for i in range(len(arr)):
        if arr[i] == target:
            return f" {target} Found at index {i}"
    return "Not found"
def binary_search(arr, target):
    arr = sorted([int(x.strip()) for x in arr.split(",")])
    target = int(target)

    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return f" {target} Found at index {mid} (sorted array)"
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    return "Not found"
