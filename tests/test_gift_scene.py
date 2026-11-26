import unittest
from dataclasses import replace

from gift_scene import GiftScene, demo
from social_model import load_cases, replay_case


class GiftTests(unittest.TestCase):
    def test_decision_through_delivery(self):
        self.assertIn("full → collected → already_collected", demo())

    def test_room_return_and_decline(self):
        offered = GiftScene((None,) * 8).approach({"action": "offer_healing_item"})
        declined = offered.decline()
        self.assertEqual(declined.approach({"action": "offer_healing_item"}), declined)
        self.assertEqual(declined.accept(), (declined, "unavailable"))
        empty_stock = replace(offered, stock=0)
        self.assertEqual(empty_stock.accept(), (empty_stock, "unavailable"))

    def test_visible_injury_alone_keeps_stock_with_donor(self):
        data = load_cases()
        case = next(c for c in data["cases"] if c["id"] == "visible_injury")
        decision = replay_case(data["rules"], case["events"])[-1]
        original = GiftScene((None,) * 8)
        self.assertEqual(original.approach(decision), original)
