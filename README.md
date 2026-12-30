# AgriWise

AgriWise is an independently trained machine learning project focused on
agriculture in Ethiopia. The project is being developed incrementally; this
repository contains only its foundation and does not include training data or
a trained model.

## Project structure

- `datasets/` — future agricultural datasets; no data is included yet.
- `src/agriwise/` — application and model-training source code.
- `models/` — location for future locally trained model artifacts.
- `docs/` — project architecture documentation.

## Planned architecture

Agricultural datasets will be collected and prepared before being used by the
training pipeline. The project will train its own model with scikit-learn,
save the resulting artifact locally with joblib, and later make it available
through a Streamlit interface. No pretrained AI models or external AI APIs are
used or planned.

## Getting started

Install the dependencies:

```bash
python -m pip install -r requirements.txt
```

Run the basic Streamlit entry point:

```bash
streamlit run src/agriwise/app.py
```

The training script is currently a placeholder. It will be developed after
appropriate agricultural data is available:

```bash
python src/agriwise/train.py
```
