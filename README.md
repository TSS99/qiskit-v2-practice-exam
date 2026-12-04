# Qiskit v2.x Certification Practice Exam

30 multiple choice questions for the **IBM Certified Quantum Computation using Qiskit v2.x Developer, Associate** exam,
mapped to the 8 topic areas of the official exam syllabus.

* One correct answer per question. Try them without running code first, then check [ANSWERS.md](ANSWERS.md).
* Every answer is checked by running code: `exam.py` holds each question with a check, and `verify.py` runs them all
  (last run: all 30 pass on Qiskit 2.6.3 and qiskit-ibm-runtime 0.52.1). Two questions also rest on IBM Quantum documentation, cited in the answer key.

```bash
pip install -r requirements.txt
python verify.py
```

| Section | Questions |
|---|---|
| Perform quantum operations | 1 to 5 |
| Visualize circuits, measurements and states | 6 to 8 |
| Create quantum circuits | 9 to 16 |
| Run quantum circuits | 17 to 18 |
| Use the sampler primitive | 19 to 21 |
| Use the estimator primitive | 22 to 25 |
| Retrieve and analyze results | 26 to 27 |
| Operate with OpenQASM | 28 to 30 |

## Perform quantum operations

### Question 1

Which statement correctly describes the operator Pauli("XZ")?

```python
from qiskit.quantum_info import Pauli
p = Pauli("XZ")
```

- **A.** Z acts on qubit 0 and X acts on qubit 1
- **B.** X acts on qubit 0 and Z acts on qubit 1
- **C.** It is the single qubit product X·Z acting on qubit 0
- **D.** The label is invalid because Pauli labels must be lowercase

### Question 2

What does the following expression return?

```python
from qiskit.quantum_info import Pauli
Pauli("X").compose(Pauli("Y"))
```

- **A.** `Pauli('iZ')`
- **B.** `Pauli('Z')`
- **C.** `Pauli('-iZ')`
- **D.** `Pauli('-Z')`

### Question 3

The operator below is equivalent (up to global phase) to which single gate?

```python
from qiskit.quantum_info import Operator
from qiskit.circuit.library import HGate, XGate
op = Operator(HGate()).compose(XGate()).compose(HGate())
```

- **A.** ZGate
- **B.** XGate
- **C.** YGate
- **D.** IGate

### Question 4

What is the label of the single Pauli term in op?

```python
from qiskit.quantum_info import SparsePauliOp
op = SparsePauliOp.from_sparse_list([("ZZ", [0, 3], 1.0)], num_qubits=4)
```

- **A.** ZZII
- **B.** IIZZ
- **C.** IZZI
- **D.** ZIIZ

### Question 5

What does op contain after simplify()?

```python
from qiskit.quantum_info import SparsePauliOp
op = SparsePauliOp(["XX", "ZZ", "XX"], coeffs=[1, 2, -1]).simplify()
```

- **A.** Three terms: XX, ZZ, XX with coefficients 1, 2, -1
- **B.** It raises an error because XX appears twice
- **C.** Two terms: XX with coefficient 0 and ZZ with coefficient 2
- **D.** One term: ZZ with coefficient 2


## Visualize circuits, measurements and states

### Question 6

Which call returns a matplotlib Figure of the circuit qc?

- **A.** `qc.draw("text")`
- **B.** `qc.draw("latex_source")`
- **C.** `qc.draw("mpl")`
- **D.** `print(qc)`

### Question 7

You have counts from 4096 shots and want a bar chart whose bar heights are probabilities (count / shots). Which function plots this directly from the counts dictionary?

- **A.** `plot_histogram(counts)`
- **B.** `plot_distribution(counts)`
- **C.** `plot_state_city(counts)`
- **D.** `plot_bloch_multivector(counts)`

### Question 8

You call plot_bloch_multivector on the Bell state below. What do the two Bloch spheres show?

```python
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector
qc = QuantumCircuit(2); qc.h(0); qc.cx(0, 1)
state = Statevector(qc)
```

- **A.** Both vectors point to +Z
- **B.** Both vectors point to +X
- **C.** Qubit 0 is on the equator and qubit 1 is at the north pole
- **D.** Both vectors have zero length (each single qubit state is maximally mixed)


## Create quantum circuits

### Question 9

What is qc.depth()?

```python
from qiskit import QuantumCircuit
qc = QuantumCircuit(3)
qc.h(0)
qc.cx(0, 1)
qc.cx(1, 2)
qc.x(0)
```

- **A.** 2
- **B.** 3
- **C.** 4
- **D.** 5

### Question 10

In Qiskit 2.x, which code applies X to qubit 1 only when classical bit 0 was measured as 1?

```python
from qiskit import QuantumCircuit
qc = QuantumCircuit(2, 1)
qc.h(0)
qc.measure(0, 0)
```

- **A.** `qc.x(1).c_if(0, 1)`
- **B.**
  ```python
  with qc.if_test((qc.clbits[0], 1)):
      qc.x(1)
  ```
- **C.** `qc.x(1, condition=(0, 1))`
- **D.** `qc.x(1); qc.c_if(qc.clbits[0], 1)`

### Question 11

After building this circuit, which operation name appears in qc.count_ops()?

```python
qc = QuantumCircuit(2, 1)
qc.h(0)
qc.measure(0, 0)
with qc.if_test((qc.clbits[0], 1)) as else_:
    qc.x(1)
with else_:
    qc.h(1)
```

- **A.** if_test
- **B.** c_if
- **C.** if_else
- **D.** switch_case

### Question 12

What angles do the rx and ry gates in bound get?

```python
from qiskit import QuantumCircuit
from qiskit.circuit import Parameter
pb = Parameter("b")
pa = Parameter("a")
qc = QuantumCircuit(1)
qc.rx(pb, 0)
qc.ry(pa, 0)
bound = qc.assign_parameters([1, 2])
```

- **A.** `rx = 1, ry = 2`
- **B.** `rx = 2, ry = 1`
- **C.** It raises an error: a list needs ParameterVector parameters
- **D.** `rx = 1, ry = 1`

### Question 13

How many parameters does this ansatz have?

```python
from qiskit.circuit.library import real_amplitudes
ansatz = real_amplitudes(3, reps=2)
```

- **A.** 6
- **B.** 9
- **C.** 12
- **D.** 18

### Question 14

If you call transpile(qc, backend) without optimization_level in Qiskit 2.x, which level is used?

- **A.** 0
- **B.** 1
- **C.** 2
- **D.** 3

### Question 15

In what order do the stages of a preset pass manager run?

- **A.** init, layout, routing, translation, optimization, scheduling
- **B.** init, translation, layout, routing, optimization, scheduling
- **C.** layout, init, routing, optimization, translation, scheduling
- **D.** init, layout, optimization, routing, translation, scheduling

### Question 16

A circuit with a single H gate is transpiled with basis_gates=['rz', 'sx', 'x', 'cx'] and optimization_level=1. What does count_ops() return?

- **A.** `{'h': 1}`
- **B.** `{'rz': 1, 'sx': 1}`
- **C.** `{'rz': 2, 'sx': 1}`
- **D.** `{'sx': 2, 'x': 1}`


## Run quantum circuits

### Question 17

An Open Plan user wants to submit 50 independent circuits (no classical feedback between jobs) for the best throughput. Which execution mode should they use?

- **A.** Batch
- **B.** Session
- **C.** Dedicated mode
- **D.** Sessions with max_time=0

### Question 18

Inside a session, how do you create a SamplerV2 so that its jobs run in that session?

```python
from qiskit_ibm_runtime import Session, SamplerV2
with Session(backend=backend) as session:
    sampler = ...
```

- **A.** `SamplerV2(session=session)`
- **B.** `SamplerV2(backend=session)`
- **C.** `SamplerV2(mode=session)`
- **D.** `session.sampler()`


## Use the sampler primitive

### Question 19

qc ends with qc.measure_all(). After result = sampler.run([qc]).result(), how do you get the counts?

- **A.** `result.get_counts()`
- **B.** `result.quasi_dists[0]`
- **C.** `result[0].data.c.get_counts()`
- **D.** `result[0].data.meas.get_counts()`

### Question 20

Which of these is a valid SamplerV2 option setting in qiskit-ibm-runtime?

- **A.** `sampler.options.dynamical_decoupling.enable = True`
- **B.** `sampler.options.resilience_level = 1`
- **C.** `sampler.options.zne_mitigation = True`
- **D.** `sampler.options.measure_mitigation = True`

### Question 21

What is the num_shots of the result below (the PUB sets no shots)?

```python
from qiskit.primitives import StatevectorSampler
pub_result = StatevectorSampler().run([qc]).result()[0]
pub_result.data.meas.num_shots
```

- **A.** 1000
- **B.** 1024
- **C.** 4096
- **D.** 8192


## Use the estimator primitive

### Question 22

What is result[0].data.evs for this Bell state PUB?

```python
from qiskit.quantum_info import SparsePauliOp
from qiskit.primitives import StatevectorEstimator
# bell: h(0); cx(0, 1)   (no measurements)
obs = SparsePauliOp(["ZZ", "XX"])
result = StatevectorEstimator().run([(bell, obs)]).result()
```

- **A.** `array([1., 1.])`
- **B.** 1.0
- **C.** 0.0
- **D.** 2.0

### Question 23

For EstimatorV2 in qiskit-ibm-runtime, which statement about resilience_level is correct?

- **A.** Level 1 is the default and applies Probabilistic Error Cancellation
- **B.** Level 2 is the default and applies only measurement twirling
- **C.** Level 1 is the default (TREX readout mitigation); level 2 adds ZNE and gate twirling
- **D.** Level 0 is the default; levels 1 and 2 are Sampler only

### Question 24

What is EstimatorV2's default_precision in qiskit-ibm-runtime when none is given?

- **A.** 0.01
- **B.** 0.015625
- **C.** 0.0 (exact)
- **D.** 0.1

### Question 25

You transpiled a 2 qubit circuit for a 5 qubit backend (isa_circuit). How do you prepare the observable obs = SparsePauliOp('ZZ') for EstimatorV2?

- **A.** `obs.apply_layout(isa_circuit.layout)`
- **B.** `transpile(obs, backend)`
- **C.** `obs.expand(SparsePauliOp('III'))`
- **D.** No change is needed; the estimator pads observables automatically


## Retrieve and analyze results

### Question 26

How do you retrieve a job you submitted earlier, given its job ID?

```python
from qiskit_ibm_runtime import QiskitRuntimeService
service = QiskitRuntimeService()
```

- **A.** `service.retrieve_job(job_id)`
- **B.** `service.get_result(job_id)`
- **C.** `RuntimeJobV2(job_id)`
- **D.** `service.job(job_id)`

### Question 27

What does job.status() return for a finished RuntimeJobV2?

- **A.** The string 'DONE'
- **B.** JobStatus.DONE from qiskit.providers
- **C.** True
- **D.** The integer 0


## Operate with OpenQASM

### Question 28

qiskit.qasm3.dumps(QuantumCircuit(2, 2)) declares the classical register as:

- **A.** `creg c[2];`
- **B.** `bit c[2];`
- **C.** `bit[2] c;`
- **D.** `int[2] c;`

### Question 29

Which standard gate include files do Qiskit's OpenQASM 2 and OpenQASM 3 exporters emit?

- **A.** OpenQASM 2: stdgates.inc, OpenQASM 3: qelib1.inc
- **B.** Both use qelib1.inc
- **C.** OpenQASM 2: qelib1.inc, OpenQASM 3: stdgates.inc
- **D.** Neither emits an include line

### Question 30

Which call turns an OpenQASM 3 program string into a QuantumCircuit?

```python
src = """OPENQASM 3.0;
include "stdgates.inc";
qubit[2] q;
h q[0];
cx q[0], q[1];
"""
```

- **A.** `QuantumCircuit.from_qasm_str(src)`
- **B.** `qiskit.qasm2.loads(src)`
- **C.** `qiskit.qasm3.dumps(src)`
- **D.** `qiskit.qasm3.loads(src)`
