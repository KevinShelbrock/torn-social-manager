import json
from collections import Counter, defaultdict
from pathlib import Path

DATA_PATH = Path(__file__).with_name("data.json")
ITEMS_PATH = Path(__file__).with_name("items.json")

MONEY_IN = {
    "Crime success bootlegging sell DVDs": "money_gained",
    "Company employee pay": "pay",
    "Stock sell": "worth",
}

MONEY_OUT = {
    "Attack mug receive": "money_mugged",
    "Bazaar buy": "cost_total",
    "Casino spin the wheel start": "cost",
    "Education start": "cost",
    "Item abroad buy": "cost_total",
    "Item market buy": "cost_total",
    "Item shop buy": "cost_total",
    "Stock buy": "worth",
}
MEDALS = {295: "Counterfeit Crafter"}
COURSES = {2: "Statistics"}
IGNORE = {"Successful login", "Bazaar favorite"}

OTHER_HANDLED = {
    "Item use alcohol",
    "Item use cannabis",
    "Company special reduce education time",
    "Crime skill level up",
    "Medal awarded",
    "Education complete",
    "Crime critical fail",
    "Crime fail (new)",
    "Crime item add blank DVDs",
    "Crime item retrieve spy camera and card skimmer",
    "Crime success",
    "Crime success bootlegging copy DVDs",
    "Crime success skimming collect card details",
    "Crime use items for skimming",
    "Christmas town bucks",
    "Christmas town coupon receive",
    "Christmas town find item",
    "Christmas town find key",
    "Christmas town items",
}

def load_entries():
    return json.loads(DATA_PATH.read_text(encoding="utf-8"))["log"]

def load_item_names():
    items = json.loads(ITEMS_PATH.read_text(encoding="utf-8"))["items"]
    return {item["id"]: item["name"] for item in items}    


def total_money(entries, rules):
    totals = defaultdict(int)
    for e in entries:
        title = e["details"]["title"]
        if title in rules:
            totals[title] += e["data"][rules[title]]
    return dict(totals)

def total_resources(entries):
    used = Counter()
    for e in entries:
        title = e["details"]["title"]
        data = e["data"]
        if title.startswith("Crime") and "nerve" in data:
            used["Nerve"] += data["nerve"]
        if title in ("Item use alcohol", "Item use cannabis"):
            used[title] += 1
        if "job_points_used" in data:
            used["Job points"] += data["job_points_used"]
    return used
def total_progress(entries):
    stats = [0, 0, 0]
    notes = []
    for e in entries:
        title = e["details"]["title"]
        data = e["data"]
        if "working_stats_received" in data:
            gains = data["working_stats_received"].split(",")
            for i, gain in enumerate(gains):
                stats[i] += int(gain)
        if title == "Crime skill level up":
            notes.append(f"{data['crime']} level {data['skill_level']}")
        if title == "Medal awarded":
            notes.append(f"Medal: {MEDALS.get(data['medal'], data['medal'])}")
        if title == "Education complete":
            notes.append(f"Completed course: {COURSES.get(data['course'], data['course'])}")
    return stats, notes
def find_unmapped(entries):
    known = set(MONEY_IN) | set(MONEY_OUT) | IGNORE | OTHER_HANDLED
    unmapped = set()
    for e in entries:
        title = e["details"]["title"]
        if title not in known:
            unmapped.add(title)
    return sorted(unmapped)
def total_christmas(entries): # 2026-12-22: Found out Clint Eastwood died (age 96) while working on this segment.
    bucks = 0
    coupons = 0
    items = Counter()
    keys = Counter()
    for e in entries:
        title = e["details"]["title"]
        data = e["data"]
        if title == "Christmas town bucks":
            bucks += data["bucks"]
        if title == "Christmas town coupon receive":
            coupons += 1
        if title == "Christmas town find item":
            items[int(data["item"])] += 1
        if title == "Christmas town find key":
            keys[data["key_color"]] += 1
        if title == "Christmas town items":
            for item_id, quantity in data["items"].items():
                items[int(item_id)] += quantity
    return bucks, coupons, items, keys    
if __name__ == "__main__":
    entries = load_entries()
    for label, rules in (("IN", MONEY_IN), ("OUT", MONEY_OUT)):
        totals = total_money(entries, rules)
        for title, amount in sorted(totals.items()):
            print(f"{label:3} ${amount:>15,} | {title}")
        print(f"{label} total: ${sum(totals.values()):,}\n")
    for name, amount in total_resources(entries).items():
        print(f"{name}: {amount:,}")
    stats, notes = total_progress(entries)
    print(f"Working stats (MAN, INT, END): {stats}")
    for note in notes:
        print(note)
    print("\nUNMAPPED:")
    for title in find_unmapped(entries):
        print(f"  {title}")
    bucks, coupons, items, keys = total_christmas(entries)
    print(f"\nCHRISTMAS: {bucks} bucks, {coupons} coupon receipts")
    names = load_item_names()
    print(f"Items: {sum(items.values())} total")
    for item_id, quantity in items.most_common():
        print(f"  {quantity} x {names.get(item_id, f'Unknown ID {item_id}')}")
    print(f"Keys: {dict(keys)}")    