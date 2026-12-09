from config import HERO_START_HP, HERO_START_LEVEL, HERO_START_MIN_DAMAGE, HERO_START_POTIONS, START_WEAPON_NAME, START_WEAPON_MAX_DAMAGE
from weapon import Weapon


class Hero:
    """The player's character: health, level, damage range and inventory."""
    def __init__(self, name):
        """Create a new hero with starting values from config."""
        if not isinstance(name, str):
            raise TypeError("Hero name must be a string.")
        name = name.strip()
        if name == "":
            raise ValueError("Hero name can't be empty.")
        self._name = name
        self._hp = HERO_START_HP
        self._max_hp = HERO_START_HP
        self._level = HERO_START_LEVEL
        self._min_damage = HERO_START_MIN_DAMAGE
        self._weapon = Weapon(START_WEAPON_NAME, START_WEAPON_MAX_DAMAGE)
        self._potions = HERO_START_POTIONS

    @property
    def name(self):
        """Return the hero name."""
        return self._name

    @property
    def hp(self):
        """Return current HP."""
        return self._hp

    @property
    def max_hp(self):
        """Return maximum HP."""
        return self._max_hp

    @property
    def level(self):
        """Return the current level."""
        return self._level

    @property
    def min_damage(self):
        """Return the minimum damage."""
        return self._min_damage

    @property
    def weapon(self):
        """Return the equipped weapon."""
        return self._weapon

    @property
    def potions(self):
        """Return the number of potions."""
        return self._potions