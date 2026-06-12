def convert_to_base_10(input_base, digits):
    exponent = len(digits) - 1
    iterator = 0
    sum = 0
    while exponent != -1:
        sum += (digits[iterator] * (input_base ** exponent))
        exponent -= 1
        iterator += 1
    return sum 

def rebase(input_base, digits, output_base):
    ##Converting to decimal if needed
    if input_base == 10:
        base_ten_digit = int("".join(map(str, digits)))
    else:
        base_ten_digit = convert_to_base_10(input_base, digits)

    ## Error detection
    if input_base < 2:
        raise ValueError("input base must be >= 2")
    if base_ten_digit < 0 or any(i < 0 for i in digits) or any(i >= input_base for i in digits):
        raise ValueError("all digits must satisfy 0 <= d < input base")
    if output_base < 2:
        raise ValueError("output base must be >= 2")
    if digits == [] or all(i == 0 for i in digits):
        return [0]
    
    ##Calculating output_base result
    quotient = base_ten_digit
    remainder = 0
    stack = []
    while int(quotient) != 0:
        remainder = int(quotient) % output_base
        quotient = quotient / output_base
        stack.append(remainder)
    reverse_stack = stack[::-1]
    return reverse_stack

print(rebase(10, [2,5,0,8], 178.5))