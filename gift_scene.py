"""One offline gift scene fed by the authored decision catalogue."""
from dataclasses import dataclass, replace

from social_model import load_cases, replay_case


@dataclass(frozen=True)
class GiftScene:
    # This scene owns one donor, one item type and one nonrepeatable offer.
    inventory: tuple
    stock: int = 1
    offer: str = "unopened"

    def approach(self, decision):
        if self.offer == "unopened" and self.stock > 0 and decision["action"] == "offer_healing_item":
            return replace(self, offer="offered")
        return self

    def accept(self):
        if self.offer == "collected":
            return self, "already_collected"
        if self.offer != "offered" or self.stock < 1:
            return self, "unavailable"
        if None not in self.inventory:
            return self, "full"
        slots = list(self.inventory)
        slots[slots.index(None)] = "healing_item"
        return replace(self, inventory=tuple(slots), stock=self.stock - 1, offer="collected"), "collected"

    def decline(self):
        return replace(self, offer="declined") if self.offer == "offered" else self


def demo():
    content = load_cases()
    case = next(c for c in content["cases"] if c["id"] == "favor_recalled_when_help_is_needed")
    decision = replay_case(content["rules"], case["events"])[-1]
    scene = GiftScene(("old_item",) * 8).approach(decision)
    scene, full = scene.accept()
    freed = replace(scene, inventory=(None, *scene.inventory[1:]))
    collected, success = freed.accept()
    repeated, retry = collected.accept()
    if (full, success, retry) != ("full", "collected", "already_collected") or repeated != collected:
        raise ValueError("Gift did not survive the full-inventory and retry sequence.")
    return f"{decision['action']} → {full} → {success} → {retry}"


if __name__ == "__main__":
    print(demo())
