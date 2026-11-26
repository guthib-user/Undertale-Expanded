import unittest
from dataclasses import asdict

from social_model import decide, load_cases, replay_case, run_cases


class EvidenceTests(unittest.TestCase):
    def setUp(self):
        self.data = load_cases()
        self.rules = self.data["rules"]
        self.report = next(c["events"] for c in self.data["cases"] if c["id"] == "report_delivered")

    def test_all_content(self):
        self.assertEqual(run_cases(False), len(self.data["cases"]))

    def test_delivery_has_one_payload(self):
        decision = replay_case(self.rules, self.report)[-1]
        self.assertEqual([asdict(e) for e in decision["evidence"]], [
            {"fact": "visit_declined", "subject": "human", "source": "papyrus", "event": "e5", "path": ("e3", "e5"),
             "current_only": False}
        ])
        self.assertEqual(decision["missing"]["und.absence"],
                         [("missed_meeting", "papyrus"), ("unanswered_call", "papyrus")])

    def test_expired_contact(self):
        events = self.report[:4] + [{"id":"next-room","kind":"scene"}] + self.report[4:]
        with self.assertRaisesRegex(ValueError, "no current opportunity"):
            replay_case(self.rules, events)

    def test_unfounded_claim(self):
        events = self.report[:4] + [dict(self.report[4], fact="witnessed_death")]
        with self.assertRaisesRegex(ValueError, "lacks evidence"):
            replay_case(self.rules, events)

    def test_selectable_report_basis_keeps_independent_sources(self):
        seen = dict(self.report[2], id="other_origin")
        repeat = dict(self.report[4], id="again", basis=seen["id"])
        events = self.report[:5] + [seen, repeat, self.report[-1]]
        decision = replay_case(self.rules, events)[-1]
        self.assertEqual([e.path[0] for e in decision["evidence"]], ["e3", "other_origin"])
        with self.assertRaisesRegex(ValueError, "lacks evidence"):
            replay_case(self.rules, self.report[:5] + [dict(repeat, basis="unknown")])

    def test_repeated_delivery_and_conflicting_reuse(self):
        repeated = self.report[:5] + self.report[4:]
        self.assertEqual(replay_case(self.rules, repeated), replay_case(self.rules, self.report))
        with self.assertRaisesRegex(ValueError, "Conflicting"):
            replay_case(self.rules, self.report + [dict(self.report[4], subject="other")])

    def test_other_persons_absence(self):
        events = [{"id": fact, "kind":"observe", "fact":fact, "subject":"other",
                   "witnesses":["undyne"]} for fact in ("missed_meeting","unanswered_call")]
        self.assertEqual(replay_case(self.rules, events + self.report[-1:])[-1]["action"], "continue_duty")

    def test_ambiguous_authored_priority(self):
        competing = [dict(self.rules[0], id="also.normal"), self.rules[0]]
        with self.assertRaisesRegex(ValueError, "Ambiguous"):
            decide(competing, "papyrus", "door", "human", [])


if __name__ == "__main__":
    unittest.main()
