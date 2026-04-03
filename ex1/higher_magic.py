from typing import Any


def spell_combiner(spell1: callable, spell2: callable) -> callable:
    """
    Returns a new function that calls both spells with the same arguments
    and returns a tuple of both results.
    """
    def combined(*args: Any, **kwargs: Any) -> tuple:
        try:
            result1 = spell1(*args, **kwargs)
            result2 = spell2(*args, **kwargs)
            return (result1, result2)
        except Exception as e:
            print(f"Spell combination failed: {e}")
            return (None, None)

    return combined


def power_amplifier(base_spell: callable, multiplier: int) -> callable:
    """
    Returns a new function that multiplies the base spell's
    result by multiplier.
    """
    def amplified(*args: Any, **kwargs: Any) -> Any:
        try:

            result = base_spell(*args, **kwargs)
            return result * multiplier
        except Exception as e:
            print(f"Amplification failed: {e}")
            return 0

    return amplified


def conditional_caster(condition: callable, spell: callable) -> callable:
    """
    Returns a function that only casts the spell if condition returns True.
    """
    def conditional(*args: Any, **kwargs: Any) -> Any:
        try:
            if condition(*args, **kwargs):
                return spell(*args, **kwargs)
            return "Spell fizzled"
        except Exception as e:
            print(f"Conditional casting failed: {e}")
            return "Spell fizzled"

    return conditional


def spell_sequence(spells: list[callable]) -> callable:
    """
    Returns a function that casts all spells in order and returns
    a list of results.
    """
    def sequence(*args: Any, **kwargs: Any) -> list:
        results = []
        for spell in spells:
            try:
                results.append(spell(*args, **kwargs))
            except Exception as e:
                print(f"A spell in the sequence failed: {e}")
                results.append(None)
        return results

    return sequence


if __name__ == "__main__":
    print("\nTesting spell combiner...")
    def fireball(target): return f"Fireball hits {target}"
    def heal(target): return f"Heals {target}"

    combined_spell = spell_combiner(fireball, heal)
    res1, res2 = combined_spell("Dragon")
    print(f"Combined spell result: {res1}, {res2}")

    print("\nTesting power amplifier...")
    def basic_attack(): return 10

    amplified_attack = power_amplifier(basic_attack, 3)
    print(f"Original: {basic_attack()}, Amplified: {amplified_attack()}")
