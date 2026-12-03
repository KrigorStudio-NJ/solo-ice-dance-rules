TITLE = "Golden Waltz — Senior Rhythm Dance, A-Steps, Pattern Optional (ISU Solo Ice Dance Requirements 2026/27, v4.1, page 33)"
DESC = "Redrawn 1:1 by Krigor Studio from the official ISU diagram."
MERGE = [("11 LFO3", [42, 43]), ("1 LFO3", [109, 111]),
         ("Start", [59], {"plain": True, "bold": True}), ("A Steps", [61], {"plain": True, "bold": True})]
KEEP = {1: "20 RFI3/RBO3", 7: "19 LFO", 13: "18 RBO", 15: "17 LBI", 17: "16 XF-RBI", 18: "15 XB-LFI-Br", 21: "14 CR-RFO",
        25: "13 LFO3/LBI3", 36: "12 RBO", 47: "10 RBO", 50: "9 LFO3", 53: "8 CR-RBO", 56: "7 CR-LBO-Tw1/LBO-Sw", 62: "6 RBO",
        70: "5 LFO3", 82: "4 RBO", 91: "3 LFO3", 101: "2 RBO", 81: "33 (CR)-LFO", 119: "34 RFI", 102: "35 LBO", 97: "36 XF-RBI",
        92: "37 LBO-Ch", 86: "38 RFO", 74: "39 XB-LFI", 78: "OpCho", 77: "41 XF-LBO", 83: "42 RFO", 85: "43 XB-LFI",
        98: "44 Wd-RFI3", 108: "Sw-OpCho", 120: "45 LFO", 124: "OpMo", 122: "47b LBI-RBO",
        2: "3+3+3", 28: "3+3+3", 19: "3+3", 100: "3+3", 58: "2+1+6", 73: "2+1", 76: "9", 110: "5"}
for k in (23, 49, 64, 79, 80): KEEP[k] = "3"
for k in (8, 12, 65, 69, 96, 112, 113): KEEP[k] = "2"
for k in (39, 46, 93, 106): KEEP[k] = "1+1"
for k in (6, 11, 35, 44, 67, 68, 84, 90, 99, 103, 114, 115): KEEP[k] = "1"
SKIP = set(); FIX = {}
EXTRA = [
    {"text": "40 RBO", "box": [1136, 2455, 118, 37], "manual": [["40", 1140, 1185, 32], ["RBO", 1197, 1250, 24]], "base": 2490, "cap": 24},
    {"text": "46 RFI", "box": [1467, 3005, 143, 52], "manual": [["46", 1470, 1536, 42], ["RFI", 1553, 1607, 33]], "base": 3055, "cap": 33},
    {"text": "47a LBI", "box": [1615, 3005, 163, 52], "manual": [["47a", 1618, 1702, 42], ["LBI", 1721, 1775, 33]], "base": 3055, "cap": 33},
    {"text": "Judges", "box": [203, 1612, 90, 290], "manual": [["Judges", 1899, 1615]], "base": 273, "cap": 67, "rotate": True},
    {"text": "Stand", "box": [203, 1344, 90, 247], "manual": [["Stand", 1588, 1347]], "base": 273, "cap": 67, "rotate": True},
]
