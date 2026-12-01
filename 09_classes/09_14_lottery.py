# Timothy Vaculik
# lottery Class
# Difficultly Level: 7/10

from random import choice

pool = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, "A", "E", "I", "O", "U"]
winning_ticket = []

for _ in range(4):
    pulled_item = choice(pool)
    winning_ticket.append(pulled_item)

print(
    f"Any ticket matching these 4 numbers or letters wins a prize: "
    f"{winning_ticket}"
)