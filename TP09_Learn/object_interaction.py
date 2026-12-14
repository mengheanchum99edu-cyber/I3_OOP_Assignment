'''
    Object interation occurs when one object uses the attribute or method of another object.
For example, a User object can create a Post object, and SocialMedia object can manage multiple User
objects.
'''

class Post:

    def __init__(self, content):
        self.content = content
        self.like = 0

    def like(self):
        self.like += 1

    def display(self):
        return f"{self.content} | Likes: {self.like}"

class User:
    def __init__(self, username , email):
        self.username = username 
        self.email = email
        self.posts = []

    def create_post(self, content):
        post = Post(content)
        self.posts.append(post)
        return post

    def get_posts(self):
        return self.posts

user = User("Visal", "visal@example.com")

post = user.create_post("Welcome to Python OOPO!")

post.like()
post.like()

print(user.username)
print(post.display())

'''
Explaination
- The User class represent a user
- The Post class represent a post
- A user can create multiple posts
- Each post stores its own content and number of likes 
- The User object stores references to its Post objects
'''