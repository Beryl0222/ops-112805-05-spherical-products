"""保存在交换资料中的输入关系。"""

import json
from pathlib import Path
import unittest

import numpy as np


SAMPLE = Path(__file__).resolve().parents[1] / "examples" / "cases.json"


class ExchangeTest(unittest.TestCase):
    def test_sample_contract(self):
        d = json.loads(SAMPLE.read_text(encoding="utf-8"))
        with self.subTest("坐标架"):
            determinants = {name: round(np.linalg.det(data)) for name, data in d["frames"].items()}
            self.assertEqual(determinants["mirror"], -1)
            self.assertEqual(determinants["turn"], 1)
        for c in d["channels"]:
            self.assertEqual(np.shape(c["tensor"])[-2], 2 * c["l"] + 1)
        self.assertEqual(d["reads"][0][:3], d["reads"][1][:3])
        self.assertEqual(d["reads"][0][-1], d["reads"][-1][-1])
        for i, weights in d["upstream_by_read"].items():
            self.assertEqual(len(weights), 2*d["reads"][int(i)][2]+1)
