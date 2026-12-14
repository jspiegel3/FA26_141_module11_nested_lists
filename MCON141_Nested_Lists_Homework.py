# MCON 141 — Nested Lists Homework
# Estimated time: 90–120 minutes. Choose either the .py or .ipynb version, not both. Use Pyzo or IDLE for debugging. Predict before running when requested. Write your own code and explanations. Include your tests and explanations.
# Name:

# %%
# 1. Secret message (15 min)
# Construct FISH, STAR, CHAIR, EARTH and one original word of at least four letters using indexing and concatenation. Store each word and assert its expected value.
# Prediction / explanation (where requested):
#
letters = [["F", "I", "S"], ["H", "C", "A"], ["R", "T", "E"]]

# Add your code and tests here.

# %%
# 2. Repair the garden (10 min)
# T = tulip, S = sunflower, R = rock. Change individual cells to obtain the target below. Do not replace entire rows or the board. Assert equality with target.
# Prediction / explanation (where requested):
#
garden = [["T", "R", "T"], ["R", "S", "S"], ["T", "S", "R"]]
target = [["T", "T", "T"], ["S", "S", "S"], ["T", "S", "T"]]

# Add your code and tests here.

# %%
# 3. Classroom temperatures (25 min)
# Implement each function using nested loops. Return the number of readings, the number at least 70, and the highest reading (assume at least one reading), respectively. Test each with at least two datasets, including a different board size.
# Prediction / explanation (where requested):
#
temperatures = [[68, 72, 71], [65, 69, 73], [70, 74, 67]]

def total_readings(temperatures):
    pass

def count_warm(temperatures):
    pass

def highest_temperature(temperatures):
    pass

# Add your code and tests here.

# %%
# 4. Theater seating (20 min)
# A = available, R = reserved. Implement both functions using loops. Assume row is valid. Test each function with at least two cases.
# Prediction / explanation (where requested):
#
seats = [["A", "A", "R", "A"], ["R", "A", "R", "A"], ["A", "A", "A", "R"]]

def count_available(seats):
    pass

def available_in_row(seats, row):
    pass

# Add your code and tests here.

# %%
# 5. Debug shared rows (15 min)
# Predict output before running. Use id() or is to investigate. Explain why rows change together. Then create a new board using a loop with independent rows. Modify one cell and use assertions to verify that the other rows remain unchanged.
# Prediction / explanation (where requested):
#
board = [["."] * 3] * 3
board[0][2] = "X"
print(board)

# Add your code and tests here.

# %%
# 6. Protect the original (20 min)
# Predict both lists before running. Explain why copy() does not protect the inner rows. Use is to compare outer lists and rows. Reset the original data, then use deepcopy to create an independent copy. Modify the copy and assert that both lists have their intended values. Explain why a shallow copy of a flat list of integers is sufficient for element replacement.
# Prediction / explanation (where requested):
#
from copy import deepcopy
original = [[10, 20], [30, 40]]
duplicate = original.copy()
duplicate[0][1] = 100
print(original)
print(duplicate)

# Add your code and tests here.

# Report actual completion time and the most challenging concept.
# Response:
