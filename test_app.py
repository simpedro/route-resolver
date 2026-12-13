import unittest

from app import resolve
class TestDemo(unittest.TestCase):
    def test_specificity(self):
        c={'client':'a','operation':'b'}; a={'depth':1,'client':'a','destination_id':'general'}; b={'depth':2,'client':'a','operation':'b','destination_id':'specific'}; self.assertEqual(resolve(c,[a,b]),'specific'); self.assertEqual(resolve(c,[a,dict(b,active=False)]),'general'); self.assertIsNone(resolve({},[a]));
        with self.assertRaises(ValueError): resolve(c,[a,a])
