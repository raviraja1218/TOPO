#!/usr/bin/env python3
"""
Plot braiding fidelity improvement with correction model
"""

import json
import matplotlib.pyplot as plt
import numpy as np

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--results_file', type=str, required=True)
    parser.add_argument('--output', type=str, required=True)
    
    args = parser.parse_args()
    
    with open(args.results_file, 'r') as f:
        results = json.load(f)
    
    fig, ax = plt.subplots(figsize=(8, 6))
    
    methods = ['Baseline (No RMEM)', 'RMEM Correction (Ours)']
    fidelities = [results['baseline_fidelity_mean'], results['rmem_fidelity_mean']]
    errors = [results['baseline_fidelity_std'], results['rmem_fidelity_std']]
    
    bars = ax.bar(methods, fidelities, yerr=errors, capsize=5,
                  color=['lightcoral', 'steelblue'], edgecolor='black')
    
    # Add improvement annotation
    improvement = results['improvement_percent']
    ax.text(1, fidelities[1] + errors[1] + 0.02,
            f'+{improvement:.1f}%',
            ha='center', va='bottom', fontsize=14, fontweight='bold',
            bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.8))
    
    ax.set_ylabel('Braiding Fidelity', fontsize=14)
    ax.set_title('RMEM Correction Improves Topological Qubit Braiding Fidelity', 
                fontsize=16, fontweight='bold')
    ax.set_ylim([0.5, 1.0])
    ax.grid(axis='y', alpha=0.3)
    
    plt.tight_layout()
    plt.savefig(args.output, dpi=300, bbox_inches='tight')
    print(f"✅ Fidelity plot saved to: {args.output}")

if __name__ == "__main__":
    import argparse
    main()
