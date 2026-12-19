from pathlib import Path
import matplotlib.pyplot as plt

OUT = Path(__file__).parents[2] / "report" / "figure" / "figure_3_supplier_route.png"
fig, ax = plt.subplots(figsize=(12, 4.8), dpi=180)
ax.axis("off")
blue = "#1F4E79"
boxes = [
    (0.5, 2.25, "epichlorohydrin\nClCC1CO1", "Sigma-Aldrich 45340"),
    (0.5, 0.65, "1-naphthol\nOc1cccc2ccccc12", "ZINC"),
    (4.55, 1.45, "1-naphthyl glycidyl ether\nC1OC1COc1cccc2ccccc12", "in situ intermediate"),
    (8.55, 2.25, "isopropylamine\nCC(C)N", "ZINC"),
    (8.55, 0.65, "propranolol\nCC(C)NCC(O)COc1cccc2ccccc12", "final product"),
]
for x, y, label, note in boxes:
    ax.text(x, y, label, ha="center", va="center", fontsize=10, color=blue,
            bbox=dict(boxstyle="round,pad=0.7", fc="#EAF1F8", ec=blue, lw=1.5))
    ax.text(x, y - 0.62, note, ha="center", va="center", fontsize=8, color="#4B6380")
ax.annotate("1단계: glycidyl aryl ether 형성", xy=(3.55, 1.65), xytext=(1.95, 2.9),
            arrowprops=dict(arrowstyle="-|>", color=blue, lw=2), ha="center", color=blue, fontsize=9)
ax.annotate("2단계: epoxide 아민 개환", xy=(7.55, 1.65), xytext=(6.15, 2.9),
            arrowprops=dict(arrowstyle="-|>", color=blue, lw=2), ha="center", color=blue, fontsize=9)
ax.set_xlim(-0.4, 11.2); ax.set_ylim(-0.2, 3.8)
fig.savefig(OUT, bbox_inches="tight", pad_inches=0.15)
plt.close(fig)
