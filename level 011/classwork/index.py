# ## 🟡 TASK 06 — SMART MULTIPLICATION TABLE
# **⭐⭐⭐ Difficulty: 3/5 | 🟡 MEDIUM**

# 📌 **Your Mission:**

# Create a multiplication table generator that also checks whether each result is divisible by 3.

# **📋 Requirements:**
# - 🔢 Ask the user to enter a positive integer.
# - 🔁 Use a `for` loop to multiply the number by 1 through 10.
# - 🧮 Calculate each multiplication result.
# - ✅ If the result is divisible by 3, print `Divisible by 3`.
# - ❌ Otherwise, print `Not divisible by 3`.
# - 📊 At the end, display how many results were divisible by 3.

# **💻 Example:**
# ```text
# Enter a number: 2

# 2 x 1 = 2   | Not divisible by 3
# 2 x 2 = 4   | Not divisible by 3
# 2 x 3 = 6   | Divisible by 3
# 2 x 4 = 8   | Not divisible by 3
# 2 x 5 = 10  | Not divisible by 3
# 2 x 6 = 12  | Divisible by 3
# 2 x 7 = 14  | Not divisible by 3
# 2 x 8 = 16  | Not divisible by 3
# 2 x 9 = 18  | Divisible by 3
# 2 x 10 = 20 | Not divisible by 3

# Total divisible by 3: 3
# ```

# 🛠️ **Concepts:** `input()`, `int()`, `for`, `if / else`, `%`, counters



# ? | TASK 6

number = int(input('enter a positive integer: '))
for i in range(1,10+1):print(f'{number} x {i} = {result})