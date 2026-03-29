import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="Recommendation Engine", layout="wide")

st.title("Scalable Recommendation Engine")
st.write("Get personalized recommendations for users")

user_id = st.number_input("Enter User ID", min_value=1, step=1)

if st.button("Get Recommendations"):
    try:
        response = requests.get(f"{API_URL}/recommend/{user_id}")

        if response.status_code == 200:
            data = response.json()
            recommendations = data.get("recommendations", [])

            if recommendations:
                st.subheader(f"Recommendations for User {user_id}")
                for item in recommendations:
                    st.write(f"**Item ID:** {item['item_id']}")
                    st.write(f"**Title:** {item['title']}")
                    st.write(f"**Genre:** {item['genre']}")
                    st.markdown("---")
            else:
                st.warning("No recommendations found.")
        else:
            st.error(f"API Error: {response.status_code}")
    except Exception as e:
        st.error(f"Could not connect to FastAPI backend: {e}")