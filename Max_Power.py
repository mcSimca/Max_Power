def max_power(N: int) -> int:
    if N == 1:
        return 1
    
    result = 1
    while N > 4:
        result *= 3
        N -= 3
    result *= N
    return result

# Пример использования
N = int(input())
print(max_power(N))