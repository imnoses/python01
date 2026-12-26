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


def main() -> None:
    print("=== Garden Security System ===")
    rose = Plant("Rose", 15.0, 10, 0.5)
    print("Plant created: ", end="")
    rose.show()
    rose.set_height(25.0)
    rose.set_age(30)
    rose.set_height(-5)
    rose.set_age(-10)
    print("Current state: ", end="")
    rose.show()


if __name__ == "__main__":
    main()
