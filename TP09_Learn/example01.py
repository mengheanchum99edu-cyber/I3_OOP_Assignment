
class User:
    def __init__(self, username, email):
        self.username = username
        self.email = email
        self.posts = []

    def create_post(self, content):
        post = Post(self, content)
        self.posts.append(post)
        return post


class Post:
    def __init__(self, author, content):
        self.author = author
        self.content = content
        self.likes = 0

    def like(self):
        self.likes += 1

    def display(self):
        return (
            f"Author: {self.author.username}\n"
            f"Content: {self.content}\n"
            f"Likes: {self.likes}"
        )


class SocialMedia:
    def __init__(self):
        self.users = []

    def add_user(self, user):
        self.users.append(user)

    def list_users(self):
        for user in self.users:
            print(user.username, user.email)


# Create users
u1 = User("Visal", "visal@example.com")
u2 = User("Dara", "dara@example.com")

# Create social media platform
sm = SocialMedia()

sm.add_user(u1)
sm.add_user(u2)

# Create posts
p1 = u1.create_post("Football English Premier League")
p2 = u2.create_post("Learning Python OOP")

# Like posts
p1.like()
p2.like()
p2.like()

# Display information
sm.list_users()

print("\nPost 1:")
print(p1.display())

print("\nPost 2:")
print(p2.display())
'''
- A SocialMedia object manages multiple users
- Eahc User object can create multiple posts
- Each post object store its author , content, and likes
- Users and posts interact through method calls
'''