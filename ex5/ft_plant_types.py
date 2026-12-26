class Plant:
    def __init__(
        self, name: str, height: float, age_d: int, growth_rate: float
    ) -> None:
        self._name = name
        if height < 0:
            print(f"{self._name}: Error, height can't be negative")
            print("Height set to 0.0cm")
            self._height = 0.0
        else:
            self._height = height

        if age_d < 0:
            print(f"{self._name}: Error, age can't be negative")
            print("Age set to 0 days")
            self._age_d = 0
        else:
            self._age_d = age_d
        if growth_rate < 0:
            print(f"{self._name}: Error, growth rate can't be negative")
            print("Growth rate set to 0.0")
            self._growth_rate = 0.0
        else:
            self._growth_rate = growth_rate

    def show(self) -> None:
        print(
            f"{self._name}: {round(self._height, 2)}cm, {self._age_d} days old"
        )

    def grow(self) -> None:
        self._height += self._growth_rate

    def age(self) -> None:
        self._age_d += 1

    def set_height(self, height: float) -> None:
        if height < 0:
            print(f"{self._name}: Error, height can't be negative")
            print("Height update rejected")
        else:
            self._height = height
            print(f"Height updated: {self._height}cm")

    def set_age(self, age_d: int) -> None:
        if age_d < 0:
            print(f"{self._name}: Error, age can't be negative")
            print("Age update rejected")
        else:
            self._age_d = age_d
            print(f"Age updated: {self._age_d} days")

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._age_d


class Flower(Plant):
    def __init__(
        self,
        name: str,
        height: float,
        age_d: int,
        growth_rate: float,
        color: str,
    ) -> None:
        super().__init__(name, height, age_d, growth_rate)
        self._color = color

    def bloom(self) -> None:
        print(f"{self._name} is blooming beautifully!")

    def show(self) -> None:
        super().show()
        print(f"Color: {self._color}")


class Tree(Plant):
    def __init__(
        self,
        name: str,
        height: float,
        age_d: int,
        growth_rate: float,
        trunk_diameter: float,
    ) -> None:
        super().__init__(name, height, age_d, growth_rate)
        self._trunk_diameter = trunk_diameter

    def produce_shade(self) -> None:
        print(
            f"Tree {self._name} now produces a shade of "
            f"{self._height}cm long and {self._trunk_diameter}cm wide."
        )

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {self._trunk_diameter}cm")


class Vegetable(Plant):
    def __init__(
        self,
        name: str,
        height: float,
        age_d: int,
        growth_rate: float,
        harvest_season: str,
        nutritional_value: float,
    ) -> None:
        super().__init__(name, height, age_d, growth_rate)
        self._harvest_season = harvest_season
        self._nutritional_value = nutritional_value

    def grow(self) -> None:
        super().grow()
        self._nutritional_value += 0.5

    def age(self) -> None:
        super().age()
        self._nutritional_value += 0.5

    def show(self) -> None:
        super().show()
        print(f"Harvest season: {self._harvest_season}")
        print(f"Nutritional value: {round(self._nutritional_value)}")


def main() -> None:
    print("=== Garden Plant Types ===")

    rose = Flower("Rose", 15.0, 10, 0.5, "red")
    oak = Tree("Oak", 200.0, 365, 1.0, 5.0)
    tomato = Vegetable("Tomato", 5.0, 10, 2.1, "April", 0)

    print("=== Flower")
    rose.show()
    print(f"{rose._name} has not bloomed yet")
    print("[asking the rose to bloom]")
    rose.show()
    rose.bloom()
    print()

    print("=== Tree")
    oak.show()
    print("[asking the oak to produce shade]")
    oak.produce_shade()
    print()

    print("=== Vegetable")
    tomato.show()
    print("[make tomato grow and age for 20 days]")
    for _ in range(20):
        tomato.grow()
        tomato.age()
    tomato.show()


if __name__ == "__main__":
    main()
