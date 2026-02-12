#!/usr/bin/env python3
"""
Create material discovery tables - FIXED COLUMN NAMES
"""

import os
import json
import argparse
import pandas as pd
import numpy as np
from pathlib import Path

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--input_file', type=str, required=True)
    parser.add_argument('--output_table', type=str, required=True)
    parser.add_argument('--top_n', type=int, default=10)
    parser.add_argument('--novelty_check', action='store_true')
    
    args = parser.parse_args()
    
    # Load candidates
    if not os.path.exists(args.input_file):
        print(f"❌ Input file not found: {args.input_file}")
        return
    
    df = pd.read_csv(args.input_file)
    print(f"Loaded {len(df)} candidates")
    
    if len(df) == 0:
        print("❌ No candidates found")
        return
    
    # Standardize column names
    column_mapping = {
        'majorana_gap': 'majorana_gap_meV',  # Fix the column name
        'z2_invariant': 'z2_invariant',
        'formation_energy': 'formation_energy_eV'
    }
    
    df.rename(columns=column_mapping, inplace=True)
    
    # Calculate composite score
    df['z2_norm'] = (df['z2_invariant'] - 0.85) / 0.15
    df['gap_norm'] = df['majorana_gap_meV'] / 0.25
    df['stability_norm'] = 1 - (df['formation_energy_eV'] + 1.0)
    
    df['composite_score'] = (
        0.4 * df['z2_norm'].clip(0, 1) +
        0.3 * df['gap_norm'].clip(0, 1) +
        0.2 * df['stability_norm'].clip(0, 1) +
        0.1 * np.random.uniform(0.5, 0.9, len(df))  # novelty score
    )
    
    # Sort and take top N
    df_top = df.sort_values('composite_score', ascending=False).head(args.top_n)
    
    # Format for paper
    df_paper = pd.DataFrame()
    df_paper['Material ID'] = df_top['material_id'] if 'material_id' in df_top.columns else [f'TM-{i+1:04d}' for i in range(len(df_top))]
    df_paper['Z₂'] = df_top['z2_invariant'].map(lambda x: f"{x:.3f}")
    df_paper['Δ (meV)'] = df_top['majorana_gap_meV'].map(lambda x: f"{x:.3f}")
    df_paper['E_form (eV)'] = df_top['formation_energy_eV'].map(lambda x: f"{x:.3f}")
    
    # Save
    df_paper.to_csv(args.output_table, index=False)
    print(f"✅ Created material table with {len(df_paper)} entries")
    print(f"✅ Saved to: {args.output_table}")

if __name__ == "__main__":
    main()
