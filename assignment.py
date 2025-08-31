# ======================
# FUNCTIONS & SCOPE TASKS
# ======================

# 1
def task1_sum_of_two_numbers(a, b):
    return a + b


# 2
def task2_square_number(n):
    return n ** 2


# 3
def task3_greet_user(name):
    print(f"Hello, {name}!")


# 4
def task4_area_of_rectangle(length, width):
    return length * width


# 5
def task5_perimeter_of_square(side):
    return 4 * side


# 6
def task6_celsius_to_fahrenheit(celsius):
    return (celsius * 9/5) + 32


# 7
def task7_find_max(a, b, c):
    return a if a >= b and a >= c else (b if b >= c else c)


# 8
def task8_even_or_odd(n):
    return "Even" if n % 2 == 0 else "Odd"


# 9
def task9_count_vowels(word):
    vowels = "aeiou"
    count = 0
    for ch in word.lower():
        if ch in vowels:
            count += 1
    return count


# 10
def task10_multiply_list(numbers):
    product = 1
    for num in numbers:
        product *= num
    return product


# 11
def task11_reverse_string(text):
    return text[::-1]


# 12
def task12_is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True


# 13
global_var = "I am global"
def task13_scope_demo():
    local_var = "I am local"
    print("Inside function:", local_var)
    print("Accessing global inside function:", global_var)


# 14
def task14_sum_list(numbers):
    total = 0
    for num in numbers:
        total += num
    return total


# 15
def task15_average_of_list(numbers):
    return task14_sum_list(numbers) / len(numbers) if numbers else 0


# 16
def task16_factorial(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result


# 17
def task17_palindrome_check(word):
    return word.lower() == word[::-1].lower()


# 18
def task18_convert_minutes_to_hours(minutes):
    h = minutes // 60
    m = minutes % 60
    return f"{h} hour(s) {m} minute(s)"


# 19
def task19_find_min(numbers):
    smallest = numbers[0]
    for num in numbers:
        if num < smallest:
            smallest = num
    return smallest


# 20
def task20_simple_interest(principal, rate, time):
    return (principal * rate * time) / 100


# 21
def task21_calculator(a, b, operation):
    if operation == "+":
        return a + b
    elif operation == "-":
        return a - b
    elif operation == "*":
        return a * b
    elif operation == "/":
        return a / b if b != 0 else "Error: Division by zero"
    else:
        return "Invalid operation"


# 22
def task22_string_length(text):
    count = 0
    for _ in text:
        count += 1
    return count


# 23
def task23_grade_student(score):
    if 70 <= score <= 100:
        return "A"
    elif 60 <= score < 70:
        return "B"
    elif 50 <= score < 60:
        return "C"
    elif 40 <= score < 50:
        return "D"
    elif 30 <= score < 40:
        return "E"
    else:
        return "F"


# 24
def task24_swap_values(a, b):
    return b, a


# 25
counter = 0
def task25_scope_counter():
    global counter
    counter += 1
    print("Current count:", counter)


# ================================
# ADDITIONAL 25 FUNCTION TASKS
# ================================

# 26
def task26_calculate_bmi(weight, height):
    return round(weight / (height ** 2), 2)


# 27
def task27_discounted_price(price, discount_percent):
    return price - (price * discount_percent / 100)


# 28
def task28_movie_ticket_price(age):
    if age < 12:
        return 500
    elif age < 18:
        return 700
    elif age < 60:
        return 1000
    else:
        return 600


# 29
def task29_shopping_total(prices):
    return task14_sum_list(prices)


# 30
def task30_convert_to_seconds(hours, minutes, seconds):
    return hours * 3600 + minutes * 60 + seconds


# 31
def task31_find_median(numbers):
    numbers = sorted(numbers)
    n = len(numbers)
    mid = n // 2
    if n % 2 == 0:
        return (numbers[mid - 1] + numbers[mid]) / 2
    return numbers[mid]


# 32
def task32_parking_fee(hours):
    if hours <= 2:
        return 200
    else:
        return 200 + (hours - 2) * 100


# 33
def task33_word_count(sentence):
    return len(sentence.split())


# 34
def task34_capitalize_names(names):
    return [name.capitalize() for name in names]


# 35
def task35_student_pass_fail(score):
    return "Pass" if score >= 50 else "Fail"


# 36
def task36_calculate_fine(days_late):
    fine = 0
    if days_late <= 5:
        fine = days_late * 20
    elif days_late <= 10:
        fine = 5 * 20 + (days_late - 5) * 50
    else:
        fine = 5 * 20 + 5 * 50 + (days_late - 10) * 100
    return fine


# 37
def task37_convert_currency(amount, rate):
    return amount * rate


# 38
def task38_gas_station_bill(liters, price_per_liter):
    return liters * price_per_liter


# 39
def task39_is_leap_year(year):
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


# 40
def task40_password_strength(password):
    has_digit = any(ch.isdigit() for ch in password)
    has_upper = any(ch.isupper() for ch in password)
    return "Strong" if len(password) >= 8 and has_digit and has_upper else "Weak"


# 41
def task41_shirt_order(quantity, price_per_shirt, discount_threshold=10, discount_rate=0.1):
    total = quantity * price_per_shirt
    if quantity >= discount_threshold:
        total -= total * discount_rate
    return total


# 42
def task42_find_mode(numbers):
    freq = {}
    for num in numbers:
        freq[num] = freq.get(num, 0) + 1
    return max(freq, key=freq.get)


# 43
def task43_student_average(scores):
    total = sum(scores.values())
    return total / len(scores) if scores else 0


# 44
def task44_calculate_age(current_year, birth_year):
    return current_year - birth_year


# 45
def task45_salary_after_tax(salary, tax_rate=0.15):
    return salary - (salary * tax_rate)


# 46
def task46_water_bill(units):
    if units <= 30:
        return units * 50
    elif units <= 50:
        return 30 * 50 + (units - 30) * 75
    else:
        return 30 * 50 + 20 * 75 + (units - 50) * 100


# 47
def task47_find_longest_word(sentence):
    words = sentence.split()
    return max(words, key=len)


# 48
def task48_banking_withdraw(balance, withdraw_amount):
    return balance - withdraw_amount if withdraw_amount <= balance else "Insufficient funds"


# 49
def task49_calculate_grade_point(score):
    if 70 <= score <= 100:
        return 5
    elif 60 <= score < 70:
        return 4
    elif 50 <= score < 60:
        return 3
    elif 45 <= score < 50:
        return 2
    elif 40 <= score < 45:
        return 1
    else:
        return 0


# 50
def task50_weather_advice(temperature, raining):
    if raining:
        return "Take an umbrella"
    elif temperature > 30:
        return "Wear light clothes"
    elif temperature < 15:
        return "Wear a jacket"
    else:
        return "Weather is fine"

