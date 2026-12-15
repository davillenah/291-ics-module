"""ICS-MC-01: flow coefficient of liquid control valves and their catalogue size."""
import json
import unittest

from instrumentationcontrolharness.core.errors import ParameterError
from instrumentationcontrolharness.modules.valve_sizing import domain, parameters
from tests.support import EXAMPLES

RAW = json.loads((EXAMPLES / "process-unit" / "inputs" / "valve-sizing.json").read_text(encoding="utf-8"))


class ValveTest(unittest.TestCase):
    def setUp(self):
        self.p = parameters.parse(RAW)
        self.found = {v.tag: domain.size_valve(v, self.p.catalogue, self.p.opening) for v in self.p.valves}

    def test_kv_is_its_definition(self):
        self.assertAlmostEqual(domain.kv(10, 1, 1000), 10)  # water at 1 bar passes exactly its Kv
        self.assertAlmostEqual(domain.kv(10, 4, 1000), 5)
        self.assertAlmostEqual(self.found["FV-101"].kv_max, 40 * (0.998 / 1.2) ** 0.5)

    def test_the_smallest_size_within_the_highest_opening(self):
        s = self.found["LV-102"]  # Cv 11.7: 1" holds 0.8 x 14 = 11.2, too little
        self.assertEqual(s.size.size, '1 1/2"')
        self.assertAlmostEqual(s.opening_max, s.cv_max / 32)

    def test_a_minimum_flow_below_the_lowest_opening_is_flagged(self):
        self.assertTrue(self.found["FV-101"].rangeable)
        self.assertFalse(self.found["PV-103"].rangeable)

    def test_no_size_large_enough_is_said(self):
        big = parameters.Valve("X", "x", 1000, 400, 0.5, 100, 1)
        self.assertIsNone(domain.size_valve(big, self.p.catalogue, self.p.opening).size)

    def test_inconsistent_inputs_are_refused(self):
        raw = json.loads(json.dumps(RAW))
        raw["valves"][0]["flow_min_m3_h"] = 99
        with self.assertRaises(ParameterError):
            parameters.parse(raw)
        raw = json.loads(json.dumps(RAW))
        raw["opening"]["lowest"] = 0.9
        with self.assertRaises(ParameterError):
            parameters.parse(raw)


if __name__ == "__main__":
    unittest.main()
