# Modular typography scale generator.
import math

STEPS = [("caption", -2), ("small", -1), ("body", 0), ("h4", 1),
         ("h3", 2), ("h2", 3), ("h1", 4), ("display", 5)]

def scale_size(base_px, ratio, step):
    return base_px * (ratio ** step)

def px_to_rem(px, root_px=16):
    return px / root_px

def px_to_pt(px):
    return px * 72 / 96

def line_height(size_px, baseline=4):
    # Tighter leading for large text, looser for small text.
    factor = 1.5 if size_px < 20 else 1.35 if size_px < 32 else 1.15
    raw = size_px * factor
    return math.ceil(raw / baseline) * baseline

def letter_spacing(size_px):
    if size_px >= 40:
        return -0.02
    if size_px >= 24:
        return -0.01
    return 0.0

def build_scale(base_px=16, ratio=1.25):
    rows = []
    for name, step in STEPS:
        size = scale_size(base_px, ratio, step)
        rows.append({
            "name": name, "step": step, "px": round(size, 2),
            "rem": round(px_to_rem(size), 3), "pt": round(px_to_pt(size), 2),
            "line_height": line_height(size),
            "tracking_em": letter_spacing(size),
        })
    return rows

def validate(rows):
    sizes = [r["px"] for r in rows]
    assert sizes == sorted(sizes), "scale must increase"
    assert all(r["line_height"] >= r["px"] for r in rows)
    return True

def css_variables(rows):
    lines = [":root {"]
    for r in rows:
        lines.append(f"  --text-{r['name']}: {r['rem']}rem;")
        lines.append(f"  --leading-{r['name']}: {r['line_height']}px;")
    lines.append("}")
    return "\n".join(lines)

def print_table(rows):
    print(f"{'name':<10} {'px':>8} {'rem':>7} {'pt':>7} {'leading':>8} {'tracking':>9}")
    for r in rows:
        print(f"{r['name']:<10} {r['px']:>8} {r['rem']:>7} {r['pt']:>7} "
              f"{r['line_height']:>8} {r['tracking_em']:>8}em")

def main():
    for ratio, label in [(1.2, "Minor third"), (1.25, "Major third"), (1.333, "Perfect fourth")]:
        rows = build_scale(16, ratio)
        validate(rows)
        print(f"\n{label} (ratio {ratio}, base 16px)")
        print_table(rows)
    print("\nCSS for Major third:")
    print(css_variables(build_scale(16, 1.25)))

if __name__ == "__main__":
    main()
