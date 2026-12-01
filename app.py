from pathlib import Path

import joblib
import pandas as pd
import streamlit as st


MODEL_PATH = Path(__file__).with_name("rfm_xgboost.joblib")
SCALER_PATH = Path(__file__).with_name("scaler.joblib")

st.set_page_config(page_title="Customer segment predictor", page_icon=":material/groups:")
st.title("Customer segment predictor")
st.write(
    "Predict a customer segment with the fine-tuned XGBoost model using "
    "Recency, Frequency, and Monetary (RFM) values."
)


@st.cache_resource
def load_model_assets():
    if not MODEL_PATH.is_file():
        raise FileNotFoundError(
            f"Model file not found: {MODEL_PATH}. Run the notebook's final model-export cell first."
        )
    if not SCALER_PATH.is_file():
        raise FileNotFoundError(
            f"Scaler file not found: {SCALER_PATH}. Run the notebook's final model-export cell first."
        )
    bundle = joblib.load(MODEL_PATH)
    scaler = joblib.load(SCALER_PATH)
    required_keys = {"model", "cluster_labels", "features"}
    if not isinstance(bundle, dict) or not required_keys.issubset(bundle):
        raise ValueError(f"{MODEL_PATH} is not a valid RFM model bundle.")
    if not isinstance(bundle["features"], list) or not isinstance(
        bundle["cluster_labels"], dict
    ):
        raise ValueError(f"{MODEL_PATH} has invalid feature or label metadata.")
    if set(bundle["cluster_labels"]) != {0, 1, 2}:
        raise ValueError(
            f"{MODEL_PATH} must contain exactly the 3 cluster labels "
            "for clusters 0, 1, and 2."
        )
    return bundle, scaler


try:
    model_bundle, scaler = load_model_assets()
except (FileNotFoundError, ValueError) as error:
    st.error(str(error), icon=":material/error:")
    st.stop()

model = model_bundle["model"]
features = model_bundle["features"]
cluster_labels = model_bundle["cluster_labels"]

mode = st.segmented_control(
    "Prediction mode",
    options=["Single customer", "CSV upload"],
    default="Single customer",
)


def add_predictions(customers: pd.DataFrame) -> pd.DataFrame:
    raw_features = customers[features]
    scaled_features = pd.DataFrame(
        scaler.transform(raw_features),
        columns=features,
        index=raw_features.index,
    )
    predictions = model.predict(scaled_features)
    probabilities = model.predict_proba(scaled_features)
    class_ids = [int(value) for value in model.classes_]
    predicted_labels = [int(value) for value in predictions]
    missing_labels = set(predicted_labels) - set(cluster_labels)
    if missing_labels:
        raise ValueError(f"No customer segment label is defined for: {missing_labels}")

    results = customers.copy()
    results["Cluster"] = predicted_labels
    results["Predicted segment"] = [
        cluster_labels[cluster_id] for cluster_id in predicted_labels
    ]
    results["Confidence"] = [
        float(probabilities[row, class_ids.index(cluster_id)])
        for row, cluster_id in enumerate(predicted_labels)
    ]
    return results


if mode == "Single customer":
    with st.form("single_customer_form"):
        recency_col, frequency_col, monetary_col = st.columns(3)
        recency = recency_col.slider(
            "Recency (days since last purchase)",
            min_value=0,
            max_value=400,
            value=51,
            step=1,
            help="The training data ranges from 1 to 374 days.",
        )
        frequency = frequency_col.slider(
            "Frequency (number of orders)",
            min_value=1,
            max_value=250,
            value=2,
            step=1,
            help="The training data ranges from 1 to 209 orders.",
        )
        monetary = monetary_col.number_input(
            "Monetary (total spend)",
            min_value=0.0,
            value=674.48,
            step=0.01,
            format="%.2f",
            help="Enter the customer's total spend. Training data totals reached $280,206.02.",
        )
        submitted = st.form_submit_button(
            "Predict segment", type="primary", width="stretch"
        )

    if submitted:
        customer = pd.DataFrame(
            [[recency, frequency, monetary]],
            columns=features,
        )
        try:
            result = add_predictions(customer).iloc[0]
        except ValueError as error:
            st.error(str(error))
        else:
            st.success(f"Predicted segment: **{result['Predicted segment']}**")
            st.metric("Cluster", int(result["Cluster"]))
            st.caption(f"Model confidence: {result['Confidence']:.1%}")
else:
    st.write(f"Upload a CSV with these columns: {', '.join(features)}.")
    uploaded_file = st.file_uploader("Choose an RFM CSV file", type="csv")
    if uploaded_file is not None:
        try:
            customers = pd.read_csv(uploaded_file)
        except (UnicodeDecodeError, pd.errors.ParserError) as error:
            st.error(f"Could not read the uploaded CSV: {error}")
            st.stop()

        missing_features = [name for name in features if name not in customers.columns]
        if missing_features:
            st.error(f"CSV is missing required columns: {', '.join(missing_features)}.")
            st.stop()

        customers = customers[features].apply(pd.to_numeric, errors="coerce")
        if customers.isna().any().any():
            st.error("RFM columns must contain numeric values with no empty cells.")
            st.stop()
        if (customers["Recency"] < 0).any() or (customers["Frequency"] < 1).any():
            st.error("Recency must be non-negative and Frequency must be at least 1.")
            st.stop()
        if (customers["Monetary"] < 0).any():
            st.error("Monetary values must be non-negative.")
            st.stop()

        try:
            results = add_predictions(customers)
        except ValueError as error:
            st.error(str(error))
            st.stop()

        st.dataframe(results, hide_index=True)
        st.download_button(
            "Download predictions",
            data=results.to_csv(index=False).encode("utf-8"),
            file_name="customer_segment_predictions.csv",
            mime="text/csv",
        )
