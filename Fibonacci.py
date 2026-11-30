import time

number = 1
fibonacci_1 = 1
fibonacci_2 = 1

start_time = time.perf_counter()
end_time = start_time + 1.0
last_valid_time = start_time

checkpoints = []

while True:
    step_start = time.perf_counter()
    if step_start > start_time + 0.15:
        break
    checkpoints.append((number, fibonacci_1, fibonacci_2))
    next_1 = fibonacci_1 * ((fibonacci_2 << 1) - fibonacci_1)
    next_2 = fibonacci_1 * fibonacci_1 + fibonacci_2 * fibonacci_2
    step_end = time.perf_counter()
    if step_end > start_time + 0.15:
        break
    fibonacci_1, fibonacci_2 = next_1, next_2
    number <<= 1
    last_valid_time = step_end
    if step_end - step_start > 0.002:
        break

for stride_num, stride_1, stride_2 in reversed(checkpoints):
    while time.perf_counter() < end_time:
        fib_prev = fibonacci_2 - fibonacci_1
        next_1 = fibonacci_1 * stride_2 + fib_prev * stride_1
        next_2 = fibonacci_2 * stride_2 + fibonacci_1 * stride_1
        
        now = time.perf_counter()
        if now > end_time:
            break
            
        fibonacci_1, fibonacci_2 = next_1, next_2
        number += stride_num
        last_valid_time = now

while time.perf_counter() < end_time:
    next_1 = fibonacci_2
    next_2 = fibonacci_1 + fibonacci_2
    now = time.perf_counter()
    if now > end_time:
        break
    fibonacci_1, fibonacci_2 = next_1, next_2
    number += 1
    last_valid_time = now

print(f"Last valid step finished at: {last_valid_time - start_time:.6f} seconds")
print(f"The Fibonacci index I got to in 1 second is: {number:,}")
