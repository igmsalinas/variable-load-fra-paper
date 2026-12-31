# Cover Letter — Machine Learning with Applications

Dear Editor-in-Chief and Editorial Board of *Machine Learning with Applications*,

Please consider for publication our original research article entitled:

> **Physics-Informed Negative Sampling for Anomaly Detection in Buck-Converter Frequency Responses under Variable Load**
> by Ignacio Martin-Salinas, Jose A. Belloch, Adrián Amor-Martín, Pablo Zumel, and Cristina Fernandez (Universidad Carlos III de Madrid, Spain).

### Scientific Contribution and Fit for *Machine Learning with Applications*

Frequency-response analysis can reveal gradual component wear in a DC--DC converter, but the operating load changes the same response and can hide it. In our simulated buck converter, moving from $2$ to $8\,\Omega$ raises the resonant peak by $9.1\,\mathrm{dB}$, far more than most resistive faults do. We study whether a circuit model evaluated at one nominal load can generate useful training faults when only healthy responses are available and the load is unknown.

The answer is useful to readers who combine domain models with contrastive learning. Replacing heuristic perturbations with circuit-based ones raises mean F1 from 0.69 to 0.94 across ten paired training runs ($p = 0.002$), mainly because faults in the equivalent series resistance of the capacitor and the inductor become detectable. A control with random smooth perturbations of the same size and energy in each frequency band reaches the same mean F1. We therefore credit the circuit model with setting the size and frequency placement of the training faults, not with their exact shape.

We also compare the network with a demanding alternative: fitting the circuit model directly. Fitting is better on clean data (F1 of 0.96). With synthetic noise of $0.15\,\mathrm{dB}$ and $0.75^\circ$ and thresholds fixed on clean data, uniformly weighted fitting flags every healthy sweep, whereas the network flags 6.4%. This advantage is limited to those conditions and that comparator: two other detectors raise slightly fewer false alarms, but miss most inductor-resistance faults and practically all isolated switch-resistance faults.

The limits are part of the contribution. On an independent cohort of units, which played no part in model selection, the network finds 78% of isolated in-band faults and flags 8.3% of healthy sweeps. At an assumed fault prevalence of 5%, about two in three alarms would be false. Setting the threshold on healthy sweeps reserved for that purpose did not reduce these false alarms. They rise to 41% when the healthy data omit a central load interval.

**Use of labels.** Network weights, reference data and alarm thresholds use healthy sweeps only. The encoder family, however, was chosen among five architectures using the labeled benchmark test split, so the benchmark scores may be optimistic. The manuscript says so and relies on the independent cohort as the cleaner estimate. All evidence comes from switched simulation in continuous conduction; we make no claim about hardware.

### Differentiation from Prior and Companion Work

- **Contrast with Miao et al. (IEEE TPEL, 2024):** Miao et al. applied hierarchical contrastive learning to output-voltage ripple waveforms of a buck converter, localizing soft faults and validating on hardware while training on both healthy and faulty labeled states. Our study addresses the complementary regime where only healthy broadband FRA sweeps are available during commissioning, the operating load is unmeasured at test time, and circuit physics supplies counterfactual fault views.
- **Separation from our companion embedded-systems manuscript:** Our group has prepared a separate computer-systems manuscript (*Validated TensorRT Optimization of Self-Supervised Power-Converter Anomaly Detectors on Jetson Nano*, targeting *The Journal of Supercomputing*) that benchmarks $60$ runtime--precision--encoder deployment configurations (Keras, TFLite, ONNX Runtime, TensorRT; FP32/FP16/INT8), streaming latency, unified memory, and INA3221 rail power consumption on an NVIDIA Jetson Nano using an archived fixed-load ($4\,\Omega$) benchmark. The present MLWA manuscript is completely distinct in scientific question, datasets (a variable-load benchmark, a matched-pair audit and an independent cohort), physical modeling, baseline comparators, figures, tables, and conclusions.

### Originality, Ethics, and Reproducibility

This manuscript is original, has not been published previously, and is not under consideration elsewhere. All authors have approved the submission and declare no competing interests. All code, unit tests, switched PSIM manifests, archived checkpoints, and analysis artifacts are publicly maintained on GitHub to support transparent verification and reproducibility.

Thank you for your time and consideration.

Sincerely,

Ignacio Martin-Salinas (Corresponding author)  
Department of Electronic Technology, Universidad Carlos III de Madrid  
Av. de la Universidad 30, 28911 Leganés, Madrid, Spain
