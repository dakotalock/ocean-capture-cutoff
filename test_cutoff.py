from itertools import combinations
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from cutoff import MODES, crossover, envelope, favorable_upper, write_tables


class CutoffTests(unittest.TestCase):
    def test_pairwise_sign(self):
        for lo,hi in combinations(MODES,2):
            g = crossover(lo,hi,.7)
            self.assertAlmostEqual(hi.value(.7,g), lo.value(.7,g))
            self.assertGreater(hi.value(.7,g-.01), lo.value(.7,g-.01))
            self.assertLess(hi.value(.7,g+.01),lo.value(.7,g+.01))

    def test_rank_switch(self):
        self.assertEqual(envelope(MODES,.7,.40).name,"50 percent")
        self.assertEqual(envelope(MODES,.7,.19).name,"75 percent")
        self.assertEqual(envelope(MODES,.7,.9).name,"off")
        self.assertLess(MODES[-1].value(.7,.40),0)
        self.assertLess(MODES[1].electricity/MODES[1].gross(), MODES[2].electricity/MODES[2].gross())

    def test_optimistic_cut(self):
        hi = MODES[-1]
        self.assertGreater(favorable_upper(hi, 1, .4),0)
        self.assertLess(favorable_upper(hi, .70, .40),0)
        self.assertGreaterEqual(favorable_upper(hi,.80,.35),hi.value(.60,.45))

    def test_reproduction(self):
        with TemporaryDirectory() as d:
            p = Path(d)
            write_tables(p)
            for name in ("scenarios.csv","crossovers.csv"):
                self.assertEqual((p/name).read_bytes(),Path(name).read_bytes())


if __name__ == "__main__":
    unittest.main()
