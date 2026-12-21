"""Render the conceptual method figures as vector PDFs and 300 dpi PNGs."""
import os
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, FancyArrowPatch, PathPatch, Rectangle
from matplotlib.path import Path as MplPath
from matplotlib.text import Text

OUT = Path(__file__).resolve().parent.parent
INK = "#1b1d1f"
MUTED = "#454b50"
RULE = "#9aa0a3"
ACCENT = "#e9eff2"
TEXT_WIDTH = 6.9 * 72.0  # elsarticle preprint 11 pt, 0.8 in margins

mpl.rcParams.update({
    "font.family": "serif",
    "font.serif": ["cmr10"],
    "mathtext.fontset": "cm",
    "axes.formatter.use_mathtext": True,
    "axes.unicode_minus": False,
    "pdf.fonttype": 42,
})


def page(height, width=TEXT_WIDTH, xlim=None):
    fig = plt.figure(figsize=(width / 72, height / 72))
    ax = fig.add_axes((0, 0, 1, 1))
    ax.set_xlim(*(xlim if xlim is not None else (0, width)))
    ax.set_ylim(0, height)
    ax.set_axis_off()
    return fig, ax


def label(ax, x, y, text, size=8, color=INK, weight="normal", align="left",
          **kwargs):
    return ax.text(x, y, text, fontsize=size, color=color, weight=weight,
                   ha=align, va="center", linespacing=1.22, **kwargs)


def line(ax, points, color=INK, width=0.85, style="-"):
    x, y = zip(*points)
    ax.plot(x, y, color=color, lw=width, ls=style, solid_capstyle="round")


def arrow(ax, start, end, color=INK, width=0.85):
    ax.add_patch(FancyArrowPatch(start, end, arrowstyle="-|>", mutation_scale=7.5,
                                shrinkA=0, shrinkB=0, lw=width,
                                color=color))


def panel(ax, x, y, title, right):
    label(ax, x, y, title, size=8.8, weight="normal")
    line(ax, [(x, y - 10), (right, y - 10)], RULE, 0.65)


def block(ax, left, bottom, width, height, title, detail=None, *, accent=False,
          title_size=8.0, detail_size=7.5, leading=11.0):
    lines = [(title, title_size, INK)]
    if detail:
        lines.append((detail, detail_size, INK))
    box(ax, left, bottom, width, height, lines, accent=accent, leading=leading)


def box(ax, left, bottom, width, height, lines, *, accent=False, leading=11.0):
    face = ACCENT if accent else "white"
    patch = Rectangle((left, bottom), width, height, facecolor=face,
                      edgecolor=INK, lw=0.75)
    patch._is_block = True
    ax.add_patch(patch)
    cx = left + width / 2
    cy = bottom + height / 2
    top = cy + (len(lines) - 1) * leading / 2
    for i, (text, size, color) in enumerate(lines):
        label(ax, cx, top - i * leading, text, size, color=color, align="center")


def save(fig, name):
    if os.environ.get("CHECK_LAYOUT") == "1":
        check_layout(fig, name)
    fig.savefig(OUT / f"{name}.pdf",
                metadata={"CreationDate": None, "ModDate": None})
    fig.savefig(OUT / f"{name}.png", dpi=300)
    plt.close(fig)


def check_layout(fig, name):
    """Report text boxes leaving the canvas, overlapping, or leaving blocks."""
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    width, height = fig.bbox.width, fig.bbox.height
    texts = [t for t in fig.findobj(Text)
             if t.get_visible() and t.get_text().strip()]
    bboxes = [t.get_window_extent(renderer) for t in texts]
    outside = 0
    for bb in bboxes:
        if (bb.x0 < -0.5 or bb.y0 < -0.5 or
                bb.x1 > width + 0.5 or bb.y1 > height + 0.5):
            outside += 1
    overlaps = 0
    for i, a in enumerate(bboxes):
        for b in bboxes[i + 1:]:
            dx = min(a.x1, b.x1) - max(a.x0, b.x0)
            dy = min(a.y1, b.y1) - max(a.y0, b.y0)
            if dx > 0 and dy > 0 and dx * dy > 1.0:
                overlaps += 1
    outside_patch = 0
    for t, bb in zip(texts, bboxes):
        ax = t.axes
        if ax is None:
            continue
        cx, cy = 0.5 * (bb.x0 + bb.x1), 0.5 * (bb.y0 + bb.y1)
        for patch in ax.patches:
            if not getattr(patch, "_is_block", False):
                continue
            pb = patch.get_window_extent(renderer)
            if pb.x0 <= cx <= pb.x1 and pb.y0 <= cy <= pb.y1:
                if (bb.x0 < pb.x0 - 0.01 or bb.x1 > pb.x1 + 0.01 or
                        bb.y0 < pb.y0 - 0.01 or bb.y1 > pb.y1 + 0.01):
                    outside_patch += 1
    print(f"[layout] {name}: texts={len(texts)} "
          f"outside_canvas={outside} overlapping_pairs={overlaps} "
          f"outside_containing_patch={outside_patch}")
    if outside or overlaps or outside_patch:
        raise AssertionError(
            f"layout check failed for {name}: {outside} outside canvas, "
            f"{overlaps} overlapping pairs, {outside_patch} outside patches")
    return outside, overlaps, outside_patch


def node(ax, x, y):
    ax.add_patch(Circle((x, y), 1.6, color=INK))


def transistor(ax, y):
    # Simplified n-channel symbol, with the body tied to the source.
    line(ax, [(53, y + 13), (53, y + 9), (46, y + 9), (46, y + 5)])
    line(ax, [(46, y + 2), (46, y - 2)])
    line(ax, [(46, y - 5), (46, y - 9), (53, y - 9), (53, y - 13)])
    line(ax, [(53, y - 9), (53, y)])
    arrow(ax, (53, y), (46, y), INK, width=0.7)
    line(ax, [(41, y + 8), (41, y - 8)])
    line(ax, [(33, y), (41, y)])
    node(ax, 53, y - 9)


def circuit(ax):
    # Geometry follows the supplied synchronous buck schematic.
    line(ax, [(15, 173), (15, 243), (53, 243), (53, 241)])
    ax.add_patch(Circle((15, 165), 8, fill=False, edgecolor=INK, lw=0.85))
    line(ax, [(12.6, 168), (17.4, 168)])
    line(ax, [(15, 165.6), (15, 170.4)])
    line(ax, [(12.6, 162), (17.4, 162)])
    line(ax, [(15, 157), (15, 145), (179, 145)])
    line(ax, [(15, 145), (15, 140)])
    for y, width in [(140, 10), (137.5, 6.5), (135, 3)]:
        line(ax, [(15 - width / 2, y), (15 + width / 2, y)])
    transistor(ax, 228)
    transistor(ax, 175)
    line(ax, [(53, 215), (53, 188)])
    line(ax, [(53, 162), (53, 145)])
    line(ax, [(53, 201), (79, 201)])
    x = np.linspace(0, np.pi, 20)
    for start in [79, 86, 93, 100]:
        line(ax, zip(start + 7 * x / np.pi, 201 + 4.8 * np.sin(x)))
    line(ax, [(107, 201), (117, 201)])
    ax.add_patch(Rectangle((117, 198), 18, 6, fill=False, edgecolor=INK, lw=0.85))
    line(ax, [(135, 201), (179, 201), (179, 176)])
    ax.add_patch(Rectangle((176, 158), 6, 18, fill=False, edgecolor=INK, lw=0.85))
    line(ax, [(179, 158), (179, 145)])
    line(ax, [(148, 201), (148, 184)])
    line(ax, [(143, 184), (153, 184)])
    line(ax, [(143, 180), (153, 180)])
    line(ax, [(148, 180), (148, 167)])
    ax.add_patch(Rectangle((145, 154), 6, 13, fill=False, edgecolor=INK, lw=0.85))
    line(ax, [(148, 154), (148, 145)])
    for x, y in [(53, 201), (53, 145), (148, 201), (148, 145), (179, 201), (179, 145)]:
        node(ax, x, y)
    label(ax, 23, 155, r"$V_{\mathrm{in}}$", size=8.5)
    label(ax, 58, 232, r"$Q_1$ ($R_{\mathrm{ds},1}$)", size=8.5)
    label(ax, 58, 176, r"$Q_2$ ($R_{\mathrm{ds},2}$)", size=8.5)
    label(ax, 94, 211, r"$L_{\mathrm{out}}$", size=8.5, align="center")
    label(ax, 127, 211, r"$\mathrm{ESR}_L$", size=8.5, align="center")
    label(ax, 184, 211, r"$v_o$", size=8.5, align="right")
    label(ax, 140, 181, r"$C_{\mathrm{out}}$", size=8.2, align="right")
    label(ax, 140, 160, r"$\mathrm{ESR}_C$", size=8.2, align="right")
    label(ax, 186, 168, r"$R_{\mathrm{out}}$ (unknown, $2$ to $8\,\Omega$; nominal $4\,\Omega$)",
          size=8.2)
    # Complementary PWM excitation applied to both gate terminals.
    brace = MplPath(
        [(32.8, 228), (31.7, 228), (31.7, 227), (31.7, 225.5),
         (31.7, 203.5), (31.7, 202.2), (31.0, 201.5), (29.8, 201.5),
         (31.0, 201.5), (31.7, 200.8), (31.7, 199.5),
         (31.7, 177.5), (31.7, 176), (31.7, 175), (32.8, 175)],
        [MplPath.MOVETO, MplPath.CURVE4, MplPath.CURVE4, MplPath.CURVE4,
         MplPath.LINETO, MplPath.CURVE4, MplPath.CURVE4, MplPath.CURVE4,
         MplPath.CURVE4, MplPath.CURVE4, MplPath.CURVE4,
         MplPath.LINETO, MplPath.CURVE4, MplPath.CURVE4, MplPath.CURVE4])
    ax.add_patch(PathPatch(brace, facecolor="none", edgecolor=INK, lw=0.7))
    label(ax, 23.2, 201.5, "PWM, duty\n$D+\\delta d$", size=7.0,
          align="center", rotation=90)
    label(ax, 6, 125, r"FRA input $\delta d$  /  measured output $v_o$, $G_{vd}(j\omega)$",
          size=8.0)


def draw_circuit():
    height = 158.4  # 2.2 in
    y_lo, y_hi = 116.0, 254.0
    x_lo, x_hi = 0.0, 306.0
    scale = height / (y_hi - y_lo)
    fig, ax = page(height, width=(x_hi - x_lo) * scale, xlim=(x_lo, x_hi))
    ax.set_ylim(y_lo, y_hi)
    circuit(ax)
    save(fig, "fig01_buck_circuit")


def draw_method_overview():
    height = 362.0  # 5.03 in
    fig, ax = page(height)

    # ---------------------------------------------------------------- panel A
    panel(ax, 8, 350, "A. Training (healthy sweeps only)", 488.8)

    # Anchor branch (frozen Cartesian conversion and standardization).
    block(ax, 8, 290, 72, 28, "Healthy spectrum", r"$H_i(j\omega)$")
    block(ax, 92, 290, 94, 28, "Cartesian + standardize",
          "frozen, shared", title_size=8.0, detail_size=7.1, leading=10.5)
    block(ax, 196, 292, 40, 24, r"$\mathbf{X}_i$")
    arrow(ax, (80, 304), (92, 304))
    arrow(ax, (186, 304), (196, 304))

    # Positive branch from X_i (inherits the same frozen standardization).
    block(ax, 92, 242, 94, 28, "Jitter + scaling",
          "on frozen standardized view", title_size=7.8, detail_size=6.7,
          leading=10.5)
    block(ax, 196, 244, 40, 24, r"$\mathbf{X}_i^{+}$")
    arrow(ax, (186, 256), (196, 256))
    line(ax, [(216, 292), (216, 281), (146, 281)])
    arrow(ax, (146, 281), (146, 270))

    # Negative branch from H_i, before standardization.
    box(ax, 26, 187, 88, 38, [
        (r"Multiply by $\Gamma_{\alpha}$", 7.9, INK),
        ("nominal-load SSA ratio", 7.5, INK),
        (r"at $4\,\Omega$", 7.5, INK),
    ], leading=11.0)
    block(ax, 120, 191, 70, 30, "Cartesian +",
          "standardize (frozen)", title_size=7.6, detail_size=6.7,
          leading=10.5)
    block(ax, 196, 194, 40, 24, r"$\mathbf{X}_i^{-}$")
    line(ax, [(16, 290), (16, 206)])
    arrow(ax, (16, 206), (26, 206))
    arrow(ax, (114, 206), (120, 206))
    arrow(ax, (190, 206), (196, 206))

    # Shared encoder f and projection p; the decoder is fed from h = f(X),
    # before the projection head and l2 normalization.
    box(ax, 252, 190, 72, 134, [
        (r"Shared encoder $f$", 8.0, INK),
        (r"$\mathbf{h}=f(\mathbf{X})$", 7.4, INK),
        (r"shared weights", 7.0, MUTED),
    ], accent=True, leading=14.0)
    box(ax, 332, 190, 52, 134, [
        (r"Projection $p$", 7.6, INK),
        (r"$+\,\ell_2$ norm", 7.3, INK),
        (r"shared weights", 7.0, MUTED),
    ], accent=True, leading=14.0)
    arrow(ax, (236, 304), (252, 304))
    arrow(ax, (236, 256), (252, 256))
    arrow(ax, (236, 206), (252, 206))
    for y in [304, 256, 206]:
        arrow(ax, (324, y), (332, y))

    # Contrastive loss.
    box(ax, 414, 190, 75, 134, [
        ("Contrastive loss", 8.4, INK),
        (r"pull $\mathbf{z}_i$ and", 7.8, INK),
        (r"$\mathbf{z}_i^{+}$ together;", 7.8, INK),
        (r"push $\mathbf{z}_i^{-}$ away", 7.8, INK),
    ], accent=True, leading=12.0)
    z_texts = [r"$\mathbf{z}_i$", r"$\mathbf{z}_i^{+}$", r"$\mathbf{z}_i^{-}$"]
    for y, z_text in zip([304, 256, 206], z_texts):
        arrow(ax, (384, y), (414, y))
        label(ax, 399, y, z_text, size=8.4, align="center",
              bbox=dict(facecolor="white", edgecolor="none", pad=0.8))

    # Reconstruction branch from the anchor h_i.
    block(ax, 240, 146, 112, 28, r"Decoder $g$",
          r"from anchor $\mathbf{h}_i$ only", title_size=8.0,
          detail_size=7.2, leading=10.5)
    block(ax, 364, 146, 125, 28, "Reconstruction loss",
          r"$\mathrm{MSE}(\mathbf{X}_i,\widehat{\mathbf{X}}_i)$")
    arrow(ax, (288, 190), (288, 174))
    label(ax, 294, 183, r"$\mathbf{h}_i$", size=7.8)
    arrow(ax, (352, 160), (364, 160))

    # ---------------------------------------------------------------- panel B
    panel(ax, 8, 132,
          "B. Calibration and detection (decoder and generator discarded)",
          488.8)
    label(ax, 488.8, 140,
          "Encode: Cartesian + frozen standardization, then",
          size=7.6, color=MUTED, align="right")
    label(ax, 488.8, 129.5,
          r"$\mathbf{z}=p(f(\mathbf{X}))/\|p(f(\mathbf{X}))\|_2$",
          size=7.6, color=MUTED, align="right")

    for bottom, y, title in [
        (85, 99, "Healthy training spectra"),
        (47, 61, "Healthy validation spectra"),
        (9, 23, "New spectrum"),
    ]:
        block(ax, 8, bottom, 120, 28, title)
        block(ax, 140, bottom, 64, 28, "Encode")
        arrow(ax, (128, y), (140, y))

    block(ax, 218, 85, 144, 28, "Reference bank of embeddings")
    arrow(ax, (204, 99), (218, 99))

    block(ax, 232, 47, 148, 28, "Mean distance to", "5 nearest references")
    block(ax, 232, 9, 148, 28, "Mean distance to",
          r"5 nearest in the same bank: $a(\mathbf{X})$")
    arrow(ax, (204, 61), (232, 61))
    arrow(ax, (204, 23), (232, 23))

    # The reference bank feeds both the calibration score and a(X). The
    # query-score arrow runs around the right and bottom margins so that it
    # crosses no other edge.
    arrow(ax, (290, 85), (290, 75))
    line(ax, [(362, 99), (484, 99), (484, 4.5), (300, 4.5)])
    arrow(ax, (300, 4.5), (300, 9))

    block(ax, 394, 47, 84, 28, r"Threshold $\tau$ =", "97.5th percentile")
    arrow(ax, (380, 61), (394, 61))
    block(ax, 394, 9, 84, 28, "Alarm if", r"$a(\mathbf{X})>\tau$",
          accent=True)
    arrow(ax, (380, 23), (394, 23))
    # Threshold tau enters the alarm decision.
    arrow(ax, (442, 47), (442, 37))

    save(fig, "fig_method_overview")


def draw_overview():
    fig, ax = page(279, width=516)
    panel(ax, 6, 265, "(a) Synchronous buck converter", 205)
    panel(ax, 221, 265, "(b) Spectral augmentation", 510)
    circuit(ax)

    block(ax, 221, 177, 79, 29, "Healthy sweep", r"$H_i(j\omega)$")
    line(ax, [(300, 191.5), (315, 191.5)])
    line(ax, [(315, 148), (315, 233)])
    node(ax, 315, 191.5)
    views = [
        (233, "Identity", r"$H_i$", "Anchor"),
        (191.5, "Jitter and scaling", r"$H_i^+$", "Positive view"),
        (148, r"Multiply by $\Gamma_{\alpha}$",
         r"$H_i^-=H_i\Gamma_{\alpha}$", "Synthetic fault view"),
    ]
    for y, operation, spectrum, role in views:
        arrow(ax, (315, y), (424, y))
        label(ax, 375, y + 8, operation, 8.3, align="center")
        label(ax, 431, y + 2, spectrum, 9.2)
        label(ax, 431, y - 10, role, 7.7, MUTED)
    label(ax, 221, 122, r"SSA ratio $\Gamma_{\alpha}$ evaluated at the nominal $4\,\Omega$ load.",
          8.0)
    label(ax, 221, 108, "Positive perturbations act on standardized real and imaginary parts.", 8.0)

    panel(ax, 6, 89, "(c) Anomaly scoring and calibration", 510)
    block(ax, 6, 41, 73, 28, "Query spectrum", r"$\mathbf{X}$")
    arrow(ax, (79, 55), (94, 55))
    block(ax, 94, 41, 116, 28, "Encoder and projection",
          r"$\mathbf{z}=p(f(\mathbf{X}))$")
    arrow(ax, (210, 55), (225, 55))
    block(ax, 225, 41, 126, 28, r"5-NN score $a(\mathbf{X})$",
          r"Mean of five $\ell_2$ distances", accent=True)
    arrow(ax, (351, 55), (366, 55))
    block(ax, 366, 41, 144, 28, "Anomaly decision",
          r"Flag if $a(\mathbf{X})>\tau$")
    arrow(ax, (288, 27), (288, 41))
    label(ax, 288, 19, "Healthy training embeddings", 8.0, align="center")
    arrow(ax, (438, 29), (438, 41))
    label(ax, 438, 21, "Healthy validation scores", 8.0, align="center")
    label(ax, 438, 10, r"$\tau$ is their 97.5th percentile", 7.8, align="center")
    save(fig, "fig01_system_and_carla_framework")


def draw_architecture():
    fig, ax = page(222, width=516)
    panel(ax, 6, 209, "(a) Shared encoder", 156)
    panel(ax, 183, 209, "(b) Reconstruction", 330)
    panel(ax, 359, 209, "(c) Contrastive projection", 510)

    # The attention stack is drawn once and annotated with its two widths.
    label(ax, 81, 17, r"$\mathbf{X}_i,\;\mathbf{X}_i^+,\;\mathbf{X}_i^-\in\mathbb{R}^{101\times2}$",
          9, align="center")
    arrow(ax, (81, 26), (81, 33))
    block(ax, 6, 33, 150, 25, "Linear input projection", "Sinusoidal position encoding")
    arrow(ax, (81, 58), (81, 68))
    ax.add_patch(Rectangle((6, 64), 150, 77, fill=False, edgecolor=RULE, lw=0.7))
    block(ax, 14, 68, 134, 24, "Four-head self-attention", "Residual and layer norm", accent=True)
    arrow(ax, (81, 92), (81, 100))
    block(ax, 14, 100, 134, 24, "Position-wise feed-forward", "Residual and layer norm")
    label(ax, 81, 132, "Two blocks, widths 64 and 128", 7.9, align="center")
    arrow(ax, (81, 141), (81, 149))
    block(ax, 6, 149, 150, 22, "Mean pooling + linear projection")
    arrow(ax, (81, 171), (81, 180))
    block(ax, 45, 180, 72, 17, r"$\mathbf{h}\in\mathbb{R}^{128}$")

    # The decoder receives only the anchor representation. All views use p.
    line(ax, [(117, 188.5), (434.5, 188.5)])
    node(ax, 256.5, 188.5)
    arrow(ax, (256.5, 188.5), (256.5, 153))
    arrow(ax, (434.5, 188.5), (434.5, 153))
    label(ax, 263, 173, "Anchor only", 8)
    label(ax, 441, 173, "All views", 8)

    block(ax, 183, 123, 147, 30, "Self-attention decoder",
          "Two blocks, widths 128 and 64", accent=True)
    arrow(ax, (256.5, 123), (256.5, 105))
    block(ax, 183, 77, 147, 28, "Reconstructed spectrum",
          r"$\widehat{\mathbf{X}}_i\in\mathbb{R}^{101\times2}$")
    arrow(ax, (256.5, 77), (256.5, 56))
    label(ax, 256.5, 46, "Reconstruction loss", 8.4, weight="medium", align="center")
    label(ax, 256.5, 31, r"$\mathrm{MSE}(\mathbf{X}_i,\widehat{\mathbf{X}}_i)$",
          8.7, align="center")

    projection_layers = [
        (136, "Linear (128)", True),
        (109, "Batch normalization + ReLU", False),
        (82, "Linear (128)", True),
        (55, r"$\ell_2$ normalization", False),
    ]
    for bottom, title, accent in projection_layers:
        block(ax, 359, bottom, 151, 17, title, accent=accent)
        arrow(ax, (434.5, bottom), (434.5, bottom - 10))
    label(ax, 434.5, 37, r"$\mathbf{z}_i,\;\mathbf{z}_i^+,\;\mathbf{z}_i^-$",
          9.2, align="center")
    arrow(ax, (434.5, 28), (434.5, 21))
    label(ax, 434.5, 12, r"Contrastive loss $\mathcal{L}_{\mathrm{c}}$",
          8.4, weight="medium", align="center")
    save(fig, "fig03_carla_transformer_architecture")


def draw_architecture_overview():
    height = 270.0  # 3.75 in
    fig, ax = page(height)
    panel(ax, 8, 260,
          r"Contrastive self-attention autoencoder: encoder $f$, "
          r"projection head $p$, decoder $g$", 488.8)

    # ---------------------------------------------------------------- encoder f
    top, bottom = 244.0, 198.0
    mid = 0.5 * (top + bottom)
    box(ax, 13.4, bottom, 54, top - bottom, [
        ("Input", 7.6, INK),
        (r"$\mathbf{X}$", 8.0, INK),
        (r"$101\times2$", 7.0, INK),
    ], leading=10.5)
    box(ax, 75.4, bottom, 72, top - bottom, [
        ("Linear embedding", 7.4, INK),
        (r"$2\to64$", 7.0, INK),
        ("+ sinusoidal PE", 7.0, INK),
        (r"$101\times64$", 7.0, INK),
    ], leading=10.5)
    box(ax, 155.4, bottom, 86, top - bottom, [
        ("Transformer block 1", 7.4, INK),
        ("4 heads, width 64", 7.0, INK),
        ("FFN 256", 7.0, INK),
        (r"$101\times64$", 7.0, INK),
    ], leading=10.5)
    box(ax, 249.4, bottom, 86, top - bottom, [
        ("Transformer block 2", 7.4, INK),
        ("4 heads, width 128", 7.0, INK),
        ("FFN 512", 7.0, INK),
        (r"$101\times128$", 7.0, INK),
    ], leading=10.5)
    box(ax, 343.4, bottom, 66, top - bottom, [
        ("Average pooling", 7.2, INK),
        ("over 101 tokens", 6.8, INK),
        (r"Linear $128\to128$", 6.8, INK),
        (r"$128$", 7.0, INK),
    ], leading=10.5)
    box(ax, 417.4, bottom, 62, top - bottom, [
        ("Representation", 7.0, INK),
        (r"$\mathbf{h}\in\mathbb{R}^{128}$", 7.6, INK),
    ], accent=True, leading=11.0)

    for x0, x1 in [(67.4, 75.4), (147.4, 155.4), (241.4, 249.4),
                   (335.4, 343.4), (409.4, 417.4)]:
        arrow(ax, (x0, mid), (x1, mid))

    # ------------------------------------------------------- split at h
    line(ax, [(448.4, bottom), (448.4, 186)])
    node(ax, 448.4, 186)
    line(ax, [(448.4, 186), (55, 186)])
    arrow(ax, (55, 186), (55, 166))

    def dashed_box(left, bottom_y, width, height_b, lines, leading=10.0):
        patch = Rectangle((left, bottom_y), width, height_b,
                          facecolor="white", edgecolor=MUTED, lw=0.75,
                          linestyle=(0, (3.2, 2.2)))
        patch._is_block = True
        ax.add_patch(patch)
        cx = left + width / 2
        cy = bottom_y + height_b / 2
        top_y = cy + (len(lines) - 1) * leading / 2
        for i, (text, size, color) in enumerate(lines):
            label(ax, cx, top_y - i * leading, text, size, color=color,
                  align="center")

    # ----------------------------------------- decoder g (training only)
    label(ax, 110, 176,
          r"Decoder $g$: training only (discarded at deployment)",
          size=7.2, color=MUTED)

    dashed_box(8, 122, 94, 44, [
        ("Expand latent", 7.4, INK),
        (r"Linear $128\to101\times128$", 6.7, INK),
        ("reshape + sinusoidal PE", 6.7, INK),
        (r"$101\times128$", 6.9, INK),
    ], leading=10.0)
    dashed_box(110, 122, 110, 44, [
        ("Transformer blocks", 7.4, INK),
        ("widths 128, 64", 6.8, INK),
        ("4 heads, FFN 512, 256", 6.8, INK),
        (r"$101\times128\to101\times64$", 6.7, INK),
    ], leading=10.0)
    dashed_box(228, 122, 88, 44, [
        ("Output projection", 7.4, INK),
        (r"Linear $64\to2$", 6.8, INK),
        (r"$101\times64\to101\times2$", 6.7, INK),
    ], leading=10.0)
    dashed_box(324, 122, 64, 44, [
        (r"$\widehat{\mathbf{X}}$", 10.0, INK),
        (r"$101\times2$", 7.2, INK),
    ], leading=12.0)

    for x0, x1 in [(102, 110), (220, 228), (316, 324)]:
        arrow(ax, (x0, 144), (x1, 144), MUTED)
    arrow(ax, (356, 122), (356, 108), MUTED)

    dashed_box(284, 74, 112, 34, [
        ("Reconstruction loss", 7.6, INK),
        ("MSE on healthy anchor", 6.8, INK),
        ("training only", 6.8, MUTED),
    ], leading=9.5)

    # ------------------------------------------- projection head p -> z
    arrow(ax, (448.4, 186), (448.4, 166))
    box(ax, 408.4, 110, 80, 56, [
        (r"Projection head $p$", 7.7, INK),
        (r"Linear $128\to128$", 6.9, INK),
        ("batch norm + ReLU", 6.9, INK),
        (r"Linear $128\to128$", 6.9, INK),
        (r"$\mathbb{R}^{128}$", 6.9, INK),
    ], leading=10.0)
    arrow(ax, (448.4, 110), (448.4, 94))
    block(ax, 408.4, 72, 80, 22, r"$\ell_2$ normalization",
          title_size=7.8)
    arrow(ax, (448.4, 72), (448.4, 60))
    box(ax, 408.4, 26, 80, 34, [
        (r"Embedding $\mathbf{z}$", 7.6, INK),
        ("unit sphere", 6.9, INK),
        (r"$\|\mathbf{z}\|_2=1$", 7.0, INK),
    ], accent=True, leading=9.5)

    box(ax, 256, 42, 140, 26, [
        ("Contrastive loss", 7.7, INK),
        ("training objective", 6.8, MUTED),
    ], leading=10.5)
    arrow(ax, (408.4, 55), (396, 55))
    box(ax, 256, 6, 140, 26, [
        ("5-NN anomaly score", 7.7, INK),
        ("deployment", 6.8, MUTED),
    ], leading=10.5)
    line(ax, [(448.4, 26), (448.4, 19)])
    arrow(ax, (448.4, 19), (396, 19))

    save(fig, "fig_architecture")


if __name__ == "__main__":
    draw_circuit()
    draw_method_overview()
    draw_architecture_overview()
