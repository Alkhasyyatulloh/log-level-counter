import unittest
from log_level_counter import analyse
class T(unittest.TestCase):
    def test_counts(self):
        counts,top=analyse(["INFO start","WARNING slow","ERROR boom 12","ERROR boom 99"])
        self.assertEqual(counts["WARN"],1); self.assertEqual(top[0][1],2)
if __name__=="__main__": unittest.main()
