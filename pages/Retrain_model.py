import streamlit as st
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
import pickle
import os
from utils import encode_input
from logger_config import setup_logger

logger = setup_logger("Retrain Model")

try:
    st.title("🧪 Retrain Model with New Data")
    logger.info("Retraining website loaded")

    uploaded = st.file_uploader("📁 Upload New CSV File", type="csv")

    if uploaded:
        try:
            # Load and clean data
            df = pd.read_csv(uploaded)
            logger.info("Dataframe has been uploaded")
            df['TotalCharges'] = pd.to_numeric(df['TotalCharges'], errors='coerce')
            df.dropna(inplace=True)
            logger.info("Null values has been dropped")
            df.drop(['customerID'], axis=1, errors='ignore', inplace=True)
            logger.info("CustomerID column has been dropped")
            st.success("✅ File uploaded and cleaned successfully.")
            
            # Show preview
            st.subheader("🔍 Preview of Uploaded Data")
            st.write(f"Rows: {df.shape[0]} | Columns: {df.shape[1]}")
            logger.info(f"Rows: {df.shape[0]} | Columns: {df.shape[1]}")
            st.dataframe(df.head())

            selected_features = [
                'gender', 'SeniorCitizen', 'Partner', 'Dependents',
                'tenure', 'Contract', 'MonthlyCharges', 'TotalCharges'
            ]

            # Check required columns exist
            if not set(selected_features + ['Churn']).issubset(df.columns):
                logger.error("❌ Uploaded file is missing required columns.")
                st.error("❌ Uploaded file is missing required columns.")
                st.stop()

            # Training button
            if st.button("🚀 Retrain Model Now"):
                df = encode_input(df)
                df['Churn'] = LabelEncoder().fit_transform(df['Churn'])

                X = df[selected_features]
                y = df['Churn']

                X_train, X_test, y_train, y_test = train_test_split(
                    X, y, test_size=0.2, random_state=42)

                model = RandomForestClassifier(n_estimators=10)
                model.fit(X_train, y_train)
                logger.info("Model fitting has been completed")
                os.makedirs("model", exist_ok=True)

                with open("model/churn_model.pkl", "wb") as f:
                    pickle.dump(model, f)
                    logger.info("model has been updated")
                with open("model/feature_names.pkl", "wb") as f:
                    pickle.dump(selected_features, f)
                    logger.info("Selected features model has been updated")

                st.success("✅ Model retrained and saved successfully.")
        except Exception as e:
            logger.error(e)
            st.error(f"❌ Error during processing: {e}")

except Exception as e:
    logger.error(e)