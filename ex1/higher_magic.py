from typing import Callable, List, Tuple, Any


def spell_combiner(spell1: Callable, spell2: Callable) -> Callable:
    def combined(*args: Any, **kwargs: Any) -> Tuple[Any, Any]:
        result1 = spell1(*args, **kwargs)
        result2 = spell2(*args, **kwargs)
        return (result1, result2)

    return combined


def power_amplifier(base_spell: Callable, multiplier: int) -> Callable:
    """
    Returns a new function that multiplies the base spell's result by
    a multiplier.
    Assumes the base spell returns a number.
    """
    def amplified(*args: Any, **kwargs: Any) -> float | int:
        original_power = base_spell(*args, **kwargs)
        return original_power * multiplier

    return amplified


def conditional_caster(condition: Callable, spell: Callable) -> Callable:
    """
    Returns a function that only casts the spell if the condition returns True.
    If the condition fails, it returns "Spell fizzled".
    """
    def cast_if_condition(*args: Any, **kwargs: Any) -> Any:
        if condition(*args, **kwargs):
            return spell(*args, **kwargs)
        return "Spell fizzled"

    return cast_if_condition


def spell_sequence(spells: List[Callable]) -> Callable:
    """
    Returns a function that casts all spells in the provided order
    and returns a list of all spell results.
    """
    def cast_all(*args: Any, **kwargs: Any) -> List[Any]:
        return [spell(*args, **kwargs) for spell in spells]

    return cast_all


if __name__ == "__main__":
    print("\nTesting spell combiner...")

    def fireball(target: str) -> str:
        return f"Fireball hits {target}"

    def heal(target: str) -> str:
        return f"Heals {target}"

    combined_spell = spell_combiner(fireball, heal)
    res1, res2 = combined_spell("Dragon")
    print(f"Combined spell result: {res1}, {res2}")

    print("\nTesting power amplifier...")

    def base_damage() -> int:
        return 10

    mega_fireball = power_amplifier(base_damage, 3)
    print(f"Original: {base_damage()}, Amplified: {mega_fireball()}")
