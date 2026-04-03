from typing import Callable, Dict, Any


def mage_counter() -> Callable[[], int]:
    count = 0

    def counter() -> int:
        nonlocal count
        try:
            count += 1
            return count
        except Exception as e:
            print(f"Error: {e}")
            return 0

    return counter


def spell_accumulator(initial_power: int) -> Callable[[int], int]:
    total_power = initial_power

    def accumulator(amount: int) -> int:
        nonlocal total_power
        try:
            total_power += amount
            return total_power
        except Exception as e:
            print(f"Error: {e}")
            return total_power

    return accumulator


def enchantment_factory(enchantment_type: str) -> Callable[[str], str]:
    def enchanter(item_name: str) -> str:
        try:
            return f"{enchantment_type} {item_name}"
        except Exception as e:
            print(f"Error: {e}")
            return "Enchantment failed"

    return enchanter


def memory_vault() -> Dict[str, Callable]:
    memory: Dict[str, Any] = {}

    def store(key: str, value: Any) -> None:
        try:
            memory[key] = value
        except Exception as e:
            print(f"Error: {e}")

    def recall(key: str) -> Any:
        try:
            return memory.get(key, "Memory not found")
        except Exception as e:
            print(f"Error: {e}")
            return "Memory not found"

    return {'store': store, 'recall': recall}


if __name__ == "__main__":
    print("Testing mage counter...")
    counter_a = mage_counter()
    counter_b = mage_counter()
    print(f"counter_a call 1: {counter_a()}")
    print(f"counter_a call 2: {counter_a()}")
    print(f"counter_b call 1: {counter_b()}")

    print("\nTesting spell accumulator...")
    accumulator = spell_accumulator(100)
    print(f"Base 100, add 20: {accumulator(20)}")
    print(f"Base 100, add 30: {accumulator(30)}")

    print("\nTesting enchantment factory...")
    flame_enchant = enchantment_factory("Flaming")
    frost_enchant = enchantment_factory("Frozen")
    print(flame_enchant("Sword"))
    print(frost_enchant("Shield"))

    print("\nTesting memory vault...")
    vault = memory_vault()
    print("Store 'secret' = 42")
    vault['store']('secret', 42)
    print(f"Recall 'secret': {vault['recall']('secret')}")
    print(f"Recall 'unknown': {vault['recall']('unknown')}")
