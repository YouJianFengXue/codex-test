def hello():
    print("hi")


def greet_user(name: str = "World") -> None:
    print(f"Hello, {name}!")


if __name__ == "__main__":
    hello()
    greet_user()
