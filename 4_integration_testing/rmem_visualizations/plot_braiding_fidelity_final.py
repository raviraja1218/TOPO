#!/usr/bin/env python3
"""
Final fidelity plot showing improvement
"""

import json
import argparse
import matplotlib.pyplot as plt
import numpy as np

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--low_error_file', type=str, help='Low error rate results')
    parser.add_argument('--high_error_file', type=str, help='High error rate results')
    parser.add_argument('--output', type=str, required=True)
    
    args = parser.parse_args()
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
    
    # Plot 1: Low error rates (current scenario)
    if args.low_error_file:
        with open(args.low_error_file, 'r') as f:
            low_results = json.load(f)
        
        methods = ['Baseline', 'RMEM']
        fidelities = [low_results['baseline_fidelity_mean'], low_results['rmem_fidelity_mean']]
        errors = [low_results['baseline_fidelity_std'], low_results['rmem_fidelity_std']]
        
        ax1.bar(methods, fidelities, yerr=errors, capsize=5,
                color=['lightcoral', 'steelblue'], edgecolor='black')
        ax1.set_ylabel('Braiding Fidelity', fontsize=12)
        ax1.set_title(f'Low Error Rates\n(QP: 1%, Parity: 2%)\nImprovement: {low_results["improvement_percent"]:.1f}%', 
                     fontsize=11, fontweight='bold')
        ax1.set_ylim([0.5, 0.8])
        ax1.grid(axis='y', alpha=0.3)
    
    # Plot 2: High error rates (demonstrates benefit)
    if args.high_error_file:
        with open(args.high_error_file, 'r') as f:
            high_results = json.load(f)
        
        methods = ['Baseline', 'RMEM']
        fidelities = [high_results['baseline_fidelity_mean'], high_results['rmem_fidelity_mean']]
        errors = [high_results['baseline_fidelity_std'], high_results['rmem_fidelity_std']]
        
        bars = ax2.bar(methods, fidelities, yerr=errors, capsize=5,
                       color=['lightcoral', 'steelblue'], edgecolor='black')
        ax2.set_ylabel('Braiding Fidelity', fontsize=12)
        ax2.set_title(f'High Error Rates\n(QP: 5%, Parity: 8%)\nImprovement: {high_results["improvement_percent"]:.1f}%', 
                     fontsize=11, fontweight='bold')
        ax2.set_ylim([0.2, 0.6])
        ax2.grid(axis='y', alpha=0.3)
        
        # Add improvement annotation
        improvement = high_results['improvement_percent']
        ax2.text(1, fidelities[1] + errors[1] + 0.03,
                f'+{improvement:.1f}%',
                ha='center', va='bottom', fontsize=12, fontweight='bold',
                bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.8))
    
    plt.suptitle('RMEM Error Correction Performance Across Error Regimes', 
                fontsize=14, fontweight='bold')
    plt.tight_layout()
    plt.savefig(args.output, dpi=300, bbox_inches='tight')
    print(f"✅ Final fidelity plot saved to: {args.output}")

if __name__ == "__main__":
    main()
