# Related work and attribution

The project uses established quantum channel theory and the environment-assisted correction framework. Its additional results concern exact optima for a single isotropic exchange collision with an initially maximally mixed bath, with the physically accessible measurement and feedback class stated explicitly.

## Classical feedback and mixed initial environments

- M. Gregoratti and R. F. Werner, **Quantum Lost and Found**, *Journal of Modern Optics* **50**, 915–933 (2003), [doi:10.1080/09500340308234541](https://doi.org/10.1080/09500340308234541), [preprint](https://arxiv.org/abs/quant-ph/0209025). Theorem 1 gives the pure-environment relationship between available measurements and Kraus representations. Proposition 8 gives the optimal polar feedback for a completely refined single-Kraus outcome. Section VI also provides a mixed-environment counterexample to transferring the pure-environment correction conclusion without its access hypothesis. These principles are inherited. Our mixed physical-bath objective has several Kraus operators per observed outcome; its exact CPTP optimum and sharp change of optimizer do not follow from the fine-record polar result.
- M. Gregoratti and R. F. Werner, **On quantum error-correction by classical feedback in discrete time**, *Journal of Mathematical Physics* **45**, 2600–2612 (2004), [doi:10.1063/1.1758320](https://doi.org/10.1063/1.1758320), [preprint](https://arxiv.org/abs/quant-ph/0403092). This develops criteria for correction with specified measured environmental records and examines optimal qubit feedback. The present task optimizes the detector and recovery for a different access-restricted dilation; it does not claim a new general feedback formalism.
- B. Trendelkamp-Schroer, J. Helm and W. T. Strunz, **Environment-assisted error correction of single-qubit phase damping**, *Physical Review A* **84**, 062314 (2011), [doi:10.1103/PhysRevA.84.062314](https://doi.org/10.1103/PhysRevA.84.062314), [preprint](https://arxiv.org/abs/1110.4806). Section IV examines mixed initial environments in phase damping, including the failure of a naive transfer of pure-environment correction prescriptions. The current exchange model and optimization over arbitrary deterministic conditional channels are different.

## Local measurement, assistance and collisions

- T. Laustsen, F. Verstraete and S. J. van Enk, **Local vs. joint measurements for the entanglement of assistance**, *Quantum Information and Computation* **3**, 64–83 (2003), [doi:10.26421/QIC3.1-6](https://doi.org/10.26421/QIC3.1-6), [preprint](https://arxiv.org/abs/quant-ph/0206192). The distinction between local and joint measurements by two assistants is established in this work. Here the two assistants hold the physical bath and its actual purifier after one specified collision, and the optimized score is reference-inclusive channel fidelity. In addition to exact separable and joint endpoints, the detector-frontier theorem prices every admitted effect Schmidt number.
- A. Harwood, M. Brunelli and A. Serafini, **Unified collision model of coherent and measurement-based quantum feedback**, *Physical Review A* **108**, 042413 (2023), [doi:10.1103/PhysRevA.108.042413](https://doi.org/10.1103/PhysRevA.108.042413). This studies coherent and measured controllers within collision-based control; its partial-SWAP example uses an indirect controller with a second contact. The present comparison has one collision, a classical report, and direct conditional trace-preserving feedback on the receiving system. It does not optimize a two-contact controller or its energetic resources.

## Noisy records and separable effects

- M. Horodecki, P. Horodecki and R. Horodecki, **Separability of mixed states: necessary and sufficient conditions**, *Physics Letters A* **223**, 1–8 (1996), [doi:10.1016/S0375-9601(96)00706-2](https://doi.org/10.1016/S0375-9601(96)00706-2), [preprint](https://arxiv.org/abs/quant-ph/9605038). Positivity under partial transpose characterizes separability in two-qubit systems. This criterion is inherited; the explicit four-effect positive-PPT construction and all-trial threshold under the specified hidden-replacement channel are the new joint result.
- [Noisy-Environment-Feedback](https://github.com/GoGoKo699/Noisy-Environment-Feedback) provides the noisy-report effective-POVM map and trace-one receiver relaxation; the [joint result here](../research/noisy-separable-feedback.md) retains the physical restriction across bath and purifier.

## Educational foundation

- J. Watrous, *The Theory of Quantum Information*, Cambridge University Press (2018), [doi:10.1017/9781316848142](https://doi.org/10.1017/9781316848142), [author's page](https://jhwatrous.github.io/books-and-courses.html). Relevant chapters and links are in the [learning bridge](../learning/README.md).

The known full-purification Bell correction endpoint has the standard teleportation interpretation at complete SWAP. The project derives the intermediate, access-dependent fidelity optima; it does not present teleportation, the existence of mixed-environment limitations, or single-Kraus polar correction as new.

Machine-readable citations: [references.bib](references.bib).
