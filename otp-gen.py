import secrets
import string

# পাসওয়ার্ডে কী কী থাকবে (অক্ষর, সংখ্যা ও প্রতীক)
characters = string.ascii_letters + string.digits + string.punctuation

# ১২ অক্ষরের একটি শক্তিশালী ও ইউনিক পাসওয়ার্ড তৈরি
password = ''.join(secrets.choice(characters) for _ in range(12))

print(f"আপনার ওয়ান-টাইম পাসওয়ার্ড: {password}")
