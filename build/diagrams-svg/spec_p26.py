TITLE = "Willow Waltz — Basic Novice Pattern Dance, Solo Dance B + A Steps (ISU Solo Ice Dance Requirements 2026/27, v4.1, page 26)"
DESC = "Redrawn 1:1 by Krigor Studio from the official ISU diagram. Underlined steps as in the ISU document."
MERGE = [
    ("Solo Dance", [1], {"plain": True}), ("B + A Steps", [2], {"plain": True}),
    ("21 LBI-Pr", [3, 4]), ("2 LFI-Ch", [17, 18]), ("10 LFI-Pr", [47, 48]), ("2 RBI-Ch", [113, 114]),
    ("(Opt.", [107], {"plain": True}), ("SlCh)", [108], {"plain": True}),
    ("JUDGES STAND", list(range(55, 79)) and [55, 56, 60, 61, 63, 66, 67, 70, 73, 76, 78], {"rotate": True}),
]
SKIP = {19, 20, 23, 24, 25, 40, 51, 71, 85, 96, 120, 105, 109, 111, 115, 116}
FIX = {0: "Willow Waltz", 16: "opMo", 33: "opMo", 27: "Start", 99: "Start", 32: "B-Steps", 100: "A-Steps",
       41: "17 LFI", 53: "11 RFO", 58: "12 LFO", 93: "2 + 1", 74: "2 + 1", 119: "2 + 1",
       9: "1", 26: "1", 49: "1", 65: "1", 69: "1", 83: "1", 106: "1"}
EXTRA = [
    {"text": "20 LFO3", "box": [506, 3046, 176, 32], "manual": [["20", 512, 558], ["LFO3", 573, 676]], "base": 3078, "cap": 28},
    {"text": "21 RBO", "box": [862, 3044, 160, 32], "manual": [["21", 868, 907], ["RBO", 928, 1015]], "base": 3076, "cap": 28},
]
