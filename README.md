# Murathan Dede

**Final-year AI Engineering student · Applied ML, computer vision and local AI systems**

Ankara, Türkiye · OSTİM Technical University · [LinkedIn](https://www.linkedin.com/in/murathan-dede-083515289/)

I build ML systems where the data, evaluation and application workflow can be inspected together. I'm looking for a full-time compulsory internship in Ankara or Istanbul from **February to June 2027**.

## Start with one project

### [On-prem Task Assignment Assistant](https://github.com/Anonymbordo/kurumsal_rag)

Extracts task candidates from Turkish documents and meeting transcripts, ranks assignees and keeps assignments under human approval. I separated extraction and ranking from optional local generation so those decisions can be evaluated and reviewed independently.

| Evidence | Scope |
| --- | --- |
| **F1 0.89 vs. 0.55** for a rules baseline | Task extraction on two held-out e-commerce documents with 25 labeled tasks |
| **23/23** scripted scenario checks | Developer-authored workflow regressions, including assignee suggestions |
| Local CPU workflow with source references | Development prototype. Production authentication and document authorization are outstanding. |

[Engineering review](https://github.com/Anonymbordo/kurumsal_rag/blob/main/docs/ENGINEERING_REVIEW.md) · [Synthetic demo input](https://github.com/Anonymbordo/kurumsal_rag/blob/main/samples/demo/canli_demo_notu.txt) · [Evaluation code](https://github.com/Anonymbordo/kurumsal_rag/blob/main/backend/scripts/evaluate.py)

## More code to inspect

| Project | Engineering focus |
| --- | --- |
| [Image Processing Lab](https://github.com/murathandede/YZM411_Odev1_230212055) | Controlled OpenCV experiments on color segmentation, changing illumination, gamma correction and downsampling. Includes experiment inputs, outputs and a report. |
| [Historical Speech Preprocessing](https://github.com/Anonymbordo/ataturk_datavs) | Repeatable WAV segmentation and preprocessing with plots and CSV summaries. |
| [HR Lite](https://github.com/Anonymbordo/Hr-lite) | Layered .NET 9 backend with role-based access, structured logging and LLM-generated insights over aggregate reports. |
| [Panoramic Camera Recorder](https://github.com/Anonymbordo/camera-recorder) | RTSP camera ingest, FFmpeg recording and Google Drive upload. |

## Current experiments

- **Ozera:** Few-shot object detection and YOLO-format auto-labeling with visual features and a prototype memory.
- **Football video analytics:** Player detection, multi-object tracking and re-identification. This work builds on experience benchmarking YOLO models and setting up Docker-based training and CVAT annotation at Mavinci.
- **Turkish language modeling:** A notebook study comparing Transformer, Gated DeltaNet and Looped Transformer under a Turkish text and tokenizer setup.
