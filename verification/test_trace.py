import unittest
from trace import verify
def e(action,state,frames):return dict(action=action,state=state,frames=frames)
class TraceTests(unittest.TestCase):
    def test_normal(self):
        self.assertEqual(verify([e("start","Live",0),e("ingest","Live",1),e("freeze","Frozen",1),e("ingest","Frozen",1),e("resume","Live",1),e("ingest","Live",2)])["frames"],2)
    def test_fault(self):
        self.assertEqual(verify([e("start","Live",0),e("fault","Fault",0),e("ingest","Fault",0),e("reset","Idle",0)])["state"],"Idle")
    def test_corrupted_trace(self):
        with self.assertRaises(ValueError):verify([e("ingest","Idle",1)])
    def test_invalid_action(self):
        with self.assertRaises(ValueError):verify([e("unknown","Idle",0)])
    def test_boolean_count(self):
        with self.assertRaises(ValueError):verify([e("start","Live",False)])
if __name__=="__main__":unittest.main()
