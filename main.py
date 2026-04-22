class User:
    def __init__(self, id, name):
        self.id = id
        self.name = name
        self.ratings = {}

    def add_rating(self, item_id, rating):
        self.ratings[item_id] = rating

class Item:
    def __init__(self, id, name):
        self.id = id
        self.name = name
        self.ratings = {}

    def add_rating(self, user_id, rating):
        self.ratings[user_id] = rating

class RecommendationSystem:
    def __init__(self):
        self.users = {}
        self.items = {}

    def add_user(self, user_id, name):
        self.users[user_id] = User(user_id, name)

    def add_item(self, item_id, name):
        self.items[item_id] = Item(item_id, name)

    def add_rating(self, user_id, item_id, rating):
        if user_id in self.users and item_id in self.items:
            self.users[user_id].add_rating(item_id, rating)
            self.items[item_id].add_rating(user_id, rating)

    def get_recommendations(self, user_id):
        if user_id in self.users:
            user = self.users[user_id]
            recommendations = []
            for item_id in self.items:
                if item_id not in user.ratings:
                    rating = self.calculate_rating(user_id, item_id)
                    recommendations.append((item_id, rating))
            return sorted(recommendations, key=lambda x: x[1], reverse=True)
        return []

    def calculate_rating(self, user_id, item_id):
        user = self.users[user_id]
        item = self.items[item_id]
        rating = 0
        for other_user_id in item.ratings:
            other_user = self.users[other_user_id]
            if other_user_id != user_id:
                for other_item_id in other_user.ratings:
                    if other_item_id in user.ratings:
                        rating += (other_user.ratings[other_item_id] * item.ratings[other_user_id])
        return rating

system = RecommendationSystem()
system.add_user(1, "User1")
system.add_user(2, "User2")
system.add_item(1, "Item1")
system.add_item(2, "Item2")
system.add_rating(1, 1, 5)
system.add_rating(1, 2, 3)
system.add_rating(2, 1, 4)
system.add_rating(2, 2, 5)
print(system.get_recommendations(1)) 
print(system.get_recommendations(2))