# ============================================================
#  RUN ONCE, LAST — after all three channel_*.pkl exist.
#  Put the three .pkl files in one directory, open any notebook
#  there, paste this in a cell, run.
#
#  Produces:  FIG_roc_overlay.png
#             FIG_feature_importance.png
# ============================================================

import pickle
import numpy as np
import matplotlib.pyplot as plt

plt.rcParams.update({
    "font.size": 15, "axes.labelsize": 17,
    "xtick.labelsize": 13, "ytick.labelsize": 13, "legend.fontsize": 14,
    "savefig.bbox": "tight", "savefig.dpi": 200,
})

PALETTE = ["#2E629E", "#D4AF37", "#B4513C"]
FILES = ["channel_pipik.pkl", "channel_pkk.pkl", "channel_epic.pkl"]

chans = []
for fn in FILES:
    try:
        with open(fn, "rb") as f:
            chans.append(pickle.load(f))
    except FileNotFoundError:
        print("MISSING:", fn, "-- run the per-channel cell in that notebook first")

if not chans:
    raise SystemExit("no pickles found")


# ---------- ROC overlay ----------
fig, ax = plt.subplots(figsize=(7.5, 6))
for ch, c in zip(chans, PALETTE):
    ax.plot(ch["fpr"], ch["tpr"], color=c, lw=3,
            label="%s    AUC = %.3f" % (ch["label"], ch["auc"]))
ax.plot([0, 1], [0, 1], color="0.55", ls=":", lw=2, label="random guess")
ax.set_xlabel("False positive rate")
ax.set_ylabel("True positive rate")
ax.set_xlim(0, 1); ax.set_ylim(0, 1.02)
ax.grid(alpha=0.2); ax.set_axisbelow(True)
ax.legend(loc="lower right", framealpha=0.95)
fig.tight_layout()
fig.savefig("FIG_roc_overlay.png")
plt.show()


# ---------- grouped feature importance ----------
# the three channels use DIFFERENT features, so build the union
# and leave a zero-height bar where a channel doesn't use one.
allfeat = []
for ch in chans:
    for f in ch["features"]:
        if f not in allfeat:
            allfeat.append(f)

x = np.arange(len(allfeat))
w = 0.8 / len(chans)

fig, ax = plt.subplots(figsize=(11, 6))
for k, (ch, c) in enumerate(zip(chans, PALETTE)):
    vals = [ch["importance"][ch["features"].index(f)] if f in ch["features"] else 0.0
            for f in allfeat]
    ax.bar(x + (k - (len(chans) - 1) / 2) * w, vals, width=w,
           color=c, edgecolor="black", lw=0.7, label=ch["label"])

ax.set_xticks(x)
ax.set_xticklabels(allfeat, rotation=40, ha="right")
ax.set_ylabel("Relative importance")
ax.grid(axis="y", alpha=0.2); ax.set_axisbelow(True)
ax.legend(framealpha=0.95)
fig.tight_layout()
fig.savefig("FIG_feature_importance.png")
plt.show()

print("\nAUC summary for the Results table:")
for ch in chans:
    print("  %-32s %.3f" % (ch["prefix"], ch["auc"]))
