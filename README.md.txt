---
title: DiagnosED
colorFrom: yellow
colorTo: indigo
sdk: docker
pinned: false
license: GPLv3
short_description: Find a valid ECDS code
---

long_description:
DiagnosED takes your impression and finds similar diagnoses with a valid ECDS code
This does not replace clinical judgement or decision making, and the user assumes full responsibility for the accuracy of their clinical documentation
This is the local version to run on your own device, to use the web app visit https://huggingface.co/spaces/kjohnstone/DiagnosED
The sentence embedding model by default is Qwen/Qwen3-Embedding-0.6B, as this has demonstrably better performance. This can be modified in the ecds_match_finger.py file

This uses data from the NHS ECDS Diagnosis Max dataset (ECDS v4.0) available from: https://digital.nhs.uk/data-and-information/data-collections-and-data-sets/data-sets/emergency-care-data-set-ecds/ecds-guidance

The tests folder contains a replica of the diagnosis matching algorithm, returning rank for each test query in the test set of synthetic queries mapped to valid outputs. The resulting csv files show performance against the 6 candidate pre-trained models