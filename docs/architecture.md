# Planned architecture

1. Add real Ethiopian agricultural data to `datasets/` when it is available.
2. Prepare and split that data in the project training pipeline.
3. Train a model from scratch with scikit-learn and save it under `models/`
   using joblib.
4. Load the locally trained model in the Streamlit application.

No sample agricultural data, pretrained models, or external AI APIs are part
of this foundation.
