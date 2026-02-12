# Methods

## Coherence Prediction Network Architecture

The CPN employs two graph convolutional layers (hidden dimension 64) that operate on a graph representation of the nanowire heterostructure, where nodes represent material layers (semiconductor core, superconducting shell, dielectric interfaces) and edges represent physical couplings. Node features include material band gap, spin-orbit coupling strength, and thickness; edge features include interface transparency and strain. Graph embeddings are passed to two LSTM layers (128 hidden units) that model temporal coherence dynamics, followed by a dense prediction head with four outputs: T₁, T₂, Majorana gap Δ, and Z₂ topological invariant.

Training used the Adam optimizer (lr=0.001) with mean squared error loss and early stopping (patience=20). Five-fold cross-validation confirmed model stability (R² = 0.9689 ± 0.0021).

## TopoGen Constrained Diffusion Model

Our generative model implements a denoising diffusion probabilistic model on material graph representations. At each reverse diffusion step, the denoising network predicts both the clean sample and constraint satisfaction scores, with the update rule modified by a constraint potential gradient:

x_{t-1} = μ_θ(x_t, t) + σ_t z + η ∇_{x_t} C(x_t)

where C(x_t) encodes Z₂ topological invariant (computed via efficient k·p surrogate model), formation energy, and proximity compatibility. Training used 50,000 stable crystal structures from Materials Project v2021.

Screening employed hierarchical filters: (1) composition-based ML filters for band gap and stability, (2) structure relaxation with classical force fields, (3) k·p band structure calculation for topological invariants, and (4) interface modeling for proximity gap estimation.

## RMEM Adaptive Controller

The RMEM controller uses a two-layer LSTM (128 hidden units, dropout=0.3) that processes sliding windows of 100 parity measurements and outputs a binary correction decision. Training employed binary cross-entropy loss with the Adam optimizer (lr=0.001). Data augmentation included random sequence cropping and synthetic error injection at rates sampled uniformly from 0.5–2% (QP), 1–4% (parity), and 2–10% (measurement error).

Fidelity simulations used 1,000 Monte Carlo trials per condition, with error probabilities drawn from Poisson processes. Baseline comparison used minimum-weight perfect matching as implemented in the PyMatching library.
