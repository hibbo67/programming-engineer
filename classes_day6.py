class Engineer:
    def __init__(self, name, skill):
        self.name = name
        self.skill = skill

    def greet(self):
        print(f"Hello, I am {self.name} and I am learning {self.skill}")

ahmed = Engineer("Ahmed", "Python")
ahmed.greet()

future = Engineer("Future Ahmed", "AI")
future.greet()
