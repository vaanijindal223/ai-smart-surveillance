import streamlit as st
import boto3
import pandas as pd


# AWS Clients
dynamodb = boto3.resource("dynamodb", region_name="ap-south-1")
s3 = boto3.client("s3", region_name="ap-south-1")


# Config
TABLE_NAME = "SurveillanceIncidents"
BUCKET_NAME = "ai-smart-surveillance-images"


table = dynamodb.Table(TABLE_NAME)


st.set_page_config(
    page_title="AI Smart Surveillance",
    layout="wide"
)

st.title("🛡️ AI Smart Surveillance Dashboard")


# Load Data
@st.cache_data
def load_data():

    response = table.scan()
    items = response.get("Items", [])

    return pd.DataFrame(items)


df = load_data()


# No Data
if df.empty:

    st.warning("⚠️ No incidents detected yet")

else:

    st.subheader("📊 Incident Records")

    st.dataframe(df)

    st.divider()

    st.subheader("📸 Incident Images")

    cols = st.columns(3)

    for i, row in df.iterrows():

        col = cols[i % 3]

        image_url = f"https://{BUCKET_NAME}.s3.amazonaws.com/{row['image']}"

        with col:

            st.image(image_url, use_column_width=True)

            st.write("🕒 Time:", row["time"])
            st.write("👤 Persons:", row["person_count"])
            st.write("🚨 Loitering:", row["loitering"])

