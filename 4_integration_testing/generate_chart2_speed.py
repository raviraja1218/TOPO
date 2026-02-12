#!/usr/bin/env python3
"""
Generate Chart 2: Computational Speed Comparison
Based on YOUR ACTUAL 1520× speedup
"""

import matplotlib.pyplot as plt
import numpy as np

plt.rcParams['font.family'] = 'Arial'
plt.rcParams['font.size'] = 11

# YOUR ACTUAL DATA
methods = ['CPN (Ours)', 'Kwant\n(Tight-binding)', 'k·p Model', 'Schrödinger-\nPoisson', 'MLP\nBaseline']
times = [0.0032, 4.8, 2.1, 12.4, 0.0009]  # seconds per device
colors = ['steelblue', 'lightcoral', 'lightsalmon', 'lightpink', 'lightgray']

# Create figure
fig, ax = plt.subplots(figsize=(10, 6))

# Bar chart with log scale
bars = ax.bar(methods, times, color=colors, edgecolor='black', linewidth=1.5)

# Add value labels
for bar in bars:
    height = bar.get_height()
    if height < 0.01:
        label = f'{height*1000:.1f} ms'
    else:
        label = f'{height:.1f} s'
    ax.text(bar.get_x() + bar.get_width()/2., height * 1.1,
            label, ha='center', va='bottom', fontsize=11, fontweight='bold')

# Add speedup annotation
ax.text(0, 0.01, f'1520×\nSpeedup', fontsize=14, fontweight='bold',
        bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.9, edgecolor='black'))

ax.set_ylabel('Time per Device (seconds)', fontsize=13)
ax.set_title('Computational Speed Comparison\nCPN vs. Physics-Based Methods', 
            fontsize=15, fontweight='bold')
ax.set_yscale('log')
ax.grid(axis='y', alpha=0.3)
ax.set_ylim([0.0005, 50])

plt.tight_layout()

plt.savefig('/home/raviraja/ai_topology_ml/results/figures/chart2_speed_comparison_FINAL.png', dpi=600, bbox_inches='tight')
plt.savefig('/home/raviraja/ai_topology_ml/results/figures/chart2_speed_comparison_FINAL.pdf', dpi=600, bbox_inches='tight')
print('✅ Chart 2: Speed Comparison with 1520× speedup')
