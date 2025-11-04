def brute_force_otp(real_otp):
    for i in range(10000):
        guess = f"{i:04d}"
        if guess == real_otp:
            print(f"OTP Found: {guess}")
            return
    print("OTP not found.")

# Example:
real_otp = "4729"
brute_force_otp(real_otp)