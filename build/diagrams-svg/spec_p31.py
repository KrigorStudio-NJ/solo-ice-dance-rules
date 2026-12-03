TITLE = "Blues — Advanced Novice Pattern Dance, A-Steps and B-Steps (ISU Solo Ice Dance Requirements 2026/27, v4.1, page 31)"
DESC = "Redrawn 1:1 by Krigor Studio from the official ISU diagram. Underlined steps as in the ISU document."
NUMBOLD = True
MERGE = [
    ("9 RFI-Pr", [0, 1]), ("7 CR-RFO-SwR", [13, 14, 15]), ("11 RFI-Pr", [18, 19]), ("4 CR-LFO3", [25, 26]), ("2 LFI-Pr", [30, 31]),
    ("1 CR-RFO", [32, 33]), ("14 CR-LBO", [53, 54]), ("14 CR-LBO", [67, 68]), ("1 CR-LBO", [82, 83]), ("2 XF-RBI", [86, 87]),
    ("4a CR-RBO", [93, 94]), ("4b XF-LBI", [96, 97]), ("11 RFI-Pr", [103, 101, 102]), ("7 CR-RFO-SwR", [106, 107]), ("9 RFI-Pr", [119, 120]),
    ("JUDGES STAND", [47, 50, 55, 56, 58, 61, 63, 64, 69, 70, 73], {"rotate": True}),
]
KEEP = {3: "8 LFO", 4: "6 LFO", 10: "10 LFO", 12: "5 RBO", 24: "12 LFI", 27: "3 RFO", 29: "ClCho", 88: "ClCho", 39: "13 RBO",
         59: "15 RFI", 60: "15 RFI", 78: "13 RBO", 90: "3 LBO", 91: "12 LFI",
        109: "10 LFO", 114: "5 RBO", 116: "6 LFO", 117: "8 LFO", 20: "1+1", 76: "1+1"}
for k in (6, 11, 35, 37, 45, 49, 81, 84, 98, 100, 108, 113): KEEP[k] = "1"
for k in (7, 8, 16, 22, 23, 36, 38, 57, 65, 79, 80, 92, 95, 105, 111, 112): KEEP[k] = "2"
for k in (9, 17, 52, 66, 104, 110): KEEP[k] = "4"
SKIP = set(); FIX = {}
MERGE += [("Start", [46], {"plain": True, "bold": True}), ("Start", [72], {"plain": True, "bold": True}),
          ("B Steps", [48], {"plain": True, "bold": True}), ("A Steps", [74], {"plain": True, "bold": True})]
EXTRA = [
    {"text": "16a LFO", "box": [2019, 1383, 202, 40], "manual": [["16a", 2022, 2106, 37], ["LFO", 2126, 2218, 36]], "base": 1422, "cap": 36},
    {"text": "17 LFO", "box": [1794, 950, 170, 42], "manual": [["17", 1797, 1852], ["LFO", 1869, 1961]], "base": 991, "cap": 38},
    {"text": "16 LFO3", "box": [307, 1852, 200, 43], "manual": [["16", 310, 366], ["LFO3", 382, 504]], "base": 1895, "cap": 38},
    {"text": "17 RBO", "box": [576, 2152, 180, 43], "manual": [["17", 579, 634], ["RBO", 651, 753]], "base": 2195, "cap": 38},
    {"text": "16b RFI-Ch", "box": [2053, 1154, 271, 43], "manual": [["16b", 2056, 2144], ["RFI-Ch", 2162, 2321]], "base": 1197, "cap": 38},
]
