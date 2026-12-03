# Murathan Dede

**Final-year AI Engineering student · Applied ML, computer vision and local AI systems**

Ankara, Türkiye · OSTİM Technical University · [LinkedIn](https://www.linkedin.com/in/murathan-dede-083515289/)

I build ML systems where the data, evaluation and application workflow can be inspected together. I'm looking for a full-time compulsory internship in Ankara or Istanbul from **February to June 2027**.

## Featured work

### [On-prem Task Assignment Assistant](https://github.com/Anonymbordo/kurumsal_rag)

Extracts task candidates from Turkish documents and meeting transcripts, ranks assignees and keeps assignments under human approval. I separated extraction and ranking from optional local generation so those decisions can be evaluated and reviewed independently.

| Evidence | Scope |
| --- | --- |
| **F1 0.89 vs. 0.55** for a rules baseline | Task extraction on two held-out e-commerce documents with 25 labeled tasks |
| **23/23** scripted scenario checks | Developer-authored workflow regressions, including assignee suggestions |
| Local CPU workflow with source references | Development prototype. Production authentication and document authorization are outstanding. |

[Engineering review](https://github.com/Anonymbordo/kurumsal_rag/blob/main/docs/ENGINEERING_REVIEW.md) · [Synthetic demo input](https://github.com/Anonymbordo/kurumsal_rag/blob/main/samples/demo/canli_demo_notu.txt) · [Evaluation code](https://github.com/Anonymbordo/kurumsal_rag/blob/main/backend/scripts/evaluate.py)

## Football Video Analytics

Developed a match-video analysis pipeline with a four-person team. My work focused on player detection, multi-object tracking, and keeping player identities consistent through occlusions.

| Component | What the prototype does |
| --- | --- |
| Detection | Uses YOLOv8 to detect players and the ball in match footage. |
| Tracking and re-identification | Compares ByteTrack and StrongSORT. Uses appearance and position cues to maintain a global player ID across track changes. |
| Analysis and review | Exports annotated match video and JSON summaries for estimated possession, passes, goals, and distance. |

The statistics use heuristics. The project is a technical prototype, and no tracking or match-event accuracy benchmark is published here.

## LLM Truthfulness and Hallucination Probing

Exploratory study of **Qwen2.5-7B-Instruct** on Turkish factual questions. I traced token entropy, the gap between the two highest-scoring tokens, and the rank of a candidate correct token at the step where generation diverged from the reference answer. I also compared these signals with logistic-regression probes on hidden states.

| Experiment | Recorded result |
| --- | --- |
| Token-level threshold rule | Flagged 6 of 10 labeled incorrect answers in the exploratory set. |
| Regularized hidden-state probe with PCA | Mean accuracy of 15% in five-fold cross-validation on 20 labeled examples. |

These runs use a small exploratory set. The threshold result needs independent validation, and token rank alone cannot establish intent.

## More code to inspect

| Project | Engineering focus |
| --- | --- |
| [Image Processing Lab](https://github.com/murathandede/YZM411_Odev1_230212055) | Controlled OpenCV experiments on color segmentation, changing illumination, gamma correction and downsampling. Includes experiment inputs, outputs and a report. |
| [Historical Speech Preprocessing](https://github.com/Anonymbordo/ataturk_datavs) | Repeatable WAV segmentation and preprocessing with plots and CSV summaries. |
| [HR Lite](https://github.com/Anonymbordo/Hr-lite) | Layered .NET 9 backend with role-based access, structured logging and LLM-generated insights over aggregate reports. |

## Current experiments

- **Ozera:** Few-shot object detection and YOLO-format auto-labeling with visual features and a prototype memory.
- **Turkish language modeling:** A notebook study comparing Transformer, Gated DeltaNet and Looped Transformer under a Turkish text and tokenizer setup.
