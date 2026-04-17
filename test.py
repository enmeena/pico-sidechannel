import subprocess
import time
import string

PIN_LENGTH = 4   # try 4, increase if needed
DIGITS = "0123456789"

def measure_time(pin):
    start = time.time()
    subprocess.run(["./pin_checker"], input=pin.encode(), stdout=subprocess.DEVNULL)
    return time.time() - start

def find_pin():
    pin = ""

    for i in range(PIN_LENGTH):
        timings = {}

        for d in DIGITS:
            test_pin = pin + d + "0" * (PIN_LENGTH - len(pin) - 1)

            total_time = 0
            for _ in range(5):  # repeat to reduce noise
                total_time += measure_time(test_pin)

            avg_time = total_time / 5
            timings[d] = avg_time
            print(f"Trying {test_pin} -> {avg_time:.5f}")

        best_digit = max(timings, key=timings.get)
        pin += best_digit
        print(f"[+] Found so far: {pin}")

    return pin

if __name__ == "__main__":
    final_pin = find_pin()
    print(f"\n🎯 PIN FOUND: {final_pin}")
