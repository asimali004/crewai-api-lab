import unittest
from unittest.mock import patch
from pydantic import ValidationError
import project as p

class TestEvidenceCrew(unittest.TestCase):
    def setUp(self):
        self.net=[]
        def blocked(*a,**kw):
            self.net.append("attempt")
            raise AssertionError("Unexpected network attempt")
        self.patches=[patch("socket.create_connection",side_effect=blocked),
                      patch("socket.socket.connect",side_effect=blocked)]
        for x in self.patches:x.start()
    def tearDown(self):
        for x in reversed(self.patches):x.stop()
        self.assertEqual(self.net,[])
    def test_complete_uses_actual_tasks_and_tools(self):
        r=p.review("complete")
        self.assertEqual(r["report"]["status"],"ready_for_review")
        self.assertEqual(r["report"]["findings"],[])
        self.assertEqual(len(r["task_outputs"]),3)
        self.assertEqual([x["tool"] for x in r["tool_log"]],["fetch_case_evidence","evaluate_toy_policy"])
        self.assertTrue(r["handoff_verified"])
        self.assertEqual(r["model_calls"],{"collector":2,"reviewer":2,"writer":1})
    def test_three_gaps_are_identified_in_source_order(self):
        r=p.review("gap")
        self.assertEqual(r["report"]["status"],"needs_remediation")
        self.assertEqual(r["report"]["findings"],["retention_exceeds_30_days","access_owner_missing","deletion_test_not_verified"])
        self.assertEqual(r["report"]["evidence_id"],"E-002")
        self.assertEqual(len(r["report"]["recommendations"]),3)
    def test_threshold_and_missing_proof(self):
        r=p.review("borderline")
        self.assertEqual(r["report"]["findings"],["deletion_test_not_verified"])
        self.assertIs(r["report"]["human_review_required"],True)
    def test_wrong_fixture_status_rejected_after_crew(self):
        with self.assertRaisesRegex(ValueError,"does not match"):p.review("gap",tamper=True)
    def test_invalid_case_and_schema_rejected(self):
        with self.assertRaises(ValueError):p.review("unknown")
        d=p.policy_result(p.CASES["complete"])
        with self.assertRaises(ValidationError):p.Report(**{**d,"human_review_required":False})
    def test_evidence_identifier_tampering_rejected(self):
        d=p.policy_result(p.CASES["complete"])
        with self.assertRaises(ValueError):p.verify_report(p.Report(**{**d,"evidence_id":"E-WRONG"}),p.CASES["complete"])
if __name__=="__main__":unittest.main(verbosity=2)
