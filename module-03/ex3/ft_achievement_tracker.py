import random


class Player:
    def __init__(self, name: str, achievements: set[str]) -> None:
        self.name = name
        self.achievements = achievements

    def show(self) -> None:
        print(f"Player {self.name}: {self.achievements}")


ACHIEVEMENTS: list[str] = [
    'Crafting Genius', 'Strategist', 'World Savior', 'Speed Runner',
    'Survivor', 'Master Explorer', 'Treasure Hunter', 'Unstoppable',
    'First Steps', 'Collector Supreme', 'Untouchable', 'Sharp Mind',
    'Boss Slayer', 'Hidden Path Finder', 'Dragon Tamer', 'Night Owl',
]


def gen_player_achievements() -> set[str]:
    amount = random.randint(6, 10)
    chosen = random.sample(ACHIEVEMENTS, amount)
    return set(chosen)


if __name__ == "__main__":
    print("=== Achievement Tracker System ===\n")

    players = [Player("Alice", gen_player_achievements()),
               Player("Bob", gen_player_achievements()),
               Player("Charlie", gen_player_achievements()),
               Player("Dylan", gen_player_achievements())]

    distinct_set: set[str] = set()
    common_achvs: set[str] = players[0].achievements

    for player in players:
        distinct_set = distinct_set.union(player.achievements)
        common_achvs = common_achvs.intersection(player.achievements)
        player.show()

    print(f"\nAll distinct achievements: {distinct_set}")
    print(f"\nCommon achievements: {common_achvs}\n")

    for player_i in players:
        unique_achvs: set[str] = player_i.achievements
        for player_j in players:
            if player_j is player_i:
                continue
            unique_achvs = unique_achvs.difference(
                player_j.achievements)
        print(f"Only {player_i.name} has: {unique_achvs}")

    print()
    for player in players:
        missing_set = set(ACHIEVEMENTS)
        missing_set = missing_set.difference(player.achievements)
        print(f"{player.name} is missing: {missing_set}")
