import streamlit as st
import joblib
import numpy as np

# Load model

model = joblib.load("model.pkl")

st.title("Video Game Global Sales Prediction")

st.write(
"Predict global sales of a video game using Random Forest Regressor"
)

platform = st.selectbox(
"Platform",
["PS2","X360","PS3","Wii","DS","PS","GBA","PS4","PC"]
)

year = st.number_input(
"Release Year",
1980,
2025
)

genre = st.selectbox(
"Genre",
[
"Action",
"Sports",
"Shooter",
"Role-Playing",
"Racing",
"Adventure",
"Puzzle",
"Strategy"
]
)

publisher = st.selectbox(
"Publisher",
[
"Nintendo",
"Electronic Arts",
"Activision",
"Ubisoft",
"Sony",
"Sega"
]
)

na = st.number_input(
"North America Sales"
)

eu = st.number_input(
"Europe Sales"
)

jp = st.number_input(
"Japan Sales"
)

other = st.number_input(
"Other Region Sales"
)

# Manual encoding

platform_map = {
"PS2":0,
"X360":1,
"PS3":2,
"Wii":3,
"DS":4,
"PS":5,
"GBA":6,
"PS4":7,
"PC":8
}

genre_map = {
"Action":0,
"Sports":1,
"Shooter":2,
"Role-Playing":3,
"Racing":4,
"Adventure":5,
"Puzzle":6,
"Strategy":7
}

publisher_map = {
"Nintendo":0,
"Electronic Arts":1,
"Activision":2,
"Ubisoft":3,
"Sony":4,
"Sega":5
}

if st.button("Predict"):

    data=np.array([[
        platform_map[platform],
        year,
        genre_map[genre],
        publisher_map[publisher],
        na,
        eu,
        jp,
        other
    ]])

    prediction=model.predict(data)

    st.success(
    f"Predicted Global Sales: {prediction[0]:.2f} million"
    )