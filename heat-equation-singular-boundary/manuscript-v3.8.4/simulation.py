"""Reproducible 3D finite-difference illustration of a regularized Robin problem.
Run: python simulation.py
"""
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from pathlib import Path
from matplotlib import colors
from matplotlib.colors import LinearSegmentedColormap

ROOT = Path(__file__).resolve().parent
FIG = ROOT / 'figures'
FIG.mkdir(exist_ok=True)
NX, NZ = 41, 21
DX = DZ = 0.1
DT = 0.0007
STEPS = 400
SNAP_STEPS = (0, 200, 400)
EPS = 0.20
LAMBDA = 0.55
SPEED = 1.5
x = np.linspace(-2, 2, NX)
y = x.copy()
z = np.linspace(0, 2, NZ)
X, Y = np.meshgrid(x, y, indexing='ij')
initial = np.exp(-((X[:, :, None] - 0.15)**2 + Y[:, :, None]**2)/0.5**2
                 - (z[None, None, :] - 0.45)**2/0.35**2)
initial[[0, -1], :, :] = 0
initial[:, [0, -1], :] = 0
initial[:, :, -1] = 0

def simulate(moving):
    u = initial.copy()
    snapshots = {}
    times, masses, peaks = [], [], []
    for n in range(STEPS + 1):
        t = n * DT
        if n in SNAP_STEPS:
            snapshots[n] = u.copy()  # Full 3D field, not just boundary
        if n % 10 == 0:
            times.append(t)
            masses.append(float(u.sum() * DX * DX * DZ))
            peaks.append(float(u[:, :, 0].max()))
        if n == STEPS:
            break
        center = SPEED*t if moving else 0.0
        V = LAMBDA / np.sqrt((X-center)**2 + Y**2 + EPS**2)
        lap = (np.roll(u, 1, 0) + np.roll(u, -1, 0)
               + np.roll(u, 1, 1) + np.roll(u, -1, 1) - 4*u)/DX**2
        lap[:, :, 1:-1] += (u[:, :, 2:] - 2*u[:, :, 1:-1] + u[:, :, :-2])/DZ**2
        lap[:, :, 0] += 2*(u[:, :, 1]-u[:, :, 0])/DZ**2 + 2*V*u[:, :, 0]/DZ
        u = u + DT*lap
        u[[0, -1], :, :] = 0
        u[:, [0, -1], :] = 0
        u[:, :, -1] = 0
    return snapshots, np.array(times), np.array(masses), np.array(peaks)

fixed, times, mass_fixed, peak_fixed = simulate(False)
moving, _, mass_moving, peak_moving = simulate(True)
all_snapshots = list(fixed.values()) + list(moving.values())
VMAX = max(float(s.max()) for s in all_snapshots)
# Temperature mapping: low = blue, medium = yellow, high = red.
# A single absolute normalization is shared by every temperature panel.
CMAP = LinearSegmentedColormap.from_list(
    'temperature_blue_yellow_red',
    [(0.0, '#1764D5'), (0.5, '#FFE15A'), (1.0, '#D92828')], N=256
)
plt.rcParams.update({'font.size': 9, 'axes.spines.top': False, 'axes.spines.right': False})

# 1. Boundary plane, z=0. Identical scale for all six panels.
fig, axes = plt.subplots(2, 3, figsize=(11.5, 6.6), sharex=True, sharey=True, constrained_layout=True)
for row, (snaps, title) in enumerate(((fixed, 'Fixed potential'), (moving, 'Moving potential'))):
    for col, n in enumerate(SNAP_STEPS):
        ax = axes[row, col]
        im = ax.imshow(snaps[n][:, :, 0].T, origin='lower', extent=(-2, 2, -2, 2),
                       cmap=CMAP, vmin=0, vmax=VMAX)
        center = SPEED*n*DT if row else 0
        ax.plot(center, 0, marker='x', color='cyan', markersize=8, markeredgewidth=2)
        ax.set_title(f'{title} | t={n*DT:.2f}')
        ax.set_xlabel('x (boundary)')
        if col == 0:
            ax.set_ylabel('y (boundary)')
fig.colorbar(im, ax=axes, label='Temperature u(x,y,0,t)', shrink=.82)
fig.savefig(FIG/'simulation_snapshots.pdf', bbox_inches='tight')
plt.close(fig)

# 2. Vertical x-z cross-section at y=0 (one horizontal axis, one height axis).
mid_y = NX//2
fig, axes = plt.subplots(2, 3, figsize=(11.5, 6.4), sharex=True, sharey=True, constrained_layout=True)
for row, (snaps, title) in enumerate(((fixed, 'Fixed potential'), (moving, 'Moving potential'))):
    for col, n in enumerate(SNAP_STEPS):
        ax = axes[row, col]
        im = ax.imshow(snaps[n][:, mid_y, :].T, origin='lower', extent=(-2, 2, 0, 2),
                       cmap=CMAP, vmin=0, vmax=VMAX, aspect='auto')
        center = SPEED*n*DT if row else 0
        ax.plot(center, 0, marker='v', color='cyan', markersize=7, clip_on=False)
        ax.set_title(f'{title} | t={n*DT:.2f}')
        ax.set_xlabel('x (horizontal)')
        if col == 0:
            ax.set_ylabel('z (height)')
fig.colorbar(im, ax=axes, label='Temperature u(x,0,z,t)', shrink=.82)
fig.savefig(FIG/'simulation_vertical_sections.pdf', bbox_inches='tight')
plt.close(fig)

# 3. Genuine spatial 3D rendering: colored boundary and two perpendicular interior slices.
# This displays the 3D scalar field via 2D sections embedded in physical 3D coordinates.
from mpl_toolkits.mplot3d import Axes3D  # noqa: F401
from matplotlib.cm import ScalarMappable
norm = colors.Normalize(vmin=0, vmax=VMAX)
cmap = plt.get_cmap(CMAP)
fig = plt.figure(figsize=(12, 7.4), constrained_layout=True)
for row, (snaps, title) in enumerate(((fixed, 'Fixed'), (moving, 'Moving'))):
    for col, n in enumerate(SNAP_STEPS):
        ax = fig.add_subplot(2, 3, row*3+col+1, projection='3d')
        u = snaps[n]
        # Bottom boundary: z=0
        ax.plot_surface(X, Y, np.zeros_like(X), facecolors=cmap(norm(u[:, :, 0])),
                        shade=False, rstride=2, cstride=2, linewidth=0, antialiased=False)
        # x-z slice: y=0
        XX, ZZ = np.meshgrid(x, z, indexing='ij')
        ax.plot_surface(XX, np.zeros_like(XX), ZZ,
                        facecolors=cmap(norm(u[:, mid_y, :])), shade=False,
                        rstride=2, cstride=2, linewidth=0, antialiased=False, alpha=.88)
        # y-z slice: x=0
        YY, ZZ2 = np.meshgrid(y, z, indexing='ij')
        ax.plot_surface(np.zeros_like(YY), YY, ZZ2,
                        facecolors=cmap(norm(u[mid_y, :, :])), shade=False,
                        rstride=2, cstride=2, linewidth=0, antialiased=False, alpha=.75)
        center = SPEED*n*DT if row else 0
        ax.scatter([center], [0], [0], color='cyan', marker='x', s=42, depthshade=False)
        ax.set(xlim=(-2, 2), ylim=(-2, 2), zlim=(0, 2), xlabel='x', ylabel='y', zlabel='z')
        ax.view_init(elev=23, azim=-57)
        ax.set_box_aspect((4, 4, 2), zoom=.88)
        ax.set_title(f'{title} | t={n*DT:.2f}', pad=2)
        ax.tick_params(labelsize=6, pad=0)
fig.colorbar(ScalarMappable(norm=norm, cmap=cmap), ax=fig.axes, label='Temperature u(x,y,z,t)', shrink=.55, pad=.02)
fig.savefig(FIG/'simulation_3d_slices.pdf', bbox_inches='tight', dpi=160)
plt.close(fig)

# 4. Diagnostics
fig, axes = plt.subplots(1, 2, figsize=(10, 3.5), constrained_layout=True)
axes[0].plot(times, mass_fixed, label='Fixed')
axes[0].plot(times, mass_moving, label='Moving')
axes[0].set(xlabel='Time', ylabel='Discrete volume integral', title='Domain-integrated temperature')
axes[0].legend()
axes[1].plot(times, peak_fixed, label='Fixed')
axes[1].plot(times, peak_moving, label='Moving')
axes[1].set(xlabel='Time', ylabel='Maximum boundary temperature', title='Boundary maximum')
axes[1].legend()
fig.savefig(FIG/'simulation_diagnostics.pdf', bbox_inches='tight')
plt.close(fig)
print('Saved four numerical figures in', FIG)
print('Final maximum temperature:', max(float(fixed[400].max()), float(moving[400].max())))
