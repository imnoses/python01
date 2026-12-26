class Plant:
    name: str
    height: float
    age_d: int
    growth_rate: float

    def show(self) -> None:
        print(f"{self.name}: {round(self.height, 2)}cm, {self.age_d} days old")

    def grow(self) -> None:
        self.height += self.growth_rate

    def age(self) -> None:
        self.age_d += 1


def main() -> None:
    old_height: float = 25.0
    plant = Plant()
    plant.name = "Rose"
    plant.height = old_height
    plant.age_d = 30
    plant.growth_rate = 0.8

    print("=== Garden Plant Growth ===")
    plant.show()
    for day in range(1, 8):
        print(f"=== Day {day} ===")
        plant.grow()
        plant.age()
        plant.show()

    print(f"Growth this week: {round(plant.height - old_height, 2)}cm")


if __name__ == "__main__":
    main()
