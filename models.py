class Animal:
    def __init__(self, name, species, age):
        self._name = name
        self._species = species
        self._age = age

    def is_adult(self):
        return self._age >= 3

    def __str__(self):
        return f"{self._name} ({self._species}, {self._age})"