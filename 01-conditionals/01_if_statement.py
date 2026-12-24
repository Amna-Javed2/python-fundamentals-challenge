# 01 Return "Positive" if a number is greater than zero. Otherwise, return an empty string.
# 02 Return "Negative" if a number is less than zero. Otherwise, return an empty string.
# 03 Return "Eligible" if a person's age is 18 or above. Otherwise, return an empty string.
# 04 Return "Divisible" if a number is divisible by 5. Otherwise, return an empty string.
# 05 Convert a negative number into a positive number without using abs(). Keep other numbers unchanged.
# 06 Apply a 10% discount if the purchase amount is greater than ₹1,000. Return the final amount.
# 07 Given two numbers, replace the first number with the second if the second is greater. Return the updated first number.
# 08 Add 5 grace marks if a student's marks are below 35. Return the updated marks.
# 09 Add ₹50 to the order amount if it is below ₹500. Return the total amount.
# 10 Change the vehicle speed to 80 if it exceeds 80. Otherwise, keep it unchanged.




# Q1: Check Positive Number
def check_positive(n):
    if n > 0:
        return "Positive"
    return ""

# Test all 6 cases
print(repr(check_positive(5)))
print(repr(check_positive(-3)))
print(repr(check_positive(0)))
print(repr(check_positive(1)))
print(repr(check_positive(42)))
print(repr(check_positive(-1)))



# Q2: Check Negative Number
def check_negative(n):
    if n < 0:
        return "Negative"
    return ""

# Test all 6 cases
print(repr(check_negative(-5)))
print(repr(check_negative(4)))
print(repr(check_negative(0)))
print(repr(check_negative(-1)))
print(repr(check_negative(-20)))
print(repr(check_negative(1)))


# Q3: Check Voting Eligibility
def check_eligible(age):
    if age >= 18:
        return "Eligible"
    return ""

# Test all 6 cases
print(repr(check_eligible(18)))
print(repr(check_eligible(17)))
print(repr(check_eligible(25)))
print(repr(check_eligible(0)))
print(repr(check_eligible(60)))
print(repr(check_eligible(19)))



# Q4: Check Divisibility by 5

def is_divisible_by_5(n):
    if n % 5 == 0:
        return "Divisible"
    return ""

print(repr(is_divisible_by_5(10)))
print(repr(is_divisible_by_5(7)))
print(repr(is_divisible_by_5(0)))
print(repr(is_divisible_by_5(-15)))
print(repr(is_divisible_by_5(5)))
print(repr(is_divisible_by_5(-3)))



# Q5: Convert Negative to Positive

def to_positive(n):
    if n < 0:
        return n * -1  # both ways are correct, -n  or  n * -1 
    return n

print(repr(to_positive(-8)))
print(repr(to_positive(6)))
print(repr(to_positive(0)))
print(repr(to_positive(-1)))
print(repr(to_positive(100)))
print(repr(to_positive(-42)))



# Q6: Apply Shopping Discount (10% if > 1000)

def apply_discount(amount):
    if amount > 1000:
        return amount - (amount * 0.10)   # another way,  amount * 0.9
    return amount

print(repr(apply_discount(1500)))
print(repr(apply_discount(1000)))
print(repr(apply_discount(800)))
print(repr(apply_discount(1001)))
print(repr(apply_discount(0)))
print(repr(apply_discount(2000)))
print(repr(apply_discount(999)))
    
    
# Q7: Update Maximum Value
def find_max(a, b):
    if b > a:
        a = b
    return a


print(find_max(3,8))
print(find_max(9,4))
print(find_max(5,5))
print(find_max(-7,-2))
print(find_max(0,-1))
print(find_max(-3,0))


# Q8: Add Passing Grace Marks (+5 if < 35)
def grace_marks(marks):
    if marks < 35:
        marks += 5
    return marks

print(grace_marks(30))
print(grace_marks(34))
print(grace_marks(35))
print(grace_marks(50))
print(grace_marks(0))
print(grace_marks(20))


# Q9: Apply Delivery Charge (+50 if < 500)
def apply_charge(amount):
    if amount < 500:
        amount += 50
    return amount

print(apply_charge(200))
print(apply_charge(499))
print(apply_charge(500))
print(apply_charge(700))
print(apply_charge(0))
print(apply_charge(50))


# Q10: Limit Maximum Speed (cap at 80)
def limit_speed(speed):
    if speed > 80:
        speed = 80
    return speed


print(limit_speed(100))
print(limit_speed(80))
print(limit_speed(60))
print(limit_speed(0))
print(limit_speed(81))
print(limit_speed(79))