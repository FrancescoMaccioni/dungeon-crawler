class Weapon:
    def __init__(self, name, max_damage):
        """A weapon with a name and a maximum damage; immutable once created."""
        if not isinstance(name, str):
            raise TypeError("Weapon name must be a string.")
        if not isinstance(max_damage, int) or isinstance(max_damage, bool):
            raise TypeError("Weapon max damage must be an integer.")
        name = name.strip()
        if name == "":
            raise ValueError("Weapon name can't be empty.")
        if max_damage <= 0:
            raise ValueError("Weapon max damage must be greater than zero.")
        self._name = name
        self._max_damage = max_damage

    @property
    def name(self):
        """Return the weapon name."""
        return self._name

    @property
    def max_damage(self):
        """Return the maximum damage dealt by the weapon."""
        return self._max_damage