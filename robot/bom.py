"""
Bill of Materials generator.

Run:  python -m robot.bom
Outputs a formatted table to stdout and saves bom.csv.
"""
import csv, io
from dataclasses import dataclass, field
from typing import List


@dataclass
class BomLine:
    qty:         int
    description: str
    part_number: str
    supplier:    str
    unit_cost:   float          # USD estimate
    notes:       str = ""

    @property
    def total_cost(self) -> float:
        return self.qty * self.unit_cost


BOM: List[BomLine] = [
    # ── Actuators ────────────────────────────────────────────────────────
    BomLine(12,  "MG996R Metal Gear Servo",
            "MG996R",       "Amazon/AliExpress", 8.50,
            "3 per leg × 4 legs"),

    # ── Fasteners ────────────────────────────────────────────────────────
    BomLine(60,  "M3×8 mm Socket Cap Screw (stainless)",
            "M3×8-SHCS",    "McMaster / Amazon",  0.08,
            "Servo flanges to brackets (4 per servo × 12 + spares)"),
    BomLine(20,  "M3×12 mm Socket Cap Screw (stainless)",
            "M3×12-SHCS",   "McMaster / Amazon",  0.09,
            "Shoulder bracket to body side wall"),
    BomLine(16,  "M3×16 mm Socket Cap Screw (stainless)",
            "M3×16-SHCS",   "McMaster / Amazon",  0.10,
            "Body front/rear join + misc"),
    BomLine(8,   "M4×20 mm Socket Cap Screw (stainless)",
            "M4×20-SHCS",   "McMaster / Amazon",  0.12,
            "Body half joining bolts"),
    BomLine(80,  "M3 Heat-Set Insert (OD 4.5 mm, L 6 mm)",
            "M3-HSI-4.5×6", "CNC Kitchen / Amazon", 0.07,
            "All threaded interfaces in printed parts"),
    BomLine(8,   "M4 Heat-Set Insert (OD 5.6 mm, L 8 mm)",
            "M4-HSI-5.6×8", "CNC Kitchen / Amazon", 0.10,
            "Body half joining inserts"),
    BomLine(48,  "M2.5×6 mm Socket Cap Screw (stainless)",
            "M2.5×6-SHCS",  "McMaster / Amazon",  0.07,
            "Servo horn to leg attachment (4 per joint × 12)"),

    # ── Servo accessories ────────────────────────────────────────────────
    BomLine(12,  "MG996R Round Servo Horn (4-arm)",
            "SH-MG996R-4A", "Amazon/AliExpress",  1.20,
            "One per servo – must match spline"),

    # ── Electronics (placeholders – finalize when controller chosen) ─────
    BomLine(1,   "Controller board (Raspberry Pi 4 or ESP32 – TBD)",
            "TBD",          "TBD",               35.00,
            "High-level gait control"),
    BomLine(1,   "PCA9685 16-ch PWM servo driver",
            "PCA9685",      "Adafruit / Amazon",   6.00,
            "Drives all 12 servos via I²C"),
    BomLine(1,   "3S LiPo battery 2200 mAh (11.1 V)",
            "3S-2200",      "HobbyKing / Amazon", 22.00,
            "~25 min runtime estimate"),
    BomLine(1,   "LiPo balance charger",
            "IMAX-B6",      "Amazon/HobbyKing",   25.00,
            "Essential for LiPo safety"),
    BomLine(1,   "XT60 connector pair",
            "XT60",         "Amazon",              1.50,
            "Battery main connector"),
    BomLine(1,   "5V 5A BEC / buck converter",
            "BEC-5V5A",     "Amazon",              6.00,
            "Power logic board from LiPo"),
    BomLine(1,   "6V 10A BEC / buck converter",
            "BEC-6V10A",    "Amazon",              8.00,
            "Power servos (MG996R rated 4.8–7.2 V)"),
    BomLine(12,  "Servo extension cable 30 cm",
            "SRV-EXT-30",   "Amazon",              0.80,
            "Routing wires through body"),
    BomLine(1,   "Power distribution board / terminal block",
            "PDB-MINI",     "Amazon",              4.00,
            ""),

    # ── 3-D printed parts ────────────────────────────────────────────────
    BomLine(1,   "Body – front half (print file: body_front.stl)",
            "PRINT",        "Self",               0.0,
            "~175 g PLA/PETG"),
    BomLine(1,   "Body – rear half  (print file: body_rear.stl)",
            "PRINT",        "Self",               0.0,
            "~175 g PLA/PETG"),
    BomLine(4,   "Shoulder bracket  (print file: shoulder.stl)",
            "PRINT",        "Self",               0.0,
            "~45 g each"),
    BomLine(4,   "Hip link          (print file: hip_link.stl)",
            "PRINT",        "Self",               0.0,
            "~30 g each"),
    BomLine(4,   "Upper leg         (print file: upper_leg.stl)",
            "PRINT",        "Self",               0.0,
            "~35 g each"),
    BomLine(4,   "Lower leg         (print file: lower_leg.stl)",
            "PRINT",        "Self",               0.0,
            "~30 g each"),
    BomLine(4,   "Foot              (print file: foot.stl)",
            "PRINT",        "Self",               0.0,
            "~10 g each – consider TPU for grip"),
]


def print_bom() -> None:
    col_w = [5, 46, 20, 22, 10, 10]
    headers = ["Qty", "Description", "Part #", "Supplier", "Unit $", "Total $"]

    def row(cells):
        return "  ".join(str(c).ljust(w) for c, w in zip(cells, col_w))

    sep = "─" * sum(col_w + [2] * len(col_w))
    print("\n" + sep)
    print(row(headers))
    print(sep)

    categories = [
        ("Actuators",          lambda l: l.part_number in ["MG996R", "SH-MG996R-4A"]),
        ("Fasteners",          lambda l: any(x in l.part_number for x in ["SHCS", "HSI"])),
        ("Electronics",        lambda l: l.part_number not in ["PRINT", "MG996R", "SH-MG996R-4A"]
                                          and not any(x in l.part_number for x in ["SHCS", "HSI"])),
        ("3-D Printed Parts",  lambda l: l.part_number == "PRINT"),
    ]

    grand_total = 0.0
    for cat_name, predicate in categories:
        lines = [l for l in BOM if predicate(l)]
        if not lines:
            continue
        print(f"\n  {cat_name}")
        for l in lines:
            total = l.total_cost
            grand_total += total
            print(row([l.qty, l.description[:45], l.part_number[:19],
                        l.supplier[:21],
                        f"${l.unit_cost:.2f}", f"${total:.2f}"]))

    print(sep)
    print(row(["", "ESTIMATED TOTAL (USD)", "", "", "", f"${grand_total:.2f}"]))
    print(sep + "\n")
    print("  * Prices are approximate (2024 consumer market).")
    print("  * 3-D printed part costs depend on filament and print settings.")
    print("  * Controller and battery cost depends on availability.\n")


def save_csv(path: str = "bom.csv") -> None:
    with open(path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["Qty", "Description", "Part Number", "Supplier",
                    "Unit Cost (USD)", "Total Cost (USD)", "Notes"])
        for l in BOM:
            w.writerow([l.qty, l.description, l.part_number, l.supplier,
                        f"{l.unit_cost:.2f}", f"{l.total_cost:.2f}", l.notes])
    print(f"Saved {path}")


if __name__ == "__main__":
    print_bom()
    save_csv()
