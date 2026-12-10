import random


def gen_player_achievements() -> None:
    achievements = ['Crafting Genius', 'Strategist', 'World Savior',
                    'Speed Runner', 'Survivor', 'Master Explorer',
                    'Treasure Hunter', 'Unstoppable', 'First Steps',
                    'Collector Supreme', 'Untouchable', 'Sharp Mind',
                    'Boss Slayer']
    amount_of_achvts = random.randrange(1, len(achievements))
    print(amount_of_achvts)
    print(achievements)


if __name__ == "__main__":
    print("== Achievement Tracker System ===")

    gen_player_achievements()
