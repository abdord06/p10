from typing import List, Dict


def artifact_sorter(artifacts: List[Dict]) -> List[Dict]:
    return sorted(artifacts, key=lambda x: x.get('power', 0), reverse=True)


def power_filter(mages: List[Dict], min_power: int) -> List[Dict]:
    return list(filter(lambda x: x.get('power', 0) >= min_power, mages))


def spell_transformer(spells: List[str]) -> List[str]:
    return list(map(lambda x: f"* {x} *", spells))


def mage_stats(mages: List[Dict]) -> Dict:
    if not mages:
        return {'max_power': 0, 'min_power': 0, 'avg_power': 0.0}

    max_p = max(mages, key=lambda x: x.get('power', 0)).get('power', 0)
    min_p = min(mages, key=lambda x: x.get('power', 0)).get('power', 0)

    powers = list(map(lambda x: x.get('power', 0), mages))
    avg_p = round(sum(powers) / len(powers), 2)

    return {
        'max_power': max_p,
        'min_power': min_p,
        'avg_power': avg_p
    }


if __name__ == "__main__":
    artifacts = [
        {'name': 'Crystal Orb', 'power': 85, 'type': 'focus'},
        {'name': 'Fire Staff', 'power': 92, 'type': 'weapon'}
    ]
    print("Testing artifact sorter...")
    sorted_artifacts = artifact_sorter(artifacts)
    output_str = []
    for a in sorted_artifacts:
        output_str.append(f"{a['name']} ({a['power']} power)")

    print(" comes before ".join(output_str))
    print("\nTesting spell transformer...")
    spells = ["fireball", "heal shield"]
    transformed = spell_transformer(spells)
    print(" ".join(transformed))
