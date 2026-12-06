"""Build the README's accessible vector illustrations with standard Python."""
import csv
from html import escape
from pathlib import Path
from granada_ceiling import QUOTE

ROOT = Path(__file__).resolve().parent
BLUE = "#176994"
ORANGE = "#a44816"
INK = "#173246"


def rows(name):
    with (ROOT / "results" / name).open() as f:
        return list(csv.DictReader(f))


def label(x, y, value, size=19, anchor="start", color=INK):
    return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" '
            f'fill="{color}">{escape(value)}</text>')


def rect(x, y, width, height, color):
    return f'<rect x="{x}" y="{y}" width="{width}" height="{height}" fill="{color}"/>'


def save(name, title, height, elements):
    directory = ROOT / "figures"
    directory.mkdir(exist_ok=True)
    content = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 {height}" '
               f'role="img" aria-labelledby="title" font-family="sans-serif">',
               f'<title id="title">{escape(title)}</title>', rect(0, 0, 720, height, "white"),
               label(18, 32, title, 22), *elements, "</svg>"]
    (directory / f"{name}.svg").write_text("\n".join(content) + "\n", encoding="utf-8")


def money_flow():
    bill, solar_bill = 100, 70  # synthetic classroom example, dollars
    saved = bill - solar_bill
    partner = saved * .70
    parts = [label(360, 73, "Company buys panels → school uses solar electricity", anchor="middle"),
             label(360, 113, f"Utility bill falls from ${bill} to ${solar_bill}", anchor="middle"),
             label(360, 149, f"${saved} saved this month", anchor="middle"),
             '<path d="M345 161 L188 189 M375 161 L532 189" fill="none" stroke="#637b89" stroke-width="3"/>',
             label(180, 217, f"Company receives ${partner:.0f}", anchor="middle", color=BLUE),
             label(540, 217, f"School keeps ${saved-partner:.0f}", anchor="middle", color=ORANGE)]
    save("money-flow", "Synthetic example • Where the money goes", 240, parts)


def granada():
    scale = .017
    start = 205
    x = start + QUOTE * scale
    parts = [label(x, 64, f"€{QUOTE:,} price", 17, "middle")]
    for index, row in enumerate(rows("granada-ceilings.csv")):
        value = float(row["max_price_eur"])
        y = 84 + index * 42
        parts.extend([label(14, y+17, row["profile"].capitalize(), 16),
                      rect(start, y, value*scale, 22, BLUE),
                      label(start + value*scale + 7, y+17, f"€{value:,.0f}", 16)])
    parts.append(f'<path d="M{x} 71 v135" stroke="#202020" stroke-width="2" stroke-dasharray="4 3"/>')
    save("granada-prices", "Modeled • Most the company can pay upfront", 217, parts)


def midd_west():
    data = rows("midd-west.csv")
    zero, scale = 322, .003
    parts = [label(zero, 67, "Projected grid-only cost", 16, "middle"),
             rect(zero-1, 73, 2, 108, INK)]
    for y, name, row in [(89, "Without certificates", data[0]), (143, "With certificates", data[-1])]:
        diff = int(row["net_savings_vs_projection_usd"])
        width = abs(diff) * scale
        x = zero if diff > 0 else zero - width
        parts.extend([label(15, y+16, name, 16), rect(x, y, width, 20, BLUE if diff > 0 else ORANGE),
                      label(x + width / 2, y+39, f"${abs(diff):,} {'cheaper' if diff > 0 else 'costlier'}", 16, "middle")])
    save("midd-west", "Reported payments • Midd-West school district", 200, parts)


if __name__ == "__main__":
    money_flow()
    granada()
    midd_west()
