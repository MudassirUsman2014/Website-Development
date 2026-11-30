from abc import ABC, abstractmethod


class Animal(ABC):
    """Abstract base class for performers in the Animal Sound Show."""

    stage_name = "Grand Sound Stage"

    def __init__(self, name, volume=5):
        self.name = name
        self.volume = max(1, min(10, volume))

    @abstractmethod
    def make_sound(self):
        """Each child animal must implement its own signature sound."""
        pass

    def introduce(self):
        """Shared introduction reused by child classes via super()."""
        return (
            f"[{self.stage_name}] Step right up for {self.name} "
            f"(the {type(self).__name__}, volume {self.volume}/10)!"
        )

    def perform(self):
        """Runs a full stage cue: introduction followed by the animal's sound."""
        print(self.introduce())
        print(f"  -> {self.name} says: {self.make_sound()}\n")


class Dog(Animal):
    def __init__(self, name, volume=6, trick="spins around"):
        super().__init__(name, volume)
        self.trick = trick

    def make_sound(self):
        return "Woof! Woof!"

    def introduce(self):
        base_intro = super().introduce()
        return f"{base_intro} Watch as {self.name} {self.trick}!"


class Parrot(Animal):
    def __init__(self, name, volume=7, phrase="Polly wants a cracker!"):
        super().__init__(name, volume)
        self.phrase = phrase

    def make_sound(self):
        return f"Squawk! '{self.phrase}'"

    def introduce(self):
        base_intro = super().introduce()
        return f"{base_intro} A colorful chatterbox on the perch!"


class Lion(Animal):
    def __init__(self, name, volume=10, mane_size="huge"):
        super().__init__(name, volume)
        self.mane_size = mane_size

    def make_sound(self):
        return "ROOOAAARRR!"

    def introduce(self):
        base_intro = super().introduce()
        return f"{base_intro} Sporting a {self.mane_size} mane!"


def run_sound_show(performers):
    """Demonstrates polymorphism: every Animal runs perform() consistently."""
    print("=== WELCOME TO THE ANIMAL SOUND SHOW ===\n")
    for performer in performers:
        if not isinstance(performer, Animal):
            raise TypeError("Only Animal instances can perform on stage!")
        performer.perform()
    print("=== SHOW COMPLETE! ===")


if __name__ == "__main__":
    show_lineup = [
        Dog("Rex", volume=7, trick="backflips"),
        Parrot("Rio", volume=8, phrase="Showtime in Python!"),
        Lion("Simba", volume=10, mane_size="majestic"),
    ]

    run_sound_show(show_lineup)

    # Abstract classes cannot be instantiated directly:
    # generic = Animal("Mystery")  # Raises TypeError