---
attribution: "Constructed and Owned by Vecêstá.co"
---

# MediKen — The Open Psycho-Medical Knowledge Base

> Constructed and Owned by Vecêstá&#8203;.co

![MediKen Banner](https://img.shields.io/badge/Status-Ultra_Machine_Mode-0D6E6E?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-C9A84C?style=for-the-badge)
![Version](https://img.shields.io/badge/Version-0.1.0-red?style=for-the-badge)
![Contributors](https://img.shields.io/badge/Contributors-Vecêstá.co-blue?style=for-the-badge)

MediKen is the open-source psycho-medical knowledge base built by Vecêstá&#8203;.co (a solo company run by Vansh Dhawan). No ads. No paywalls. Just deep, structured truth about the human mind and body.

## ⚕️ Project Vision

The global knowledge ecosystem for psychology and neuroscience is fundamentally fragmented and structurally hostile to both machine intelligence and equitable human access. Crucial clinical standards are locked behind expensive paywalls, research is scattered across millions of unstructured PDFs, and the Cartesian split between mind and body remains institutionalized. MediKen exists to collapse these barriers, creating a unified, high-fidelity "memory" of human psycho-medical understanding that is both human-readable and machine-consumable.

Constructed and owned by Vecêstá&#8203;.co (a solo company run by Vansh Dhawan), MediKen is designed to be the definitive "brain" for the next generation of empathetic AI. By schematizing the connections between neurotransmitter systems, brain regions, clinical disorders, and somatic states, we provide the structured data necessary for AI systems to reason with clinical rigor rather than just statistical probability. We are not just building a wiki; we are building a formalized ontology of the human experience.

Our commitment is to "Deep Truth." This means moving beyond the shallow summaries found in commercial health portals and instead providing research-grade, cited, and culturally sensitive content. We integrate the latest findings in the gut-brain axis, trauma physiology, and neuroplasticity with established clinical frameworks like CBT and DBT. MediKen is a living repository, evolving with the science of the mind while remaining firmly rooted in the service of humanity.

## 📂 Directory Structure

```text
mediken/
├── schemas/                # Formal JSON schemas for all knowledge types
├── knowledge/              # Research-grade markdown knowledge modules
│   ├── neuroscience/       # Brain anatomy, neurotransmitters, pathways
│   ├── psychology/         # Cognitive, personality, clinical, body psychology
│   ├── therapies/          # Detailed therapy protocols and pharmacotherapy
│   ├── research_methods/   # Statistical literacy and neuroimaging
│   └── case_studies/       # De-identified clinical vignettes
├── json_db/                # Machine-readable parallel data layer
├── scripts/                # Validation, export, and embedding tools
└── docs/                   # MkDocs site configuration and styling
```

## 🧠 The Eleven Knowledge Layers

1.  **Layer A: Foundational Neuroscience** — The biological substrate: neurotransmitters, brain regions, and neural circuits.
2.  **Layer B: Cognitive & Behavioral Psychology** — Models of memory, learning, decision-making, and the taxonomy of biases.
3.  **Layer C: Personality & Social Psychology** — Trait theories (Big Five), psychodynamics, and social group dynamics.
4.  **Layer D: Clinical Psychology & Psychopathology** — Deep profiles of 150+ disorders with etiology and neuroscience correlates.
5.  **Layer E: Body Psychology & Somatics** — Polyvagal theory, gut-brain axis, and the physiology of stress and trauma.
6.  **Layer F: Developmental Psychology** — Lifespan theories, attachment, adolescent neuroscience, and aging.
7.  **Layer G: Research Methods & Statistics** — Statistical literacy, neuroimaging interpretation, and the replication crisis.
8.  **Layer H: Therapeutic Approaches** — Protocols for CBT, DBT, ACT, EMDR, and comprehensive pharmacotherapy.
9.  **Layer I: Case Studies & Clinical Vignettes** — Structured, de-identified scenarios for clinical training.
10. **Layer J: Cultural & Global Psychology** — Culture-bound syndromes and non-Western psychological frameworks.
11. **Layer K: Glossary & Cross-Reference Index** — 1,500+ terms with technical and plain-language definitions.

## 👥 Target Audience

MediKen serves four distinct "tribes":

*   **AI Developers & Researchers**: Architects building the next generation of mental health AI, requiring schematized, versioned data for fine-tuning and RAG pipelines.
*   **Psychology & Medical Students**: Learners seeking a free, comprehensive, cross-referenced alternative to expensive, static textbooks.
*   **Clinicians & Therapists**: Practitioners requiring rapid, evidence-based reference support for intervention protocols and drug-psychology interactions.
*   **General Public & Patients**: Individuals seeking trustworthy, jargon-defined, and ad-free information about their own mental health journey.

## 🤖 Use Case: AI & RAG Applications

MediKen is built for "Machine Mode." Every module is available as high-density Markdown and validated JSON.
- **Fine-tuning**: Use the `scripts/export_corpus.py` to generate JSONL datasets for LLM instruction tuning.
- **RAG (Retrieval-Augmented Generation)**: Use `scripts/build_embeddings.py` to create high-fidelity vector stores for your agentic workflows.
- **Knowledge Graphs**: The structured `json_db` allows for the construction of complex relationship maps between biological substrates and clinical presentations.

## ⚙️ Use Case: Study & Clinical Reference

Students and clinicians can use the searchable MkDocs interface to navigate the web of human psychology.
- **Cross-Referencing**: Reading about Depression? Click directly through to the serotonin system, the HPA axis, and the CBT protocol.
- **Evidence-Based**: Every claim is linked to current scientific consensus with APA 7th edition citations.
- **Mind-Body Integration**: Every clinical profile includes "Body-Psychology Connections," ensuring you never treat the mind and body as separate systems.

## 🤝 Contribution Guidelines

We welcome contributions from researchers, clinicians, and engineers. All contributions must:
1.  Be research-grade and cited.
2.  Comply with MediKen JSON schemas.
3.  Include the mandatory attribution line: "Constructed and Owned by Vecêstá&#8203;.co".
4.  Use de-identified data for any clinical vignettes.
See [CONTRIBUTING.md](CONTRIBUTING.md) for full details.

## 📝 Citation

To cite MediKen in academic work:
> Vecêstá&#8203;.co. (2025). MediKen: The Open Psycho-Medical Knowledge Base [Data set]. https://github.com/vecesta-co/mediken

## 📜 License

This project is licensed under the MIT License with a mandatory attribution clause.
**Constructed and Owned by Vecêstá&#8203;.co (a solo company run by Vansh Dhawan).** All derivative works, forks, and models trained on this data must include visible attribution to Vecêstá&#8203;.co.

---
"MediKen is more than a repository; it is the infrastructure for a more empathetic future." — Vecêstá&#8203;.co
