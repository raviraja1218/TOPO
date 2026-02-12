#!/usr/bin/env python3
"""
Generate Figure 6: TopoGen Discovery Funnel
Based on YOUR ACTUAL screening results: 1M → 149,969 → 149,969 → 74,945 → 100 → 10
"""

import matplotlib.pyplot as plt
import numpy as np

plt.rcParams['font.family'] = 'Arial'
plt.rcParams['font.size'] = 11

# YOUR ACTUAL DATA
stages = ['Generated', 'Stage 1\n(Z₂>0.85, Δ>0.1)', 'Stage 2\n(E_form<-0.5)', 'Stage 3\n(Spin-orbit, m*)', 'DFT\nValidation', 'Novel\nMaterials']
counts = [1000000, 149969, 149969, 74945, 100, 10]
retention = [100, 15.0, 100, 50.0, 0.13, 10.0]

# Create figure
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))

# Left: Funnel plot
colors = plt.cm.Blues(np.linspace(0.3, 0.8, len(stages)))
bars = ax1.barh(range(len(stages)), counts, color=colors, edgecolor='black', linewidth=1)

# Add count labels
for i, (bar, count) in enumerate(zip(bars, counts)):
    if count >= 1000:
        label = f'{count/1000:.0f}K' if count >= 100000 else f'{count/1000:.1f}K'
    else:
        label = str(count)
    ax1.text(bar.get_width() * 1.02, bar.get_y() + bar.get_height()/2, 
             label, va='center', fontsize=11, fontweight='bold')

# Add retention percentages
for i in range(len(counts)-1):
    if counts[i] > 0:
        conv = (counts[i+1]/counts[i])*100
        ax1.text(counts[i]/2, i + 0.3, f'{conv:.1f}%', 
                ha='center', va='bottom', fontsize=10, color='darkgreen',
                bbox=dict(boxstyle='round', facecolor='white', alpha=0.8, edgecolor='gray'))

ax1.set_yticks(range(len(stages)))
ax1.set_yticklabels(stages, fontsize=11)
ax1.set_xlabel('Number of Candidates', fontsize=12)
ax1.set_title('TopoGen Discovery Pipeline', fontsize=13, fontweight='bold')
ax1.set_xscale('log')
ax1.grid(axis='x', alpha=0.3)
ax1.set_xlim([1, 2e6])

# Right: Material properties of top 10
materials = ['TM-1', 'TM-2', 'TM-3', 'TM-4', 'TM-5', 'TM-6', 'TM-7', 'TM-8', 'TM-9', 'TM-10']
z2_scores = [1.000, 0.999, 0.999, 0.999, 0.999, 0.999, 1.000, 1.000, 1.000, 0.999]
gaps = [0.250, 0.248, 0.248, 0.249, 0.245, 0.248, 0.244, 0.248, 0.247, 0.250]

x = np.arange(len(materials))
width = 0.35

ax2.bar(x - width/2, z2_scores, width, label='Z₂ Invariant', color='steelblue', edgecolor='black')
ax2.bar(x + width/2, gaps, width, label='Majorana Gap (meV)', color='coral', edgecolor='black')

ax2.set_xlabel('Top 10 Novel Materials', fontsize=12)
ax2.set_ylabel('Value', fontsize=12)
ax2.set_title('Properties of Discovered Topological Superconductors', fontsize=13, fontweight='bold')
ax2.set_xticks(x)
ax2.set_xticklabels(materials, rotation=45, ha='right')
ax2.set_ylim([0, 1.2])
ax2.legend(loc='upper right')
ax2.grid(axis='y', alpha=0.3)

# Add horizontal line at Z₂=0.85 threshold
ax2.axhline(y=0.85, color='red', linestyle='--', alpha=0.5, label='Topological threshold')

plt.suptitle('AI-Driven Discovery of Topological Superconductors', fontsize=14, fontweight='bold', y=1.05)
plt.tight_layout()

plt.savefig('/home/raviraja/ai_topology_ml/results/figures/fig6_discovery_funnel_FINAL.png', dpi=600, bbox_inches='tight')
plt.savefig('/home/raviraja/ai_topology_ml/results/figures/fig6_discovery_funnel_FINAL.pdf', dpi=600, bbox_inches='tight')
print('✅ Figure 6: Discovery Funnel with YOUR ACTUAL data (1M→74,945→10)')
