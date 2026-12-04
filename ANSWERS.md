# Answer key

| # | Answer |
|---|---|
| 1 | A |
| 2 | C |
| 3 | A |
| 4 | D |
| 5 | D |
| 6 | C |
| 7 | B |
| 8 | D |
| 9 | B |
| 10 | B |
| 11 | C |
| 12 | B |
| 13 | B |
| 14 | C |
| 15 | A |
| 16 | C |
| 17 | A |
| 18 | C |
| 19 | D |
| 20 | A |
| 21 | B |
| 22 | D |
| 23 | C |
| 24 | B |
| 25 | A |
| 26 | D |
| 27 | A |
| 28 | C |
| 29 | C |
| 30 | D |

## Explanations

**1. A.** Qiskit labels are little endian: the rightmost character acts on qubit 0. So Z is on qubit 0 and X on qubit 1.

**2. C.** a.compose(b) applies a first and then b, so the matrix is Y·X = -iZ. By contrast a.dot(b) (also a @ b) is X·Y = iZ.

**3. A.** H X H = Z. compose chains the gates in application order H, X, H.

**4. D.** from_sparse_list places Z on qubits 0 and 3. In the little endian label qubit 0 is the rightmost character, so the label is ZIIZ.

**5. D.** simplify() sums duplicate Pauli terms and drops terms whose coefficient is (close to) zero. XX cancels out, leaving 2·ZZ.

**6. C.** "mpl" returns a matplotlib Figure. "text" returns a TextDrawing, "latex_source" returns a LaTeX string, and print(qc) only prints the text drawing.

**7. B.** plot_distribution normalizes the data so the bars sum to 1. plot_histogram shows the raw counts. The other two plot quantum states, not measurement data.

**8. D.** plot_bloch_multivector draws the reduced state of each qubit. For a maximally entangled state each reduced state is I/2, whose Bloch vector is zero.

**9. B.** Layers: h(0) | cx(0,1) | cx(1,2) and x(0) in parallel. x(0) only has to wait for cx(0,1), so the depth is 3.

**10. B.** Classical conditions use the control flow builder if_test. The legacy c_if / condition interface was removed in Qiskit 2.0.

**11. C.** Both if_test (with or without an else block) produce a single IfElseOp, whose name is 'if_else'.

**12. B.** A positional list is matched to qc.parameters, which is sorted by name (a, b), not by insertion order. So a = 1 (ry) and b = 2 (rx).

**13. B.** real_amplitudes has one RY layer per repetition plus a final layer: (reps + 1) × num_qubits = 3 × 3 = 9.

**14. C.** Since Qiskit 1.3 the default for transpile() and generate_preset_pass_manager() is optimization_level=2 (unless changed in the user config file).

**15. A.** StagedPassManager.stages for a preset pass manager is (init, layout, routing, translation, optimization, scheduling).

**16. C.** Up to global phase H = RZ(π/2) · SX · RZ(π/2), so the result is two rz gates and one sx.

**17. A.** Batch is for independent jobs and parallelizes their classical pre-processing. Sessions suit iterative workloads, and the docs state: "Open Plan users cannot submit session jobs." (DOC: Execution modes guide)

**18. C.** Primitives take the execution context through the mode argument: a backend (job mode), a Session or a Batch.

**19. D.** SamplerV2 results are indexed by PUB. Data is stored per classical register, and measure_all() creates a register named 'meas'.

**20. A.** SamplerV2 supports error suppression (dynamical decoupling, Pauli twirling) but has no resilience levels. Those, ZNE and measurement mitigation are Estimator options, so you would implement your own mitigation for Sampler.

**21. B.** StatevectorSampler defaults to default_shots=1024. Note the IBM Runtime SamplerV2 defaults to 4096 shots.

**22. D.** A SparsePauliOp is one observable, the sum ZZ + XX. For the Bell state ⟨ZZ⟩ = ⟨XX⟩ = 1, so evs is a single value 2.0. Pass a list of observables to get one value per term.

**23. C.** Default: 1. Level 1 = TREX (twirled readout error extinction). Level 2 = level 1 + zero noise extrapolation and gate twirling. (DOC: Estimator noise management guide)

**24. B.** Default: 0.015625 = 1/sqrt(4096). Precision ε needs on the order of 1/ε² shots. (StatevectorEstimator, the local reference, defaults to 0.0.)

**25. A.** Observables must match the ISA circuit's physical qubits. apply_layout maps the virtual qubits to physical ones and pads to the backend width (5 qubits here).

**26. D.** QiskitRuntimeService.job(job_id) returns the RuntimeJobV2. service.jobs(...) lists several jobs with filters.

**27. A.** RuntimeJobV2.status() returns a plain string: one of INITIALIZING, QUEUED, RUNNING, CANCELLED, DONE, ERROR.

**28. C.** OpenQASM 3 uses typed declarations (bit[2] c; qubit[2] q;). creg c[2]; is the OpenQASM 2 syntax.

**29. C.** OpenQASM 2 programs include "qelib1.inc"; OpenQASM 3 programs include "stdgates.inc".

**30. D.** qasm3.loads parses OpenQASM 3 (it needs the qiskit-qasm3-import package). from_qasm_str and qasm2.loads only understand OpenQASM 2; qasm3.dumps exports.
