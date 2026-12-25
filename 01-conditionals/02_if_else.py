# Q1: Check Even or Odd
def check_even_or_odd(n):
    if n % 2 == 0:
        result = "Even"
    else:
        result = "Odd"
    return result

# Test all 6 cases
print(check_even_or_odd(4))
print(check_even_or_odd(7))
print(check_even_or_odd(0))
print(check_even_or_odd(-6))
print(check_even_or_odd(-3))
print(check_even_or_odd(1))


# Q2: Check Pass or Fail
def check_pass_or_fail(marks):
    if marks >= 35:
        result = "Pass"
    else:
        result = "Fail"
    return result

# Test all 6 cases
print(check_pass_or_fail(50))
print(check_pass_or_fail(20))
print(check_pass_or_fail(35))
print(check_pass_or_fail(34))
print(check_pass_or_fail(0))
print(check_pass_or_fail(100))


# Q3: Find Greater of Two Numbers
def find_greater(a, b):
    if b > a:
        result = b
    else:
        result = a
    return result

# Test all 6 cases
print(find_greater(8, 3))
print(find_greater(2, 9))
print(find_greater(5, 5))
print(find_greater(-4, -7))
print(find_greater(-2, 0))
print(find_greater(0, 0))


# Q4: Find Smaller
def find_smaller(a, b):
    if a < b:
        result = a
    else:
        result = b
    return result

# Test all 6 cases
print(find_smaller(8, 3))
print(find_smaller(2, 9))
print(find_smaller(5, 5))
print(find_smaller(-4, -7))
print(find_smaller(-2, 0))
print(find_smaller(0, 0))


# Q5: Check Equal Numbers
def are_equal(a, b):
    if a == b:
        result = "Equal"
    else:
        result = "Different"
    return result

# Test all 6 cases
print(are_equal(5, 5))
print(are_equal(2, 3))
print(are_equal(0, 0))
print(are_equal(-4, -4))
print(are_equal(-4, 4))
print(are_equal(0, 1))


# Q6: Check Vowel or Consonant
def check_vowel_or_consonant(letter):
    if letter in ("a", "e", "i", "o", "u", "A", "E", "I", "O", "U"):
        result = "Vowel"
    else:
        result = "Consonant"
    return result

# Test all 6 cases
print(check_vowel_or_consonant('a'))
print(check_vowel_or_consonant('b'))
print(check_vowel_or_consonant('E'))
print(check_vowel_or_consonant('Z'))
print(check_vowel_or_consonant('u'))
print(check_vowel_or_consonant('y'))


# Q7: Check Uppercase or Lowercase
def case_check(letter):
    if "A" <= letter <= "Z":
        result = "Uppercase"
    else:
        result = "Lowercase"
    return result

# Test all 6 cases
print(case_check('A'))
print(case_check('z'))
print(case_check('Z'))
print(case_check('a'))
print(case_check('M'))
print(case_check('m'))


# Q8: Check Divisibility by Both Numbers
def div_by_3_and_5(n):
    if n % 3 == 0 and n % 5 == 0:
        result = True
    else:
        result = False
    return result

# Test all 6 cases
print(div_by_3_and_5(15))
print(div_by_3_and_5(9))
print(div_by_3_and_5(10))
print(div_by_3_and_5(7))
print(div_by_3_and_5(0))
print(div_by_3_and_5(-30))


# Q9: Check Sufficient Balance
def can_withdraw(balance, amount):
    if amount <= balance:
        result = True
    else:
        result = False
    return result

# Test all 6 cases
print(can_withdraw(1000, 500))
print(can_withdraw(200, 500))
print(can_withdraw(100, 100))
print(can_withdraw(0, 1))
print(can_withdraw(1, 1))
print(can_withdraw(500, 501))


# Q10: Check Leap Year
def is_leap_year(year):
    if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
        result = True
    else:
        result = False
    return result

# Test all 6 cases
print(is_leap_year(2024))
print(is_leap_year(2023))
print(is_leap_year(1900))
print(is_leap_year(2000))
print(is_leap_year(4))
print(is_leap_year(1))