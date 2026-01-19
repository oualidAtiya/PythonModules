def get_data():
    data = {
        "players": {
            "alice": {
                "score": 2300,
                "sessions_played": 12,
                "region": "north",
                "achievements": [
                    "first_kill",
                    "level_10",
                    "speed_runner",
                    "treasure_seeker",
                    "boss_slayer",
                ],
            },
            "bob": {
                "score": 1800,
                "sessions_played": 9,
                "region": "east",
                "achievements": [
                    "first_kill",
                    "level_10",
                    "explorer",
                ],
            },
            "charlie": {
                "score": 2150,
                "sessions_played": 15,
                "region": "central",
                "achievements": [
                    "first_kill",
                    "level_10",
                    "boss_slayer",
                    "combo_king",
                    "pixel_perfect",
                    "explorer",
                    "speed_runner",
                ],
            },
            "diana": {
                "score": 2100,
                "sessions_played": 1,
                "region": "north",
                "achievements": [
                    "first_kill",
                ],
            },
        },
        "sessions": [
            {"player": "alice", "duration_minutes": 45, "score": 500, "completed": True},
            {"player": "alice", "duration_minutes": 60, "score": 700, "completed": True},
            {"player": "alice", "duration_minutes": 30, "score": 400, "completed": False},

            {"player": "bob", "duration_minutes": 50, "score": 600, "completed": True},
            {"player": "bob", "duration_minutes": 40, "score": 550, "completed": False},

            {"player": "charlie", "duration_minutes": 70, "score": 800, "completed": True},
            {"player": "charlie", "duration_minutes": 65, "score": 750, "completed": True},
            {"player": "charlie", "duration_minutes": 55, "score": 600, "completed": False},

            {"player": "diana", "duration_minutes": 35, "score": 500, "completed": True},
        ],
        "score_category_rules": {
            "high": ">2000",
            "medium": "1800-2000",
            "low": "<1800",
        },
        "all_achievements": [
            "first_kill",
            "level_10",
            "speed_runner",
            "treasure_seeker",
            "boss_slayer",
            "combo_king",
            "pixel_perfect",
            "explorer",
            "sharpshooter",
            "survivor",
            "strategist",
            "veteran",
        ],
    }
    return data

def  list_comprehension(players):
    high_scores = [
        player for player, v in players.items()
        if v.get('score') > 2000
    ]
    scores_doubled = [v.get('score') * 2 for v in players.values()]
    active_players = [
        k for k, v in players.items()
        if v.get('sessions_played') >= 3
    ]
    print("High scorers (>2000): ", end="")
    print(high_scores)
    print("Scores doubled: ", end="")
    print(scores_doubled)
    print("Active players: ", end="")
    print(active_players)

def dict_comprehension(players):
    players_scores = {k: v.get('score') for k,v in players.items()}
    score_categories = {
        'high': len([v for v in players.values() if v.get('score') > 2000]),
        'low': len([v for v in players.values() if v.get('score') < 1800]),
        'medium': len([
            v for v in players.values()
            if 1800 <= v.get('score') <= 2000
        ])
    }
    achievement_count = {
        k: len(v.get('achievements'))
        for k, v in players.items()
    }
    print("Player scores: ", end="")
    print(players_scores)
    print("Score categories: ", end="")
    print(score_categories)
    print("Achievement counts: ", end="")
    print(achievement_count)


def set_comprehension(sessions, players):
    pass


def combined_analytics(players):
    pass

def ft_analytics_dashboard():
    print("=== Game Analytics Dashboard ===\n")
    players = get_data().get('players')
    print("=== List Comprehension Examples ===")
    list_comprehension(players)
    print("\n=== Dict Comprehension Examples ===")
    dict_comprehension(players)

ft_analytics_dashboard()