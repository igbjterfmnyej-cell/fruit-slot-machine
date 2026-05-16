PAY_GROUPS = {
    "apple": {
        "label": "苹果",
        "payout_type": "fixed",
        "multiplier": 5,
    },
    "small_fruit": {
        "label": "小水果",
        "includes": ["小橘子", "小芒果", "小铃铛", "小西瓜", "小双星", "小七七"],
        "payout_type": "fixed",
        "multiplier": 2,
    },
    "small_three": {
        "label": "小三元",
        "includes": ["大橘子", "大芒果", "大铃铛"],
        "payout_type": "range",
        "min_multiplier": 5,
        "max_multiplier": 15,
    },
    "big_three": {
        "label": "大三元",
        "includes": ["大西瓜", "大双星", "大七七"],
        "payout_type": "range",
        "min_multiplier": 15,
        "max_multiplier": 25,
    },
    "bar_25": {
        "label": "BAR",
        "payout_type": "fixed",
        "multiplier": 25,
    },
    "bar_50": {
        "label": "BAR",
        "payout_type": "fixed",
        "multiplier": 50,
    },
    "function": {
        "label": "功能键",
        "payout_type": "none",
        "multiplier": None,
    },
}


OUTER_CIRCLES = [
    {"number": 1, "name": "钻石X100", "group": "function", "function_key": "diamond_bonus"},
    {"number": 2, "name": "BARX50", "group": "bar_50"},
    {"number": 3, "name": "苹果", "group": "apple"},
    {"number": 4, "name": "大芒果", "group": "small_three"},
    {"number": 5, "name": "大西瓜", "group": "big_three"},
    {"number": 6, "name": "小西瓜", "group": "small_fruit"},
    {"number": 7, "name": "黄金", "group": "function", "function_key": "gold_bonus"},
    {"number": 8, "name": "苹果", "group": "apple"},
    {"number": 9, "name": "小橘子", "group": "small_fruit"},
    {"number": 10, "name": "大橘子", "group": "small_three"},
    {"number": 11, "name": "大铃铛", "group": "small_three"},
    {"number": 12, "name": "小七七", "group": "small_fruit"},
    {"number": 13, "name": "超全功能", "group": "function", "function_key": "full_power"},
    {"number": 14, "name": "大七七", "group": "big_three"},
    {"number": 15, "name": "小芒果", "group": "small_fruit"},
    {"number": 16, "name": "大芒果", "group": "small_three"},
    {"number": 17, "name": "大双星", "group": "big_three"},
    {"number": 18, "name": "小双星", "group": "small_fruit"},
    {"number": 19, "name": "黄金", "group": "function", "function_key": "gold_bonus"},
    {"number": 20, "name": "苹果", "group": "apple"},
    {"number": 21, "name": "小铃铛", "group": "small_fruit"},
    {"number": 22, "name": "大橘子", "group": "small_three"},
    {"number": 23, "name": "大铃铛", "group": "small_three"},
    {"number": 24, "name": "BARX25", "group": "bar_25"},
]


def circle_paytable():
    paytable = []
    for circle in OUTER_CIRCLES:
        group = PAY_GROUPS[circle["group"]]
        paytable.append({**circle, "payout": group})
    return paytable


def rules_payload():
    return {
        "groups": PAY_GROUPS,
        "outer_circles": circle_paytable(),
        "pending_function_numbers": [1, 7, 13, 19],
    }
