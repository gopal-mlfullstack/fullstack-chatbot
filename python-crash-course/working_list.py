# Slicing
players = ["Haaland", "Cherki", "Rodri", "Beranado", "Doku", "Semeneyo", "Rubin", "Kusanov"]
print("Our Top 3 players: ", players[:3])
print("Our fastest player: ", players[-1])

# copying
my_foods  = ["Nun", "Chana-Masla", "Roti", "Tadka", "Dhal", "Rice"]
friends_foods = my_foods[:]

my_foods.append("Bhaja Misti")
friends_foods.append("Chicken")

print("My foods are: ", my_foods)
print("Friends foods are: ", friends_foods)
