# Cover Letter — Machine Learning with Applications

Dear Editor-in-Chief and Editorial Board of *Machine Learning with Applications*,

Please consider for publication our original research article entitled:

> **Physics-Informed Negative Sampling for Anomaly Detection in Buck-Converter Frequency Responses under Variable Load**
> by Ignacio Martin-Salinas, Jose A. Belloch, Adrián Amor-Martín, Pablo Zumel, and Cristina Fernandez (Universidad Carlos III de Madrid, Spain).

### Scientific Contribution and Fit for *Machine Learning with Applications*

Condition monitoring of switched-mode DC--DC converters using broadband small-signal frequency-response analysis (FRA) faces a major operating-point confound: legitimate load variations alter output-filter damping (with nominal components, moving from $2$ to $8\,\Omega$ raises the resonant peak by $9.1\,\mathrm{dB}$; across our healthy sweeps the central 95% of peaks spans $8.5\,\mathrm{dB}$), obscuring subtle resistive degradations ($\mathrm{ESR}_C$, $\mathrm{ESR}_L$, $R_{\mathrm{ds},1}$). Input-space distances, reconstruction autoencoders and generic contrastive augmentations miss most isolated resistive faults when trained on healthy sweeps only.

In this paper, we propose and rigorously evaluate **sensorless physics-informed negative sampling** within a contrastive self-attention autoencoder. By multiplying measured healthy variable-load complex spectra by analytical state-space-averaged (SSA) transfer-function ratios evaluated at the fixed nominal $4\,\Omega$ load, the detector trains solely on healthy sweeps without real fault examples or online load sensors, receiving only the complex frequency response at inference time. Across ten paired seeds on a switched Altair PSIM 2026 synchronous buck benchmark ($R_{\mathrm{out}} \in [2, 8]\,\Omega$), changing only the negative generator from generic heuristics to nominal-load SSA ratios increases mean zero-label $\mathrm{F1}_{0.975}$ from $0.6868$ to $0.9417 \pm 0.0128$ (paired sign-flip $p = 0.00195$) and prevalence-adjusted average precision ($\pi = 5\%$) to $0.9126 \pm 0.0308$, improving isolated capacitor and inductor ESR recall to $89.6\%$ and $92.4\%$ versus $71.4\%$ and $66.7\%$ for Ledoit--Wolf Mahalanobis scoring.

To establish clearly when physics-informed representation learning is advantageous over direct physical modeling and linear subspaces, we introduce a bounded nonlinear least-squares SSA healthy-manifold residual comparator with unknown load and separate frozen-threshold noise shift from matched recalibration across seven polar FRA jitter levels. While uniform-$L_2$ physical fitting achieves higher accuracy on noiseless simulated sweeps ($\mathrm{F1} = 0.9640$), synthetic Gaussian jitter breaks fixed thresholds of high-precision residual detectors: at $0.05\,\mathrm{dB}$ uniform-$L_2$ SSA fitting flags $100/100$ healthy sweeps, retrospective rank-8 PCA $96/100$ and Ledoit--Wolf $11/100$; at $0.10\,\mathrm{dB}$ Ledoit--Wolf flags $94/100$; and at $0.15\,\mathrm{dB}$ all three flag $100/100$, whereas rank-4 PCA (fixed in advance) and healthy-RMS SSA fitting flag $5/100$, the latter with low sensitivity to $\mathrm{ESR}_L$ and $R_{\mathrm{ds},1}$. The threshold-free $\mathrm{AP}_{0.05}$ of uniform-$L_2$ SSA fitting drops to $0.6995$ at $0.15\,\mathrm{dB}$, whereas the SSA-ratio Transformer with frozen bank and threshold maintains $\mathrm{F1} = 0.9364$, $6.1/100$ false alarms and $\mathrm{AP}_{0.05} = 0.9009$ ($0.8843$ after recalibration). On clean sweeps, direct fitting remains the better detector; we also show that the averaged model admits exact scale ambiguities between healthy and faulty units at different loads, so clean residuals are not guaranteed to reveal every fault. We further substantiate both strengths and operational limits through a five-mode Leave-One-Fault-Out (LOFO) study, $147$ matched healthy--fault PSIM sweeps auditing the nominal-load ratio discrepancy directly, a $280$-sweep independent PSIM cohort covering near-tolerance guard-band severities, and strict unseen-load holdout retraining. These tests also expose practical limits that we report openly: on the independent cohort the frozen detector flags 8.3% of healthy sweeps, and false alarms rise to 41.0% when a central load interval is absent from commissioning.

### Differentiation from Prior and Companion Work

- **Contrast with Miao et al. (IEEE TPEL, 2024):** Miao et al. applied hierarchical contrastive learning to output-voltage ripple waveforms of a buck converter, localizing soft faults and validating on hardware while training on both healthy and faulty labeled states. Our study addresses the complementary regime where only healthy broadband FRA sweeps are available during commissioning, the operating load is unmeasured at test time, and circuit physics supplies counterfactual fault views.
- **Separation from our companion embedded-systems manuscript:** Our group has prepared a separate computer-systems manuscript (*Validated TensorRT Optimization of Self-Supervised Power-Converter Anomaly Detectors on Jetson Nano*, targeting *The Journal of Supercomputing*) that benchmarks $60$ runtime--precision--encoder deployment configurations (Keras, TFLite, ONNX Runtime, TensorRT; FP32/FP16/INT8), streaming latency, unified memory, and INA3221 rail power consumption on an NVIDIA Jetson Nano using an archived fixed-load ($4\,\Omega$) benchmark. The present MLWA manuscript is completely distinct in scientific question, datasets (variable-load `dataset_02` and new PSIM validation cohorts `dataset_03_paired_ratio_audit` and `dataset_03_independent`), physical modeling, baseline comparators, figures, tables, and conclusions.

### Originality, Ethics, and Reproducibility

This manuscript is original, has not been published previously, and is not under consideration elsewhere. All authors have approved the submission and declare no competing interests. All code, unit tests, switched PSIM manifests, archived checkpoints, and analysis artifacts are publicly maintained on GitHub to support transparent verification and reproducibility.

Thank you for your time and consideration.

Sincerely,

Ignacio Martin-Salinas (Corresponding author)  
Department of Electronic Technology, Universidad Carlos III de Madrid  
Av. de la Universidad 30, 28911 Leganés, Madrid, Spain
