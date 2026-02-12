#!/usr/bin/env python3
"""
Update discovery funnel figure with actual generation numbers
"""

import os
import json
import argparse
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

def main():
    parser = argparse.ArgumentParser(description='Update discovery funnel figure')
    parser.add_argument('--stage_counts', type=str, required=True,
                       help='JSON string with stage counts')
    parser.add_argument('--output', type=str, required=True,
                       help='Output figure path')
    
    args = parser.parse_args()
    
    # Parse stage counts
    counts = json.loads(args.stage_counts)
    
    # Stages and counts
    stages = ['Generated', 'Composition\nFilter', 'Structure\nFilter', 'Electronic\nFilter', 'DFT\nValidation', 'Novel\nMaterials']
    values = [
        counts.get('generated', 0),
        counts.get('stage1', 0),
        counts.get('stage2', 0),
        counts.get('stage3', 0),
        counts.get('dft', 0),
        counts.get('novel', 0)
    ]
    
    # Create funnel plot
    fig, ax = plt.subplots(figsize=(10, 6))
    
    # Colors from blue to green
    colors = plt.cm.Blues(np.linspace(0.4, 0.8, len(stages)))
    
    # Plot bars
    y_pos = np.arange(len(stages))
    ax.barh(y_pos, values, color=colors)
    
    # Add value labels
    for i, v in enumerate(values):
        ax.text(v + max(values)*0.01, i, f'{v:,}', va='center', fontsize=11)
    
    # Add conversion percentages
    for i in range(len(values)-1):
        if values[i] > 0:
            conversion = (values[i+1] / values[i]) * 100
            ax.text(values[i]/2, i + 0.3, f'{conversion:.1f}%', 
                   ha='center', va='bottom', fontsize=10, color='darkgreen')
    
    # Formatting
    ax.set_yticks(y_pos)
    ax.set_yticklabels(stages, fontsize=11)
    ax.set_xlabel('Number of Candidates', fontsize=12)
    ax.set_title('TopoGen Discovery Pipeline', fontsize=14, fontweight='bold')
    ax.set_xscale('log')
    ax.grid(axis='x', alpha=0.3)
    
    # Add total generation time if available
    if 'generation_time' in counts:
        ax.text(0.95, 0.05, f"Generation time: {counts['generation_time']:.1f}s",
               transform=ax.transAxes, ha='right', fontsize=10,
               bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))
    
    plt.tight_layout()
    
    # Save
    plt.savefig(args.output, dpi=300, bbox_inches='tight')
    plt.savefig(args.output.replace('.png', '.pdf'), dpi=300, bbox_inches='tight')
    
    print(f"✅ Funnel plot saved to: {args.output}")
    print(f"✅ PDF saved to: {args.output.replace('.png', '.pdf')}")

if __name__ == "__main__":
    main()
