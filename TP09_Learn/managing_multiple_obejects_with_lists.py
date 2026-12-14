'''
    A class can store multiple objects in a list.
    This is useful when an application needs to manage multiiple users, products, students, employees or posts
'''

class User:
    def __init__(self, username, email):
        self.username = username 
        self.email = email

class SocialMedia:
    def __init__(self):
        self.users = []

    def add_user(self, user):
        self.users.append(user)

    def list_users(self):
        for user in self.users:
            print(user.username, user.email)

u1 = User("Visal", "visal@example.com")
u2 = User("Dara", "dara@example.com")

social_media = SocialMedia()

social_media.add_user(u1)
social_media.add_user(u2)

social_media.list_users()