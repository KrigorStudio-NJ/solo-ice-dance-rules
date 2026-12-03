TITLE = "Paso Doble — Advanced Novice Pattern Dance, A-Steps and B-Steps (ISU Solo Ice Dance Requirements 2026/27, v4.1, page 30)"
DESC = "Redrawn 1:1 by Krigor Studio from the official ISU diagrams (two diagrams on one page)."
MERGE = [
    ("2 LBI-Pr", [21, 22]), ("25 LFO", [123, 124]), ("27 CR-LFO", [95, 96]),
    ("LBI", [47], {"plain": True}), ("RFI-OpMo", [50, 52], {"plain": True}),
    ("JUDGES STAND", [97, 100, 103, 108, 114, 121, 126, 128, 135, 140, 144], {"rotate": True}),
    ("JUDGES STAND", [98, 101, 102, 107, 111, 120, 125, 127, 134, 139, 142], {"rotate": True}),
]
KEEP = {11: "4 LBI-Ch", 15: "3 RBO", 18: "5 RBO", 29: "6 LBI-Ch", 40: "7 RBO", 54: "8 LB-Rff", 75: "9 RB-Lff", 88: "10 XB-LBO",
        105: "11 XF-RBIO", 73: "28 CR-RFO-SwR", 94: "27 CR-LFO", 113: "26 CR-RFO", 138: "24 RFI-Pr", 151: "23 LFO", 164: "22 RFI-Ch",
        173: "21 LFO", 183: "20b RFI-Ch", 195: "19 XB-RFI", 196: "18 LFO", 193: "17 RFI", 179: "16 XF-LBI",
        171: "15 RBO", 131: "12 XB-LBI",
        14: "4 RFI-Ch", 17: "3 LFO", 20: "5 LFO", 26: "2 RFI-Pr", 31: "6 RFI-Ch", 37: "1 LFO", 43: "7 LFO", 59: "8 RF-Lff",
        78: "9 LF-Rff", 89: "10 XF-RFO", 104: "11 XB-LFIO", 74: "28 CR-RFO-SwR", 110: "26 CR-RFO", 122: "25 LFO", 136: "24 RFI-Pr",
        148: "23 LFO", 161: "22 RFI-Ch", 172: "21 LFO", 184: "20 RBO", 192: "19 XF-LBI", 194: "18 RBO", 191: "17 LBI", 178: "16 RBO",
        174: "OpMo", 168: "15 XB-LFO", 158: "14 RFI-Pr", 145: "13 LFO", 129: "12 XF-RFI",
        180: "2", 182: "2", 186: "2"}
SKIP = set()   # everything not in MERGE/KEEP stays geometry (thin beat "1" marks, ½+½, ticks, axes)
FIX = {}
EXTRA = [
    {"text": "20a LFO", "box": [1243, 2115, 142, 40], "manual": [["20a", 1246, 1313, 33], ["LFO", 1327, 1382, 26]], "base": 2151, "cap": 26},
    {"text": "14 XB-LBI", "box": [226, 1733, 146, 39], "manual": [["14", 229, 270, 32], ["XB-LBI", 285, 369, 26]], "base": 1768, "cap": 26},
    {"text": "Paso Doble", "box": [690, 38, 396, 62], "manual": [["Paso", 694, 856], ["Doble", 881, 1082]], "base": 97, "cap": 56},
    {"text": "A-Steps", "box": [745, 134, 281, 74], "manual": [["A-Steps", 749, 1022]], "base": 193, "cap": 55},
    {"text": "Paso Doble", "box": [2440, 70, 384, 62], "manual": [["Paso", 2444, 2601], ["Doble", 2626, 2820]], "base": 128, "cap": 54},
    {"text": "B-Steps", "box": [2499, 164, 267, 70], "manual": [["B-Steps", 2503, 2762]], "base": 221, "cap": 53},
    {"text": "start", "box": [1134, 645, 70, 30], "manual": [["start", 1137, 1201]], "base": 671, "cap": 23},
    {"text": "start", "box": [2871, 662, 70, 30], "manual": [["start", 2874, 2938]], "base": 687, "cap": 22},
    {"text": "1 RBO", "box": [1433, 571, 98, 38], "manual": [["1", 1436, 1445, 31], ["RBO", 1464, 1528, 26]], "base": 605, "cap": 26},
    {"text": "13 RBO", "box": [223, 1573, 122, 39], "manual": [["13", 226, 267, 32], ["RBO", 281, 342, 27]], "base": 1609, "cap": 27},
]
