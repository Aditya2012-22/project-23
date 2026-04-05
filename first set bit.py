def position_of_rightmost_set_bit(n):
    pos = 1
    while n > 0:
        if n & 1:
            return pos
        n = n >> 1
        pos += 1

num = int(input("Enter a number: "))
print("Position:", position_of_rightmost_set_bit(num))