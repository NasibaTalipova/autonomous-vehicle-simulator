import unittest
from simulator import astar,safety_state
class Tests(unittest.TestCase):
    def test_detour(self):
        grid=[[0,1,0],[0,0,0]]; p=astar(grid,(0,0),(0,2)); self.assertEqual(len(p),5); self.assertTrue(all(grid[r][c]==0 for r,c in p))
    def test_blocked(self): self.assertIsNone(astar([[0,1,0]],(0,0),(0,2)))
    def test_same_goal(self): self.assertEqual(astar([[0]],(0,0),(0,0)),[(0,0)])
    def test_safety(self): self.assertEqual([safety_state(d,.1) for d in (65,66,150,151)],["STOP","SLOW","SLOW","NORMAL"])
    def test_stale(self): self.assertEqual(safety_state(300,1.1),"STOP")
if __name__=="__main__": unittest.main()
