<div align="center">
  <img src="assets/ai-engineering-banner.svg" width="960" alt="Murathan Dede — AI Engineering. Mint and violet signals travel through a connected network.">
</div>

# Murathan Dede

**Final-year AI Engineering student at OSTİM Technical University** · Ankara, Türkiye

I build and evaluate AI models, from decision processes and neural networks to vision, language and agent systems.

**Compulsory internship:** February–June 2027 · Full-time · Ankara or Istanbul · [LinkedIn](https://www.linkedin.com/in/murathan-dede-083515289/)

[Research map](#research-map) · [Current Works](#current-works) · [Selected projects](#selected-projects) · [Agentic AI research](#agentic-ai-research)

## Research map

<div align="center">
  <img src="assets/research-areas-uav.svg" width="960" alt="AI research areas above an illustrated grid with a quadcopter and a fixed-wing UAV flying separate routes.">
</div>

| Area | Work and experiments |
| --- | --- |
| **Mathematics & optimization** | **Planned** · Markov decision processes with value iteration, policy iteration and policy visualization. |
| **Machine learning** | **Planned** · Compare classical models on fixed splits and report calibration and error patterns. |
| **Neural networks & deep learning** | **Planned** · Implement backpropagation in NumPy, check gradients against PyTorch and measure the effect of initialization. |
| **Natural language processing** | **In progress** · Turkish language modeling with Transformer, Gated DeltaNet and Looped Transformer under a shared text and tokenizer setup. |
| **Computer vision** | [Image Processing Lab](https://github.com/murathandede/YZM411_Odev1_230212055) · [Football video analytics](#football-video-analytics). |
| **Medical imaging** | **Planned** · Segmentation on an open dataset with patient-level splits and case-level error analysis. |
| **Large language models** | [LLM truthfulness and hallucination probing](#llm-truthfulness-and-hallucination-probing) · Turkish factual questions and token-level signals. |
| **Generative AI** | **Planned** · Reproduce a small image diffusion model and measure how the sampling schedule affects output quality and runtime. |
| **Reinforcement learning** | **Planned** · Compare Q-learning and SARSA with the reference policy computed in the MDP experiment. |
| **Agentic AI** | [On-prem Task Assignment Assistant](https://github.com/Anonymbordo/kurumsal_rag) · [Research tracks](#agentic-ai-research). |

## Current Works

<div align="center">
  <img src="assets/current-works-flight-deck.svg" width="960" alt="Animated TCG Anadolu flight deck. A Kızılelma lands and the name of the newest public project appears.">
</div>

3D model credits · [TCG Anadolu](https://sketchfab.com/3d-models/tcg-anadolu-90c0f1a1e2ae42e89d96d8ed84862ac5) by ammar_ssr ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)) · [Bayraktar MIUS](https://sketchfab.com/3d-models/bayraktar-mius-f0014e3b052246d6a62be653c45b81bf) by Cem Gürbüz ([CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/)). Both models were rendered, recomposed and animated for this personal portfolio.

**Graduation project in development:** An on-prem adaptive multi-agent system for image preprocessing and human-in-the-loop labeling. The two agents exchange feedback on preprocessing choices and labeling quality.

**Ozera prototype:** Few-shot object detection and YOLO-format auto-labeling using visual features and a prototype memory.

## Selected projects

### [On-prem Task Assignment Assistant](https://github.com/Anonymbordo/kurumsal_rag)

Extracts task candidates from Turkish documents and meeting transcripts, ranks assignees and keeps assignments under human approval. I separated extraction and ranking from optional local generation so those decisions can be evaluated and reviewed independently.

| Evidence | Scope |
| --- | --- |
| **F1 0.89 vs. 0.55** for a rules baseline | Task extraction on two held-out e-commerce documents with 25 labeled tasks |
| **23/23** scripted scenario checks | Developer-authored workflow regressions, including assignee suggestions |
| Local CPU workflow with source references | Development prototype. Production authentication and document authorization are outstanding. |

[Engineering review](https://github.com/Anonymbordo/kurumsal_rag/blob/main/docs/ENGINEERING_REVIEW.md) · [Synthetic demo input](https://github.com/Anonymbordo/kurumsal_rag/blob/main/samples/demo/canli_demo_notu.txt) · [Evaluation code](https://github.com/Anonymbordo/kurumsal_rag/blob/main/backend/scripts/evaluate.py)

### Football video analytics

Developed a match-video analysis pipeline with a four-person team. My work focused on player detection, multi-object tracking, and keeping player identities consistent through occlusions.

| Component | What the prototype does |
| --- | --- |
| Detection | Uses YOLOv8 to detect players and the ball in match footage. |
| Tracking and re-identification | Compares ByteTrack and StrongSORT. Uses appearance and position cues to maintain a global player ID across track changes. |
| Analysis and review | Exports annotated match video and JSON summaries for estimated possession, passes, goals, and distance. |

The statistics use heuristics. The project is a technical prototype, and no tracking or match-event accuracy benchmark is published here.

### LLM truthfulness and hallucination probing

Exploratory study of **Qwen2.5-7B-Instruct** on Turkish factual questions. I traced token entropy, the gap between the two highest-scoring tokens, and the rank of a candidate correct token at the step where generation diverged from the reference answer. I also compared these signals with logistic-regression probes on hidden states.

| Experiment | Recorded result |
| --- | --- |
| Token-level threshold rule | Flagged 6 of 10 labeled incorrect answers in the exploratory set. |
| Regularized hidden-state probe with PCA | Mean accuracy of 15% in five-fold cross-validation on 20 labeled examples. |

These runs use a small exploratory set. The threshold result needs independent validation, and token rank alone cannot establish intent.

### More code to inspect

| Project | Engineering focus |
| --- | --- |
| [Image Processing Lab](https://github.com/murathandede/YZM411_Odev1_230212055) | Controlled OpenCV experiments on color segmentation, changing illumination, gamma correction and downsampling. Includes experiment inputs, outputs and a report. |
| [Historical Speech Preprocessing](https://github.com/Anonymbordo/ataturk_datavs) | Repeatable WAV segmentation and preprocessing with plots and CSV summaries. |
| [HR Lite](https://github.com/Anonymbordo/Hr-lite) | Layered .NET 9 backend with role-based access, structured logging and LLM-generated insights over aggregate reports. |

## Agentic AI research

I plan to use papers from Microsoft Research and other labs to choose claims I can reproduce and measure in small experiments.

| Research track | Planned experiment |
| --- | --- |
| **Memory & skills** | Test whether retrieving earlier solutions improves success on held-out tasks with the same token budget. |
| **Long-horizon planning** | Measure task completion and recovery after an intermediate step fails. |
| **Reliability & self-improvement** | Evaluate which errors disappear or recur after feedback on a fixed set of held-out tasks. |
| **Multi-agent coordination** | Compare one agent with a two-agent workflow under the same inference budget. |
