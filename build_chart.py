#!/usr/bin/env python3
"""Make a PNG bar chart showing how many leaders mentioned each theme.

Usage: python3 build_chart.py predictions.csv leaders.csv [-o my-chart.png]
Requires Python 3.10+ and Pillow 10.1+.
"""
import argparse
import csv
import os
import sys
from pathlib import Path

try:
    from PIL import Image, ImageDraw, ImageFont
except ImportError:
    sys.exit("Pillow is missing. Install it with: python3 -m pip install -r requirements.txt")


def fail(message):
    raise SystemExit("Error: " + message)


def key(handle):
    return handle.strip().lstrip("@").lower()


def norm(text):
    return " ".join(text.split()).casefold()


def read_csv(path, required):
    try:
        with open(path, encoding="utf-8-sig", newline="") as f:
            reader = csv.DictReader(f)
            missing = [c for c in required if c not in (reader.fieldnames or [])]
            if missing:
                fail(f"{path} is missing columns: {', '.join(missing)}")
            rows = []
            for row in reader:
                line = f"{path}, line {reader.line_num}"
                if None in row:
                    fail(f"{line}: too many cells. Put quotes around cells that contain commas.")
                clean = {k: (v or "").strip() for k, v in row.items() if k is not None}
                if not any(clean.values()):
                    continue
                if any(clean.get(c, "").upper().startswith("EXAMPLE") for c in ("name", "prediction_id")):
                    fail(f"{line}: delete or replace the example row from the template.")
                for c in required:
                    if not clean[c]:
                        fail(f"{line}: {c} is empty.")
                clean["_line"] = line
                rows.append(clean)
    except OSError as e:
        fail(f"Cannot read {path}: {e}")
    except UnicodeDecodeError:
        fail(f"{path} is not UTF-8. Save or download it as a UTF-8 CSV file.")
    if not rows:
        fail(f"{path} has no data rows.")
    return rows


def known_themes():
    path = Path(__file__).resolve().parent / "themes.md"
    result = []
    if path.exists():
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.startswith("|"):
                cells = [c.strip() for c in line.strip().strip("|").split("|")]
                if len(cells) == 3 and len(cells[1]) > 1 and cells[1].startswith(chr(96)) and cells[1].endswith(chr(96)):
                    result.append(cells[0])
    return result


def font(bold, size):
    names = (["DejaVuSans-Bold.ttf", "LiberationSans-Bold.ttf", "Arial Bold.ttf", "arialbd.ttf"]
             if bold else
             ["DejaVuSans.ttf", "LiberationSans-Regular.ttf", "Arial.ttf", "arial.ttf"])
    folders = [
        "/usr/share/fonts/truetype/dejavu", "/usr/share/fonts/truetype/liberation",
        "/usr/share/fonts/liberation", "/usr/share/fonts/TTF",
        "/System/Library/Fonts/Supplemental", "/Library/Fonts",
        os.path.join(os.environ.get("WINDIR", "C:/Windows"), "Fonts"),
    ]
    for name in names:
        for candidate in [os.path.join(folder, name) for folder in folders] + [name]:
            try:
                return ImageFont.truetype(candidate, size)
            except OSError:
                pass
    try:
        return ImageFont.load_default(size=size)
    except TypeError:
        fail("Install Pillow 10.1 or newer with: python3 -m pip install -r requirements.txt")


def wrap(draw, text, fnt, width):
    lines, current = [], ""
    for word in text.split():
        if draw.textlength(word, font=fnt) > width:
            if current:
                lines.append(current)
                current = ""
            for ch in word:
                if current and draw.textlength(current + ch, font=fnt) > width:
                    lines.append(current)
                    current = ch
                else:
                    current += ch
            continue
        trial = word if not current else current + " " + word
        if current and draw.textlength(trial, font=fnt) > width:
            lines.append(current)
            current = word
        else:
            current = trial
    if current:
        lines.append(current)
    return lines or [""]


def draw_chart(rows, total, output, title):
    width, pad, bar_x = 1400, 52, 570
    ft, fs = font(True, 40), font(False, 21)
    fl, fc, ff = font(False, 21), font(True, 22), font(False, 17)
    scratch = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    titles = wrap(scratch, title, ft, width - 2 * pad)
    header = 100 + len(titles) * 50
    labels = [wrap(scratch, r["theme"], fl, 490) for r in rows]
    heights = [max(60, len(lines) * 28 + 22) for lines in labels]
    image = Image.new("RGB", (width, header + sum(heights) + 86), "white")
    draw = ImageDraw.Draw(image)

    y = 36
    for line in titles:
        draw.text((pad, y), line, font=ft, fill="#0f172a")
        y += 50
    draw.text((pad, y + 4), f"Number of leaders mentioning each theme, out of {total}. Each leader is counted once per theme.",
              font=fs, fill="#475569")
    draw.line([(pad, header - 12), (width - pad, header - 12)], fill="#e2e8f0", width=2)

    largest = max(r["count"] for r in rows)
    max_bar = width - pad - bar_x - draw.textlength(f"{total} of {total}", font=fc) - 28
    y = header
    for i, (r, lines, height) in enumerate(zip(rows, labels, heights)):
        if i % 2:
            draw.rectangle([(pad - 10, y), (width - pad + 10, y + height - 1)], fill="#f8fafc")
        ly = y + (height - len(lines) * 28) / 2
        for line in lines:
            draw.text((pad, ly), line, font=fl, fill="#1e293b")
            ly += 28
        middle = y + height / 2
        bar = r["count"] / largest * max_bar if largest else 0
        if bar > 0:
            draw.rectangle([(bar_x, middle - 15), (bar_x + bar, middle + 15)], fill="#3b82f6")
        draw.text((bar_x + bar + 14, middle), f'{r["count"]} of {total}', font=fc, fill="#0f172a", anchor="lm")
        y += height

    draw.line([(pad, y + 8), (width - pad, y + 8)], fill="#e2e8f0", width=2)
    draw.text((pad, y + 24), "Bars compare themes with each other. The labels show each count out of all included leaders.",
              font=ff, fill="#64748b")
    draw.text((pad, y + 48), "These counts show topics in the posts collected. A missing topic does not mean anyone ignores it.",
              font=ff, fill="#64748b")
    image.save(output, "PNG")


def main():
    parser = argparse.ArgumentParser(description="Make a PNG bar chart showing N of M leaders per theme.")
    parser.add_argument("predictions", help="Predictions CSV")
    parser.add_argument("leaders", help="Leaders CSV; every leader listed counts toward M")
    parser.add_argument("-o", "--output", default="my-chart.png", help="PNG file to write (default: my-chart.png)")
    parser.add_argument("--counts", help="Also write counts for every theme to this CSV file")
    parser.add_argument("--second", help="CSV with prediction_id and theme from a blind second coding")
    parser.add_argument("--exclude", action="append", default=[], metavar="HANDLE",
                        help="Leave out one leader to see how counts change; can be repeated")
    parser.add_argument("--min-leaders", type=int, default=1,
                        help="Draw only themes mentioned by at least this many leaders (default: 1)")
    parser.add_argument("--include-default-themes", action="store_true",
                        help="Include themes from themes.md that nobody mentioned")
    parser.add_argument("--custom-themes", action="store_true", help="Do not warn about theme names outside themes.md")
    parser.add_argument("--title", default="What these leaders predicted", help="Chart title")
    args = parser.parse_args()

    if args.min_leaders < 0:
        fail("--min-leaders cannot be negative.")
    if Path(args.output).suffix.lower() != ".png":
        fail("The output file must end in .png.")
    if args.counts and Path(args.counts).suffix.lower() != ".csv":
        fail("The --counts file must end in .csv.")
    inputs = {Path(p).resolve() for p in (args.predictions, args.leaders, args.second) if p}
    for out in (args.output, args.counts):
        if out and Path(out).resolve() in inputs:
            fail(f"Refusing to overwrite an input file: {out}")

    leaders = {}
    for row in read_csv(args.leaders, ["name", "handle"]):
        h = key(row["handle"])
        if not h or h in leaders:
            fail(f'{row["_line"]}: empty or duplicate handle {row["handle"]}.')
        leaders[h] = row["name"]

    predictions = read_csv(args.predictions, ["handle", "theme", "exact_quote", "post_url"])
    excluded = {key(h) for h in args.exclude}
    for h in sorted(excluded):
        if h not in leaders:
            fail(f"Cannot exclude {h}: that leader is not in {args.leaders}.")
    leaders = {h: n for h, n in leaders.items() if h not in excluded}
    if not leaders:
        fail("No leaders remain after excluding leaders.")

    defaults = known_themes()
    default_names = {norm(t): t for t in defaults}
    order = {norm(t): i for i, t in enumerate(defaults)}
    themes = {}

    def add_theme(name):
        k = norm(name)
        if k not in themes:
            themes[k] = {"theme": default_names.get(k, " ".join(name.split())), "leaders": []}
        return themes[k]

    if args.include_default_themes:
        for t in defaults:
            add_theme(t)

    ids, unmatched = {}, set()
    for p in predictions:
        h = key(p["handle"])
        if h not in leaders and h not in excluded:
            fail(f'{p["_line"]}: {p["handle"]} is not in {args.leaders}.')
        pid = p.get("prediction_id", "")
        if pid:
            if pid in ids:
                fail(f'{p["_line"]}: duplicate prediction_id {pid}.')
            ids[pid] = p
        if norm(p["theme"]) not in default_names:
            unmatched.add(p["theme"])
        if h not in excluded:
            t = add_theme(p["theme"])
            if h not in t["leaders"]:
                t["leaders"].append(h)

    if unmatched and not args.custom_themes:
        print("Note: these theme names are not in themes.md. Check the spelling, or use --custom-themes "
              "if you added them on purpose:", file=sys.stderr)
        for name in sorted(unmatched):
            print("  " + name, file=sys.stderr)

    for h, name in leaders.items():
        if not any(h in t["leaders"] for t in themes.values()):
            print(f"Note: {name} has no predictions but is still included in the total.", file=sys.stderr)

    all_rows = [
        {"theme": t["theme"], "count": len(t["leaders"]), "members": t["leaders"]}
        for k, t in sorted(themes.items(), key=lambda item: (-len(item[1]["leaders"]), order.get(item[0], len(order))))
    ]
    total = len(leaders)
    shown = [r for r in all_rows if r["count"] >= args.min_leaders]
    if not shown:
        fail("No themes to draw. Check the predictions file and --min-leaders.")

    comparison = []
    if args.second:
        if any(not p.get("prediction_id") for p in predictions):
            fail("--second needs a prediction_id on every row of the predictions file.")
        second = {}
        for row in read_csv(args.second, ["prediction_id", "theme"]):
            pid = row["prediction_id"]
            if pid in second or pid not in ids:
                fail(f'{row["_line"]}: duplicate or unknown prediction_id {pid}.')
            second[pid] = row["theme"]
        for pid, p in ids.items():
            if key(p["handle"]) in excluded:
                continue
            if pid not in second:
                fail(f"The second coding is missing {pid}.")
            comparison.append((pid, p["theme"], second[pid]))

    def leader_names(r):
        return "; ".join(leaders[h] for h in leaders if h in r["members"])

    try:
        draw_chart(shown, total, args.output, args.title)
        if args.counts:
            with open(args.counts, "w", encoding="utf-8", newline="") as f:
                writer = csv.writer(f)
                writer.writerow(["theme", "leader_count", "N of M", "leaders"])
                for r in all_rows:
                    writer.writerow([r["theme"], r["count"], f'{r["count"]} of {total}', leader_names(r)])
    except OSError as e:
        fail(f"Cannot write output: {e}")

    print(f"Leaders included: {total}")
    for r in all_rows:
        print(f'{r["count"]} of {total}  {r["theme"]}: {leader_names(r)}')
    print("\nThemes mentioned by each leader:")
    per_leader = [(sum(h in r["members"] for r in all_rows), h) for h in leaders]
    for n, h in sorted(per_leader, key=lambda item: -item[0]):
        print(f"{n}  {leaders[h]} ({h})")

    if args.second:
        mismatches = [c for c in comparison if norm(c[1]) != norm(c[2])]
        print(f"\nAgreement: {len(comparison) - len(mismatches)} of {len(comparison)} predictions matched.")
        for pid, first, second_theme in mismatches:
            print(f"  {pid}: first coding = {first}; second coding = {second_theme}")

    print(f"\nSaved chart: {args.output}")
    if args.counts:
        print(f"Saved counts: {args.counts}")


if __name__ == "__main__":
    main()
