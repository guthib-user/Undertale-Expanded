import unittest

from perception import resolve_cues
from social_model import load_cases, replay_case, validate_catalogue


class PerceptionTests(unittest.TestCase):
    def setUp(self):
        self.data = load_cases()
        self.rules = self.data["rules"]
        self.glimpse, self.decide = next(
            case["events"] for case in self.data["cases"] if case["id"] == "visible_injury"
        )

    def test_directed_nontransitive_channels(self):
        for ports in ([["counter", "hall", "sight"]],
                      [["hall", "doorway", "sight"], ["doorway", "counter", "sight"]]):
            self.assertEqual(resolve_cues(dict(self.glimpse, ports=ports)), [])

    def test_understanding_requires_a_skill(self):
        cue = dict(self.glimpse["cues"][0], requires=["understands_words"])
        snapshot = dict(self.glimpse, cues=[cue], cast={
            **self.glimpse["cast"], "translator": {"zone": "counter", "channels": ["sight"],
                                                    "skills": ["understands_words"]},
        })
        self.assertEqual(resolve_cues(snapshot), [("translator", "visible_injury", "human")])

    def test_expired_injury_does_not_reappear(self):
        events = [self.glimpse, self.decide, {"id": "leave", "kind": "scene"},
                  dict(self.decide, id="later")]
        self.assertEqual([r["action"] for r in replay_case(self.rules, events)], ["offer_a_seat", "carry_on"])

    def test_relay_preserves_origin_and_echoes_do_not_corroborate(self):
        claim = {"fact": "visit_declined", "subject": "human"}
        records = [dict(id="origin", kind="observe", witnesses=["papyrus"], **claim)]
        for i, (speaker, listener) in enumerate([("papyrus", "sans"), ("sans", "undyne"),
                                                 ("undyne", "papyrus"), ("papyrus", "undyne")]):
            records.append(dict(id=f"c{i}", kind="contact", speaker=speaker, listener=listener))
            records.append(dict(id=f"t{i}", kind="tell", speaker=speaker, listener=listener, **claim))
        records.append(dict(id="meet", kind="decide", actor="undyne", occasion="meet", subject="human"))
        result = replay_case(self.rules, records)[-1]
        self.assertEqual([e.path for e in result["evidence"]], [("origin", "t0", "t1")])

    def test_invalid_catalogues(self):
        first = self.rules[0]
        for rules in ([first, first], [self.rules[1]], [first, dict(self.rules[1], subjects={"typo":"papyrus"})]):
            with self.assertRaises(ValueError):
                validate_catalogue({"rules": rules, "cases": []})
