"""Which classes can ever learn each weapon skill in WoW Forever.

Where the list comes from: Blizzard's own game table ``SkillRaceClassInfo`` for Forever
(product ``wowf``, build 1.60.1.71427), which says which classes may have a skill. It was
read on 2026-12-15 at https://wago.tools/db2/SkillRaceClassInfo?build=1.60.1.71427 and
compared with a second table, ``SkillLineAbility`` (which classes may learn the spell that
grants the weapon type). Both say the same for every weapon below.

Don't fill this in from Classic guides: Forever is not the same. Rogues can learn axes in
Forever, but not in Classic Era.
"""

FOREVER_CLASSES = frozenset(
    {
        "DRUID",
        "HUNTER",
        "MAGE",
        "PALADIN",
        "PRIEST",
        "ROGUE",
        "SHAMAN",
        "WARLOCK",
        "WARRIOR",
    }
)

# Weapon skill (the name on the Skills tab) -> the classes that can learn it. The classes are
# written like the snapshot's ``classFile``: English capitals, the same in every game language.
CLASSES_BY_WEAPON_SKILL: dict[str, frozenset[str]] = {
    "Axes": frozenset({"HUNTER", "PALADIN", "ROGUE", "SHAMAN", "WARRIOR"}),
    "Two-Handed Axes": frozenset({"HUNTER", "PALADIN", "SHAMAN", "WARRIOR"}),
    "Swords": frozenset({"HUNTER", "MAGE", "PALADIN", "ROGUE", "WARLOCK", "WARRIOR"}),
    "Two-Handed Swords": frozenset({"HUNTER", "PALADIN", "WARRIOR"}),
    "Maces": frozenset({"DRUID", "PALADIN", "PRIEST", "ROGUE", "SHAMAN", "WARRIOR"}),
    "Two-Handed Maces": frozenset({"DRUID", "PALADIN", "SHAMAN", "WARRIOR"}),
    "Daggers": FOREVER_CLASSES - {"PALADIN"},
    "Staves": FOREVER_CLASSES - {"PALADIN", "ROGUE"},
    "Polearms": frozenset({"DRUID", "HUNTER", "PALADIN", "WARRIOR"}),
    "Fist Weapons": frozenset({"DRUID", "HUNTER", "ROGUE", "SHAMAN", "WARRIOR"}),
    "Bows": frozenset({"HUNTER", "ROGUE", "WARRIOR"}),
    "Guns": frozenset({"HUNTER", "ROGUE", "WARRIOR"}),
    "Crossbows": frozenset({"HUNTER", "ROGUE", "WARRIOR"}),
    "Thrown": frozenset({"HUNTER", "ROGUE", "WARRIOR"}),
    "Wands": frozenset({"MAGE", "PRIEST", "WARLOCK"}),
}


def class_can_never_learn(class_file: str | None, weapon_skill: str) -> bool:
    """True only when we are sure this class can never learn this weapon skill.

    An unknown class or skill gives False ("not sure"), because wrongly telling a player to
    sell a weapon they could use is worse than telling them to check first.
    """
    if class_file not in FOREVER_CLASSES or weapon_skill not in CLASSES_BY_WEAPON_SKILL:
        return False
    return class_file not in CLASSES_BY_WEAPON_SKILL[weapon_skill]
