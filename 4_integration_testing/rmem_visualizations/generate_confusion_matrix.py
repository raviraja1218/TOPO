#!/usr/bin/env python3
"""
Generate confusion matrix figure for RMEM
"""

import os
import json
import argparse
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--metrics_file', type=str, required=True)
    parser.add_argument('--confusion_file', type=str, required=True)
    parser.add_argument('--output', type=str, required=True)
    
    args = parser.parse_args()
    
    # Load confusion matrix
    cm = np.load(args.confusion_file)
    
    # Load metrics
    with open(args.metrics_file, 'r') as f:
        metrics = json.load(f)
    
    # Plot
    fig, ax = plt.subplots(figsize=(8, 6))
    
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', ax=ax,
                xticklabels=['No Error', 'QP', 'Parity', 'Decoherence'],
                yticklabels=['No Error', 'QP', 'Parity', 'Decoherence'])
    
    ax.set_xlabel('Predicted', fontsize=12)
    ax.set_ylabel('True', fontsize=12)
    ax.set_title(f'RMEM Error Classification\nAccuracy: {metrics["accuracy"]:.2%}', fontsize=14)
    
    plt.tight_layout()
    plt.savefig(args.output, dpi=300, bbox_inches='tight')
    print(f"✅ Confusion matrix saved to: {args.output}")

if __name__ == "__main__":
    main()
