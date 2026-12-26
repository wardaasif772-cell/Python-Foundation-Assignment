
# Task 1: Quotes

print("Quetta")
print('Quetta')

print("It's a sunny day in Lahore")

print('Our teacher said "Well done"')
# Task 2: Variables and Multiline Strings

city = "Bahawalpur"
print(city)

address = """House 12, Street 5
Model Town
Bahawalpur"""

print(address)

# Task 3: Indexing

word = "Pakistan"


print(word[0])


print(word[3])

print(word[-1])

# Task 4: Loop Through a String

word = "Multan"

for letter in word:
    print(letter)


# Task 5: Length

word1 = "Islamabad"
word2 = "Minar e Pakistan"

print(len(word1))
print(len(word2))


# Task 6: in and not in

sentence = "Python is easy and fun"


print("easy" in sentence)


print("hard" not in sentence)


if "fun" in sentence:
    print("Yes, 'fun' is present.")


if "boring" not in sentence:
    print("No, 'boring' is NOT present.")


# Task 7: Slice a City Name

city = "Faisalabad"

print(city[0:6])

print(city[:3])

print(city[6:])

print(city[-4:-1])

print(city[-1])


# Task 8: Slice a Phone Number

phone = "0300-1234567"

print(phone[:4])

print(phone[5:])

print(phone[-3:])

# Task 9: upper(), lower() and strip()

s = " welcome to python class "

print(s.strip())

print(s.strip().upper())

print("PYTHON IS FUN".lower())

# Task 10: replace()

line = "I live in Lahore"

print(line.replace("Lahore", "Karachi"))

print(line)

# Task 11: split()


names = "Ali,Sara,Hamza"
print(names.split(","))

cities = "Lahore-Multan-Quetta"
print(cities.split("-"))

# Task 12: Join Strings with +

first = "Ayesha"
last = "Khan"

print(first + last)

print(first + " " + last)

print("Welcome, " + first + " " + last + "!")

# Task 13: Fix the Error

age = 20


print(f"Ayesha is {age} years old.")

# Task 14: Shop Bill with f-strings

price = 250
qty = 3

print(f"Price: {price:.2f} PKR")


print(f"Total for {qty} items: {price * qty} PKR")

# Task 15: Five Escape Characters

print("She said \"Pakistan Zindabad\"")

print('It\'s a holiday today')
print("C:\\Users\\Ali")

print("Lahore\nKarachi")

print("Name:\tSara")

# Task 16: title() and capitalize()


print("minar e pakistan".title())

print("quetta".capitalize())

print("ISLAMABAD".lower().capitalize())

# Task 17: count() and find()

text = "banana bread"

print(text.count("a"))

print(text.find("bread"))

print(text.find("cake"))


# Task 18: String Checking Methods

# 1. Check if Bahawalpur starts with Baha
print("Bahawalpur".startswith("Baha"))

# 2. Check if Bahawalpur ends with pur
print("Bahawalpur".endswith("pur"))

# 3. Check if 2026 contains only digits
print("2026".isdigit())

# 4. Check if 20 26 contains only digits
print("20 26".isdigit())

# Spaces are not digits, so the answer is False.

# 5. Check if Lahore contains only letters
print("Lahore".isalpha())

# 6. Check if Lahore2026 contains only letters
print("Lahore2026".isalpha())


# Task 19: join()

# 1. Join cities with a dash
cities = ["Lahore", "Multan", "Quetta"]
print("-".join(cities))

# 2. Join words with a space
words = ["Pakistan", "Zindabad"]
print(" ".join(words))


# Task 20: Bonus Challenge - Clean an Email Address

email = " Hamza.Ali@Gmail.com "

# 1. Remove extra spaces and convert to lowercase
clean = email.strip().lower()
print(clean)

# 2. Check if @ is present
print("@" in clean)

# 3. Check if email ends with .com
print(clean.endswith(".com"))

# 4. Find the index of @
at = clean.find("@")
print(at)

# 5. Get username using slicing
username = clean[:at]

# 6. Print username using f-string
print(f"Username: {username}")











