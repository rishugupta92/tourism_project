import streamlit as st
import pandas as pd
from huggingface_hub import hf_hub_download
import joblib

# Download and load the model
model_path = hf_hub_download(
    repo_id="rishugupta92/wellness-tour-package-purchase-prediction-cicd",
    filename="best_purchase_prediction_model_v1.joblib")

#Load the trained model
model = joblib.load(model_path)

# Streamlit UI for Purchase Prediction
st.title("Wellness Tour Package Purchase Prediction App")
st.write("""
This application predicts the likelihood of a purchase of a wellness tourism pacakge.
Please enter the customer details below.
""")

# Customer Details
Age = st.number_input("Age", min_value=0, max_value=120, value=30)
TypeofContact = st.selectbox("Method of Contact", ["Self Enquiry", "Company Invited"])
CityTier = st.selectbox("Tier of City", [1, 2, 3])
Occupation = st.selectbox("Customer's occupation", ["Salaried", "Small Business", "Large Business", "Free Lancer"])
Gender = st.selectbox("Gender of customer", ["Male", "Female"])
NumberOfPersonVisiting = st.number_input("Number of travelers", min_value=1, max_value=10, value=3)
PreferredPropertyStar = st.selectbox("Preferred Propert rating stars", [1, 2, 3, 4, 5])
MaritalStatus = st.selectbox("Marital status of customer", ["Single", "Married", "Divorced"])
NumberOfTrips = st.number_input("Average number of annual trips by customer", min_value=0, max_value=50, value=3)
Passport = st.selectbox("Whether customer holds a valid passport (0:No, 1:Yes)", [0, 1])
OwnCar = st.selectbox("Whether customer owns a car (0:No, 1:Yes)", [0, 1])
NumberOfChildrenVisiting = st.number_input("Number of Children Visiting (below age of 5)", min_value=0, max_value=5, value=0)
Designation = st.selectbox("Customer's designation in their current organization", ["Executive", "Manager", "Senior Manager", "AVP", "VP"])
MonthlyIncome = st.number_input("Gross Monthly income", min_value=1000, max_value=200000, value=25000)

# Interaction Details
PitchSatisfactionScore = st.number_input("Pitch Satisfaction Score", min_value=1, max_value=5, value=3)
ProductPitched = st.selectbox("Product Pitched", ["Basic", "Standard", "Deluxe", "Super Deluxe", "King"])
NumberOfFollowups = st.number_input("Number of Follow-ups", min_value=0, max_value=20, value=2)
DurationOfPitch = st.number_input("Duration of Pitch (in minutes)", min_value=1, max_value=180, value=15)

# Assemble input into DataFrame
input_data = pd.DataFrame([{
    "Age": Age,
    "TypeofContact": TypeofContact,
    "CityTier": CityTier,
    "Occupation": Occupation,
    "Gender": Gender,
    "NumberOfPersonVisiting": NumberOfPersonVisiting,
    "PreferredPropertyStar": PreferredPropertyStar,
    "MaritalStatus": MaritalStatus,
    "NumberOfTrips": NumberOfTrips,
    "Passport": 1 if Passport == "Yes" else 0,
    "OwnCar": 1 if OwnCar == "Yes" else 0,
    "NumberOfChildrenVisiting": NumberOfChildrenVisiting,
    "Designation": Designation,
    "MonthlyIncome": MonthlyIncome,
    "PitchSatisfactionScore": PitchSatisfactionScore,
    "ProductPitched": ProductPitched,
    "NumberOfFollowups": NumberOfFollowups,
    "DurationOfPitch": DurationOfPitch
}])


# Classification threshold
classification_threshold = 0.5

# -----------------------------
# Prediction
# -----------------------------
if st.button("Predict"):
    prediction_proba = model.predict_proba(input_data)[0, 1]
    prediction = (prediction_proba >= classification_threshold).astype(int)

    if prediction == 1:
        st.success("✅ The customer is likely to purchase the package.")
    else:
        st.error("❌ The customer is unlikely to purchase the package.")
