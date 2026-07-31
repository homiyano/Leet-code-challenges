# convert to string

# def is_palindrome(x):
#     if x < 0 :
#         return False
#     s = str(x)
#     return s == s[::-1]

def is_palindrome(x):
    # negative numbers are never palindrome
    if x < 0 :
        return False

    original = x
    reversed_num = 0
    while x > 0:
        last_digit = x % 10
        x = x // 10
        reversed_num = reversed_num * 10 + last_digit

    return original == reversed_num
