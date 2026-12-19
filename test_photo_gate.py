import unittest
from photo_gate import decide
Y={"decision":"yes","object":"laptop","evidence":"physical keyboard and display"}
class Tests(unittest.TestCase):
 def test_both(self):self.assertEqual(decide(Y,Y),"SELECT_CANDIDATE")
 def test_no(self):self.assertEqual(decide(Y,{**Y,"decision":"no"}),"NOT_SELECTED")
 def test_uncertain(self):self.assertEqual(decide(Y,{**Y,"decision":"uncertain"}),"REVIEW")
 def test_missing(self):self.assertEqual(decide(Y,None),"REVIEW")
 def test_empty(self):self.assertEqual(decide(Y,{**Y,"evidence":""}),"REVIEW")
 def test_extra(self):self.assertEqual(decide({**Y,"extra":True},Y),"REVIEW")
