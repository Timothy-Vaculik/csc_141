# Timothy Vaculik
# lottery Class
# Difficultly Level: 7/10
from random import choice

pool = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, "A", "E", "I", "O", "U"]
my_ticket = [3, "A", 7, "E"]

drawn_ticket = []
attempts = 0
won = False

while not won:
    drawn_ticket = []
    for _ in range(4):
        drawn_ticket.append(choice(pool))
    attempts += 1

    if drawn_ticket == my_ticket:
        won = True

print(f"Your ticket: {my_ticket}")
print(f"Winning ticket: {drawn_ticket}")
print(f"It took {attempts} pulls to win!")