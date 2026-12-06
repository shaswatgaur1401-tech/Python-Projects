" Write a program to find out whether a given post is talking about “Harry/harry” or not."

post = input("Enter the post: ")

if ("Harry".lower() in post.lower()):            # due to .lower() method, it will check for both "Harry" and "harry" in the post
    print("The post is talking about harry.")
else:
    print("The post is not talking about harry.")
