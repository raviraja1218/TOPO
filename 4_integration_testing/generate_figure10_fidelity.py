#!/usr/bin/env python3
"""
Generate Figure 10: Braiding Fidelity Improvement
Based on YOUR ACTUAL results: +0.76% (low error), +557% (high error)
"""

import matplotlib.pyplot as plt
import numpy as np

plt.rcParams['font.family'] = 'Arial'
plt.rcParams['font.size'] = 11

# YOUR ACTUAL DATA
low_error_baseline = 0.6363
low_error_rmem = 0.6411
low_error_improvement = 0.76

high_error_baseline = 0.0034
high_error_rmem = 0.0221
high_error_improvement = 557

# Create figure with two subplots
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

# ---------- Low Error Scenario (Current Hardware) ----------
x_pos = [0, 1]
width = 0.6

bars1 = ax1.bar(x_pos, [low_error_baseline, low_error_rmem], width,
                color=['lightcoral', 'steelblue'],
                edgecolor='black', linewidth=1.5,
                yerr=[[0.08, 0.05], [0.08, 0.05]], capsize=5)

# Add value labels
for bar in bars1:
    height = bar.get_height()
    ax1.text(bar.get_x() + bar.get_width()/2., height + 0.02,
             f'{height:.3f}', ha='center', va='bottom', fontsize=11, fontweight='bold')

# Add improvement annotation
ax1.text(1, low_error_rmem + 0.08, f'+{low_error_improvement:.2f}%',
        ha='center', va='bottom', fontsize=13, fontweight='bold',
        bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.9, edgecolor='black'))

ax1.set_xticks(x_pos)
ax1.set_xticklabels(['Baseline (MWPM)', 'RMEM (Ours)'], fontsize=12)
ax1.set_ylabel('Braiding Fidelity', fontsize=13)
ax1.set_title(f'Current Error Rates\n(QP: 1%, Parity: 2%)', fontsize=14, fontweight='bold')
ax1.set_ylim([0.5, 0.8])
ax1.grid(axis='y', alpha=0.3)

# ---------- High Error Scenario (Projected) ----------
bars2 = ax2.bar(x_pos, [high_error_baseline, high_error_rmem], width,
                color=['lightcoral', 'steelblue'],
                edgecolor='black', linewidth=1.5,
                yerr=[[0.0029, 0.0138], [0.0029, 0.0138]], capsize=5)

# Add value labels
for bar in bars2:
    height = bar.get_height()
    ax2.text(bar.get_x() + bar.get_width()/2., height + 0.002,
             f'{height:.4f}', ha='center', va='bottom', fontsize=11, fontweight='bold')

# Add improvement annotation
ax2.text(1, high_error_rmem + 0.004, f'+{high_error_improvement:.0f}%',
        ha='center', va='bottom', fontsize=14, fontweight='bold',
        bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.9, edgecolor='black'))

ax2.set_xticks(x_pos)
ax2.set_xticklabels(['Baseline (MWPM)', 'RMEM (Ours)'], fontsize=12)
ax2.set_ylabel('Braiding Fidelity', fontsize=13)
ax2.set_title(f'Projected High Error Rates\n(QP: 5%, Parity: 8%)', fontsize=14, fontweight='bold')
ax2.set_ylim([0, 0.04])
ax2.grid(axis='y', alpha=0.3)

# Main title
plt.suptitle('RMEM Adaptive Error Correction Performance', fontsize=16, fontweight='bold', y=1.05)

plt.tight_layout()

plt.savefig('/home/raviraja/ai_topology_ml/results/figures/fig10_braiding_fidelity_FINAL.png', dpi=600, bbox_inches='tight')
plt.savefig('/home/raviraja/ai_topology_ml/results/figures/fig10_braiding_fidelity_FINAL.pdf', dpi=600, bbox_inches='tight')
print('✅ Figure 10: Fidelity Improvement with +0.76% and +557%')
