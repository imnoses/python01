class Plant:
    name: str
    height: float
    age_d: int
    growth_rate: float

    def __init__(
        self, name: str, height: float, age_d: int, growth_rate: float
    ) -> None:
        self.name = name
        self.height = height
        self.age_d = age_d
        self.growth_rate = growth_rate

    def show(self) -> None:
        print(f"{self.name}: {round(self.height, 2)}cm, {self.age_d} days old")

    def grow(self) -> None:
        self.height += self.growth_rate

    def age(self) -> None:
        self.age_d += 1


def main() -> None:
    plants = [
        Plant("Rose", 25.0, 30, 0.5),
        Plant("Oak", 200.0, 365, 1.0),
        Plant("Cactus", 5.0, 90, 0.2),
        Plant("Sunflower", 80.0, 45, 0.8),
        Plant("Fern", 15.0, 120, 0.3),
    ]

    print("=== Plant Factory Output ===")
    for plant in plants:
        print("Created: ", end="")
        plant.show()


if __name__ == "__main__":
    main()
