import functools
import operator
from typing import Callable, Any


def spell_reducer(spells: list[int], operation: str) -> int:
    if not spells:
        return 0

    ops = {
        "add": operator.add,
        "multiply": operator.mul,
        "max": max,
        "min": min
    }

    if operation not in ops:
        print(f"Error: Unknown operation '{operation}'")
        return 0

    try:
        return functools.reduce(ops[operation], spells)
    except Exception as e:
        print(f"Error reducing spells: {e}")
        return 0


def partial_enchanter(base_enchantment: Callable) -> dict[str, Callable]:
    return {
        "fire_enchant": functools.partial(base_enchantment,
                                          power=50,
                                          element="Fire"),
        "ice_enchant": functools.partial(base_enchantment,
                                         power=50,
                                         element="Ice"),
        "lightning_enchant": functools.partial(base_enchantment,
                                               power=50,
                                               element="Lightning")
    }


@functools.lru_cache(maxsize=None)
def memoized_fibonacci(n: int) -> int:
    if n <= 0:
        return 0
    if n == 1:
        return 1
    return memoized_fibonacci(n - 1) + memoized_fibonacci(n - 2)


def spell_dispatcher() -> Callable[[Any], str]:
    @functools.singledispatch
    def cast_spell(spell: Any) -> str:
        return "Unknown spell type"

    @cast_spell.register(int)
    def _(spell: int) -> str:
        return f"Damage spell: {spell} damage"

    @cast_spell.register(str)
    def _(spell: str) -> str:
        return f"Enchantment: {spell}"

    @cast_spell.register(list)
    def _(spell: list) -> str:
        return f"Multi-cast: {len(spell)} spells"

    return cast_spell


if __name__ == "__main__":
    print("\nTesting spell reducer...")
    test_spells = [10, 20, 30, 40]
    print(f"Sum: {spell_reducer(test_spells, 'add')}")
    print(f"Product: {spell_reducer(test_spells, 'multiply')}")
    print(f"Max: {spell_reducer(test_spells, 'max')}")

    print("\nTesting memoized fibonacci...")
    print(f"Fib(0): {memoized_fibonacci(0)}")
    print(f"Fib(1): {memoized_fibonacci(1)}")
    print(f"Fib(10): {memoized_fibonacci(10)}")
    print(f"Fib(15): {memoized_fibonacci(15)}")

    print("\nTesting spell dispatcher...")
    dispatcher = spell_dispatcher()
    print(dispatcher(42))
    print(dispatcher("fireball"))
    print(dispatcher([1, 2, 3]))
    print(dispatcher({"type": "unknown"}))
