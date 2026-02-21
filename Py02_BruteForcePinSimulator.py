"""
BruteForcePinSimulator

Simulates cracking a 4-digit PIN by trying every possible
combination from 0000 to 9999.

Concepts practiced:
- Loops
- String formatting
- Counters
- Time measurement
- Basic algorithm complexity

⚠ Educational use only.
"""

# --------------------------------------------------
# Import Required Modules
# --------------------------------------------------
import time  # Used to measure how long the brute force takes


# --------------------------------------------------
# Program Introduction
# --------------------------------------------------
print("Welcome to BruteForcePinSimulator")

# Ask user to enter a 4-digit PIN (simulated target)
secret_pin = input("Enter a 4 digit PIN:\n")


# --------------------------------------------------
# Initialize Variables
# --------------------------------------------------
attempts = 0  # Counter to track how many guesses are made

print("\nStarting brute force attack simulation...\n")

# Record start time before brute force begins
start_time = time.time()


# --------------------------------------------------
# Brute Force Loop (0000 → 9999)
# --------------------------------------------------
for number in range(10000):
    
    # Format the current number into a 4-digit string
    # Example: 7 → "0007"
    guess = f"{number:04}"
    
    # Increase attempt counter
    attempts += 1

    # Display current attempt (Note: slows performance)
    print(f"Trying PIN {guess}!")

    # Check if guessed PIN matches the secret PIN
    if guess == secret_pin:
        print("\n✅ PIN cracked!")
        print(f"PIN is: {guess}")
        break  # Stop the loop once PIN is found


# --------------------------------------------------
# End Time & Results
# --------------------------------------------------
end_time = time.time()  # Record time after cracking

# Display total attempts and execution time
print(f"\nTotal attempts: {attempts}")
print(f"Time taken: {end_time - start_time:.6f} seconds")


input("\n Press Enter to exit...")