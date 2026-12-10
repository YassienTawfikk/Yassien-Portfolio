---
title: ESCAPE-NA1 HT Segmentation
short_description: Automated haemorrhagic transformation segmentation across CT and MRI, evaluated on 344 patients from 44 hospitals in the ESCAPE-NA1 trial.
order: -2
overview_image: /images/projects/ESCAPE-NA1_Approved_4096x4096.webp
year: '2027'
domain_id: medical_ai
category_id: ai_data_science
custom_badge: MIDL 2027 Under Review
tech_stack:
- Python
- PyTorch
- nnU-Net
- MONAI
- Slurm
tags:
- Medical Imaging
- Stroke
- Haemorrhagic Transformation
- CT
- MRI
- Segmentation
- Hospital-Level Generalization
highlights:
- Evaluated five segmentation configurations on CT and MRI from 344 patients across 44 hospitals in eight countries.
- Residual-encoder nnU-Net (ResEnc L) achieved a mean Dice score of 0.693 versus 0.666 for standard nnU-Net in five-fold cross-validation.
- Hospital-grouped internal-external cross-validation assessed performance at hospitals unseen during training.
- Analyses highlight ongoing challenges in detecting small haemorrhagic components and HI-1 lesions.
github_link: https://github.com/YassienTawfikk/Escape-NA1-HT.git
paper_link: /documents/ESCAPE-NA1_HT_Segmentation.pdf
---

This study investigates automated segmentation of haemorrhagic transformation after ischaemic stroke using follow-up CT and MRI from the ESCAPE-NA1 trial. Five deep-learning configurations were compared, followed by patient-level and hospital-grouped cross-validation to assess performance across multicentre imaging variability. The work is under review for MIDL 2027; its results are exploratory and highlight limitations in segmenting very small haemorrhagic components.
