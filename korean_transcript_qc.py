"""Flags issues in four fictional Korean transcript examples; never edits source."""
import re
import unittest

RULES = {
    "오후 세 시 삼십 분": "오후 3시 30분",
    "십이월 십팔일": "12월 18일",
    "만오천 원": "15,000원",
}

def flags(source, display):
    issues = [f"CHECK: {expected}" for raw, expected in RULES.items()
              if raw in source and expected not in display]
    if not re.search(r"[.!?。！？]$", display.strip()):
        issues.append("PUNCTUATION")
    return issues

SAMPLES = [
    ("십이월 십팔일에 만나요", "12월 18일에 만나요.", []),
    ("오후 세 시 삼십 분에 갑니다", "오후 3시에 갑니다.", ["CHECK: 오후 3시 30분"]),
    ("이건 만오천 원입니다", "이건 15,000원입니다", ["PUNCTUATION"]),
    ("이건 만오천 원입니다", "이건 15,000원입니다.", []),
]

class DemoTests(unittest.TestCase):
    def test_examples(self):
        for source, display, result in SAMPLES:
            with self.subTest(display=display):
                self.assertEqual(flags(source, display), result)

if __name__ == "__main__":
    for i, (source, display, expected) in enumerate(SAMPLES, 1):
        print(i, " | ".join(flags(source, display)) or "No automated flag")
