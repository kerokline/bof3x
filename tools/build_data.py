"""Write _data/*.csv (the wiki's tables) from the two project checkouts and your own game.

    python tools/build_data.py            # both checkouts beside this one

Facts only: names, prices, stats, shop stock. No descriptions and no dialogue.
Prices, equipment and shops are read from a US PlayStation disc by the port's
tools/tables.py. Who sells where is in each area's placement script, read from
the PC port's BOF3.exe and then looked for on the US disc.

A new run overwrites the CSV files, so put a correction in the source as well.
"""
import argparse, csv, pathlib, subprocess, sys, tempfile, tomllib

here = pathlib.Path(__file__).resolve().parent.parent
ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
ap.add_argument("--port", type=pathlib.Path, default=here.parent / "BreathOfFire3PCPort")
ap.add_argument("--recomp", type=pathlib.Path, default=here.parent / "BreathOfFire3Recomp")
ap.add_argument("--disc", type=pathlib.Path, help="the US disc's .cue")
args = ap.parse_args()
args.disc = args.disc or args.recomp / "isos" / "Breath of Fire III (USA).cue"
sys.path.insert(0, str(args.port / "tools"))
import event_scan  # noqa: E402
import psx_disc  # noqa: E402


def names(table, key):
    with open(args.recomp / "names" / f"{table}.toml", "rb") as f:
        return tomllib.load(f)[key]


def rows(tsv):
    for line in (args.port / "data" / tsv).read_text("utf-8").splitlines():
        if line and not line.startswith("#"):
            yield [c.strip() for c in line.split("\t")]


def us(s):
    """The US font draws these three codes as ' - and . (TEXT_TABLES.md)."""
    return s.replace("<8e>", "'").replace("=", "-").replace(">", ".")


def write(name, header, body):
    body = list(body)
    with open(here / "_data" / f"{name}.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(body)
    print(f"{name}: {len(body)}")


def table(key):
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run([sys.executable, args.port / "tools" / "tables.py", "dump", key,
                        "--disc", args.disc, "--csv", tmp], check=True, capture_output=True)
        with open(next(pathlib.Path(tmp).rglob("*.csv")), encoding="utf-8") as f:
            return {int(r["id"]): r for r in csv.DictReader(f)}


PARTY = ["Ryu", "Nina", "Garr", "Teepo", "Rei", "Momo", "Peco"]   # equip_mask bit order
ELEMENTS = ["Fire", "Ice", "Lightning", "Earth", "Wind", "Holy"]  # element bit order
SLOTS = {"1": "Weapon", "2": "Shield", "3": "Helmet", "4": "Body", "5": "Accessory"}
TABLES = {"consumable": "consumables", "weapon": "weapons", "armour": "armour", "accessory": "accessories"}


def bits(mask, words):
    return [w for n, w in enumerate(words) if int(mask) >> n & 1]


def item_row(i):
    t = tables[i["category"]][i["id"]] if i["category"] in TABLES else {}
    who = bits(t.get("equip_mask", 0), PARTY)
    return (i["category"], us(i["us"]), i["jp"], t.get("price", ""), t.get("attack", t.get("defence", "")),
            t.get("weight", ""), " ".join(bits(t.get("element", 0), ELEMENTS)),
            SLOTS.get(t.get("icon_kind"), "") if who else "",
            "Everyone" if len(who) == len(PARTY) else ", ".join(who))


tables = {c: table(k) for c, k in TABLES.items()}
items = names("items", "item")
for i in items:  # the two sources must agree before either is published
    if i["category"] in TABLES:
        t = tables[i["category"]][i["id"]]
        assert int(t["price"]) == i["price"] and int(t.get("attack", t.get("defence", 0))) == i.get("power", 0), i
write("items", ["category", "name", "japanese", "price", "power", "weight", "element", "slot", "equip"],
      (item_row(i) for i in items if i["id"]))

# "Noting" is what the US disc stores for an ability it does not use.
write("abilities", ["name", "japanese"],
      sorted({(us(a["us"]), a["jp"]) for a in names("abilities", "ability") if a["us"] != "Noting"}))

ref = {}
for r in rows("save-names.tsv"):
    ref.setdefault(r[0], []).append((int(r[1], 0), r[2]))
area = dict(ref["area"])
area.setdefault(38, "Castle Wyndia - outside")  # the developers' name for it
area.setdefault(130, "Parch")                   # the port's docs/IDEAS.md
write("places", ["area", "name", "japanese"],
      ((p["id"], area.get(p["id"], ""), p["jp"]) for p in names("places", "place")))
for kind in ("master", "gene", "formation", "fish"):
    write(kind, ["name"], ([n] for _, n in sorted(ref[kind])))

STATS = ["level", "max_hp", "atk", "def", "agi", "exp", "zenny"]
found = {}
for e in names("enemies", "enemy"):
    n = int(e["area"][4:])
    # An enemy with other numbers in another area gets a row of its own.
    key = (us(e["us"]), e["jp"], *(e[k] for k in STATS))
    found.setdefault(key, {})[area.get(n, f"Area {n}")] = None
write("enemies", ["name", "japanese", *STATS, "areas"],
      ((*k, "; ".join(a)) for k, a in sorted(found.items())))

songs = {}
for r in rows("music-names.tsv"):
    r += [""] * (7 - len(r))
    if r[2] and r[5] != "same-notes":
        songs.setdefault((int(r[2]), int(r[3])), (r[4], r[1] if r[5] == "game" else ""))
write("music", ["disc", "track", "title", "game_title"],
      ((d, t, a, b if b != a else "") for (d, t), (a, b) in sorted(songs.items())))

# A shopkeeper is a 5x op of the area's placement script: byte 0x10 is the kind
# (0 a shop, 1 an inn), byte 0x11 the shop's number, or a night's price / 10
# with 0 for a save point (the port's docs/shop_states.md, ShopMode_Begin).
img = event_scan.Image(args.port / "bof3" / "BOF3.exe")
lengths, speeds = img.bytes(event_scan.OP_LENGTHS, 16), img.bytes(event_scan.FIELD_MOVE_SPEEDS, 256)
disc = psx_disc.Disc(str(args.disc))
stock, label = table("shop_records"), {(i["cat"], i["id"]): i for i in items if i["category"] in TABLES}
shops, inns = {}, {}
for n in range(event_scan.AREAS):
    walk = event_scan.Walk(img, img.u32(img.u32(event_scan.AREA_TABLE + 4 * n)), lengths, speeds).run()
    ops = [bytes.fromhex(t[3:]) for _, _, t in walk.ops if t.startswith("5x ")]
    us_area = disc.read(disc.find(f"AREA{n:03}.EMI")[0]) if ops else b""
    for op in ops:
        assert op in us_area, f"area {n}: the US disc has no such shopkeeper"
        if op[0x10] == 0:
            shops.setdefault(op[0x11], {})[area[n]] = None
        elif op[0x10] == 1 and op[0x11]:
            inns.setdefault(area[n], set()).add(op[0x11] * 10)


def shop_rows():
    for number, places in sorted(shops.items(), key=lambda s: list(s[1])[0]):
        for k in range(int(stock[number]["level"])):
            i = label[int(stock[number][f"category_{k}"]), int(stock[number][f"item_{k}"])]
            yield number, "; ".join(places), us(i["us"]), i["price"]


write("shops", ["shop", "places", "item", "price"], shop_rows())
write("inns", ["place", "price"], ((p, c) for p, cs in sorted(inns.items()) for c in sorted(cs)))
