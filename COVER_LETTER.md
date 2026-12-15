# Cover Letter — Machine Learning with Applications

Dear Editor-in-Chief and Editorial Board of *Machine Learning with Applications*,

Please consider for publication our original research article entitled:

> **Physics-Informed Negative Sampling for Anomaly Detection in Buck-Converter Frequency Responses under Variable Load**
> by Ignacio Martin-Salinas, Jose A. Belloch, Adrián Amor-Martín, Pablo Zumel, and Cristina Fernandez (Universidad Carlos III de Madrid, Spain).

### Scientific Contribution and Fit for *Machine Learning with Applications*

Condition monitoring of switched-mode DC--DC converters using broadband small-signal frequency-response analysis (FRA) faces a major operating-point confound: legitimate load variations alter output-filter damping by roughly $8.5\,\mathrm{dB}$ around resonance, obscuring subtle resistive degradations ($\mathrm{ESR}_C$, $\mathrm{ESR}_L$, $R_{\mathrm{ds},1}$) and causing standard one-class detectors, reconstruction autoencoders, and generic time-series contrastive augmentations to fail under strict zero-anomaly-label calibration.

In this paper, we propose and rigorously evaluate **sensorless physics-informed negative sampling** within a contrastive self-attention autoencoder (`CARLA-Transformer`). By multiplying measured healthy variable-load complex spectra by analytical state-space-averaged (SSA) transfer-function ratios evaluated at the fixed nominal $4\,\Omega$ load, the detector trains solely on healthy sweeps without real fault examples or online load sensors, receiving only the complex frequency response at inference time. Across ten paired seeds on a switched Altair PSIM 2026 synchronous buck benchmark ($R_{\mathrm{out}} \in [2, 8]\,\Omega$), changing only the negative generator from generic heuristics to nominal-load SSA ratios increases mean zero-label $\mathrm{F1}_{0.975}$ from $0.6868$ to $0.9417 \pm 0.0128$ (paired sign-flip $p = 0.00195$) and prevalence-adjusted average precision ($\pi = 5\%$) to $0.9126 \pm 0.0308$, improving isolated capacitor and inductor ESR recall to $89.6\%$ and $92.4\%$ versus $71.4\%$ and $66.7\%$ for Ledoit--Wolf Mahalanobis scoring.

To establish clearly when physics-informed representation learning is advantageous over direct physical modeling and linear subspaces, we introduce a bounded nonlinear least-squares SSA healthy-manifold residual comparator with unknown load and separate frozen-threshold noise shift from matched recalibration across seven polar FRA jitter levels. While uniform-$L_2$ physical fitting achieves higher accuracy on noiseless simulated sweeps ($\mathrm{F1} = 0.9640$), even minor measurement jitter ($0.05\text{--}0.15\,\mathrm{dB}$) induces $100/100$ frozen false-alarm collapse in uniform-$L_2$ SSA fitting, retrospective rank-8 PCA, and Ledoit--Wolf, and drops uniform-$L_2$ SSA $\mathrm{AP}_{0.05}$ to $0.6995$ at $0.15\,\mathrm{dB}$, whereas the frozen SSA-ratio Transformer maintains $\mathrm{F1} = 0.9364$, $6.1/100$ false alarms, and $\mathrm{AP}_{0.05} = 0.9009$. We further substantiate both strengths and operational limits through a five-mode Leave-One-Fault-Out (LOFO) study, $147$ matched healthy--fault PSIM sweeps auditing the nominal-load ratio discrepancy directly, a $280$-sweep independent PSIM cohort covering near-tolerance guard-band severities, and strict unseen-load holdout retraining.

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
