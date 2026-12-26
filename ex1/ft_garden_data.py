class Plant:
    name: str
    height: int
    age: int

    def show(self) -> None:
        print(f"{self.name}: {self.height}cm, {self.age} days old")


def main() -> None:
    plant_a = Plant()
    plant_a.name = "Rose"
    plant_a.height = 25
    plant_a.age = 30

    plant_b = Plant()
    plant_b.name = "Sunflower"
    plant_b.height = 80
    plant_b.age = 45

    plant_c = Plant()
    plant_c.name = "Cactus"
    plant_c.height = 15
    plant_c.age = 120

    print("=== Garden Plant Registery ===")
    plant_a.show()
    plant_b.show()
    plant_c.show()


if __name__ == "__main__":
    main()
