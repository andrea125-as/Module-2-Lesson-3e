
import streamlit as st

st.set_page_config(
    page_title="DHT22 Temperature Alert",
    page_icon="🌡️",
    layout="centered"
)

THRESHOLD = 30.0

st.title("🌡️ DHT22 Temperature Alert")
st.write("Simulate temperature and humidity readings.")

st.subheader("Sensor Readings")

temperature = st.slider(
    "Temperature (°C)",
    min_value=0.0,
    max_value=60.0,
    value=25.0,
    step=0.5
)

humidity = st.slider(
    "Humidity (%)",
    min_value=0.0,
    max_value=100.0,
    value=50.0,
    step=1.0
)

st.metric("Temperature", f"{temperature:.1f} °C")
st.metric("Humidity", f"{humidity:.1f} %")
st.metric("Temperature Threshold", f"{THRESHOLD:.1f} °C")

st.divider()

if temperature > THRESHOLD:
    st.error("TEMPERATURE ALERT!")
    st.write("LED: ON")
    st.write("Buzzer: ON")
    st.write("Temperature is above the threshold.")
else:
    st.success("TEMPERATURE NORMAL")
    st.write("LED: OFF")
    st.write("Buzzer: OFF")
    st.write("Temperature is within the threshold.")

st.caption(
    "This is a visual simulation only. "
    "It does not directly control the physical Arduino."
)
