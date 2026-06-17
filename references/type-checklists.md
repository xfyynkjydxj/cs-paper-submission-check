# Type-Specific Pre-Submission Checklists

Use only the sections relevant to the manuscript. If a paper spans multiple types, apply the primary type fully and the secondary type only to the relevant sections.

## Theory Papers

Applies to algorithm analysis, approximation algorithms, optimization theory, game models, cryptographic proofs, consensus proofs, formal verification, computational theory, graph theory, queueing theory, probability models, blockchain economics, and resource allocation models.

Reviewer questions:

- Is the problem definition strict?
- Are inputs, outputs, objective functions, constraints, and symbols defined?
- Are assumptions realistic and stated before use?
- Are theorem statements precise?
- Do proofs cover all cases?
- Are there skipped steps hidden by phrases such as "obvious" or "trivial"?
- Is the complexity analysis correct for all relevant parameters?
- Are boundary conditions and applicability limits stated?

Common risks:

- Claiming optimality without proof.
- Proving a local property but claiming a global property.
- Assuming all nodes are honest in a security context.
- Reporting `O(n)` while the method scans edges, shards, communities, or candidates.

## Method Design Papers

Applies to new algorithms, frameworks, models, protocols, schedulers, optimization methods, detection methods, allocation mechanisms, and training strategies.

Reviewer questions:

- Why is a new method needed?
- What problem does each module solve?
- How is the method different from the closest work?
- Is there pseudocode or an implementable algorithm?
- Are inputs, outputs, parameters, initialization, tie-breaking, and edge cases specified?
- Is there a complexity analysis?
- Does ablation show the contribution of each module?
- Are baselines strong enough?

Required evidence:

- Full method vs. removing each proposed module.
- Parameter sensitivity for important parameters.
- Fair comparison with close baselines.
- Explanation of why gains occur.

High-risk signal: the method looks like a simple combination of known tools without a new coupling logic.

## System Architecture Papers

Applies to blockchain systems, distributed systems, cloud-edge systems, database systems, network protocols, security systems, software platforms, compilers/runtimes, and big-data platforms.

Reviewer questions:

- What real bottleneck does the system solve?
- What are the system inputs, outputs, nodes, data flow, control flow, and failure modes?
- Which part is the paper's contribution and which part is existing infrastructure?
- Is the evaluation a prototype, simulation, trace-driven simulation, analytical model, emulation, or deployment?
- Are throughput, latency, resource consumption, scalability, communication overhead, storage overhead, fault tolerance, tail latency, and recovery measured where relevant?
- Are load, scale, node count, failure ratio, and parameters varied?

Required evidence:

- End-to-end architecture figure that shows responsibilities and interactions.
- Performance under multiple scales or workloads.
- Honest labeling of simulation vs. deployment.

## Engineering Application Papers

Applies to blockchain traceability systems, smart city systems, medical information systems, educational platforms, enterprise systems, agricultural IoT, traffic scheduling, industrial inspection, software platforms, and applied AI systems.

Reviewer questions:

- Is the application scenario real and specific?
- Is the pain point transformed into a research problem?
- Is the technical solution matched to that problem?
- Is the system more than a function list?
- Are there metrics such as response time, throughput, storage overhead, user satisfaction, accuracy, business efficiency, cost reduction, security, or usability?
- Is there a case study, test scenario, screenshots, deployment notes, or performance test?

High-risk signal: the paper reads like a project report with login, registration, query, and management functions but no research question.

## Experimental Evaluation / Benchmark Papers

Applies to algorithm comparison, system performance evaluation, blockchain protocol analysis, tool testing, robustness analysis, dataset benchmarks, and benchmark papers.

Reviewer questions:

- Are research questions clear and measurable?
- Are baselines fair?
- Are metrics suited to the task?
- Are data and settings reproducible?
- Are results interpreted rather than merely repeated?
- Are stability, random seeds, standard deviation, confidence interval, or significance discussed when needed?
- Are unfavorable results reported or explained?

Good RQ examples:

- How does the method affect cross-shard transaction ratio as the number of shards increases?
- Which module contributes most to structural stability?
- What runtime overhead is introduced under different graph sizes?

Each result paragraph should include phenomenon, number, reason, and answer to the RQ.

## Security and Privacy Papers

Applies to blockchain privacy, differential privacy, access control, intrusion detection, malware detection, vulnerability detection, smart contract security, cryptographic protocols, identity authentication, data desensitization, and federated learning security.

Reviewer questions:

- Is the threat model explicit?
- What does the attacker know, control, and want?
- What can the attacker not do?
- What security or privacy goal is claimed?
- Is the guarantee formal, empirical, or heuristic?
- Are adaptive attacks considered where relevant?
- Are attack success rate, precision, recall, false positive rate, leakage, reconstruction, inference accuracy, overhead, latency, or communication cost measured?

Do not equate:

- Differential privacy
- k-anonymity
- Perturbation
- Encryption
- Access control
- Obfuscation
- Robustness to incomplete observation

Only call a method privacy-preserving when the claim matches the stated model and evidence.

## Software Engineering Empirical Papers

Applies to defect prediction, code quality, open-source community analysis, code generation evaluation, software testing, requirements engineering, maintenance, technical debt, developer behavior, and mining software repositories.

Reviewer questions:

- Is the dataset real and representative?
- Is sampling reasonable?
- Are labels reliable?
- Is there data leakage?
- Is there chronological split when future information is a risk?
- Is there cross-project validation where appropriate?
- Are metrics suitable for class imbalance?
- Is there a threats-to-validity section?

Threats to validity should include controls, not just weaknesses:

- Internal validity
- External validity
- Construct validity
- Conclusion validity

## AI / Machine Learning Papers

Applies to classifiers, predictors, graph neural networks, Transformers, multimodal models, federated learning, transfer learning, LLM applications, anomaly detection, and recommender systems.

Reviewer questions:

- Is the dataset sufficient and appropriate?
- Are train/validation/test splits fair?
- Are baselines strong and recent?
- Are all models tuned fairly?
- Are average and best results distinguished?
- Are ablations complete?
- Are parameter sensitivity and stability reported?
- Are failure cases analyzed?
- Are generalization experiments included?
- Is training cost reported when relevant?

High-risk signal: only one dataset, weak baselines, no ablation, and universal claims.

## Blockchain and Distributed Systems Papers

Often combine method, system, theory, security, and experimental-evaluation standards.

Extra reviewer questions:

- Is the consensus, shard, node, validator, transaction, or graph model explicit?
- Are Byzantine, crash, churn, network-delay, and adversary assumptions clear?
- Are cross-shard transactions, communication overhead, load balance, latency, throughput, reconfiguration cost, and security probability measured where relevant?
- Does privacy wording distinguish hiding identities, perturbing graph edges, unlinkability, encryption, and formal privacy?
- Are simulation assumptions held constant across baselines?

Common risks:

- Overclaiming deployment performance from simulation.
- Claiming security without a threat model.
- Claiming temporal stability without longitudinal evaluation.
- Treating transaction graph perturbation as strict privacy without formal guarantee.

## Survey / SoK / Taxonomy Papers

Applies to systematic reviews, literature reviews, technology-route analyses, SoK papers, taxonomies, surveys, and comparative studies.

Reviewer questions:

- Is the search scope clear?
- Are inclusion and exclusion criteria stated?
- Is there a taxonomy rather than a list?
- Are representative papers covered?
- Are comparison dimensions meaningful?
- Are open challenges and future directions specific?
- Are timeline and comparison tables included where useful?

Required elements:

- Taxonomy
- Comparison table
- Timeline or development map when relevant
- Open challenges
- Future directions
- Selection criteria
- Inclusion/exclusion criteria
