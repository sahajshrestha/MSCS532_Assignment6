import random
import time
from deterministic_selection import deterministic_select
from randomized_selection import randomized_select

def generate_inputs():
    return {
        "random_1000": [random.randint(0, 10000) for _ in range(1000)],
        "sorted_1000": list(range(1000)),
        "reversed_1000": list(range(999, -1, -1)),
        "duplicates_1000": [random.choice([1, 2, 3, 4, 5]) for _ in range(1000)],

        "random_10000": [random.randint(0, 100000) for _ in range(10000)],
        "sorted_10000": list(range(10000)),
        "reversed_10000": list(range(9999, -1, -1)),
        "duplicates_10000": [random.choice([10, 20, 30]) for _ in range(10000)],
    }

def run_test(algorithm, array, k):
    start = time.perf_counter()
    result = algorithm(array.copy(), k)
    end = time.perf_counter()
    return result, end - start

def main():
    test_cases = generate_inputs()
    k_values = {
        "small": 10,
        "middle": lambda n: n // 2,
        "large": lambda n: n - 10,
    }

    for name, arr in test_cases.items():
        n = len(arr)
        print(f"\nTesting input: {name} (size={n})")

        for desc, k_func in k_values.items():
            k = k_func(n) if callable(k_func) else k_func
            print(f"  k = {k} ({desc})")

            d_result, d_time = run_test(deterministic_select, arr, k)
            r_result, r_time = run_test(randomized_select, arr, k)

            assert d_result == r_result, f"Mismatch on {name} for k={k}"
            print(f"    Deterministic: {d_time:.6f} sec, Result: {d_result}")
            print(f"    Randomized:    {r_time:.6f} sec, Result: {r_result}")

if __name__ == "__main__":
    main()
