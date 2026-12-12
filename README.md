
# DHT22 Temperature Alert

## Project Description
This project uses an Arduino Uno and a DHT22 sensor to read temperature and humidity. When the temperature exceeds the set threshold, the LED and buzzer activate as an alert.

## Objectives
- Read temperature and humidity using a DHT22 sensor.
- Display sensor readings in the Serial Monitor.
- Apply temperature threshold logic.
- Activate an LED and buzzer when the temperature exceeds the threshold.

## Components
1. Arduino Uno
2. DHT22 temperature and humidity sensor
3. LED
4. 220Ω resistor
5. Passive buzzer
6. Breadboard
7. Jumper wires

## Circuit Connections

| Component | Arduino Connection |
|---|---|
| DHT22 VCC | 5V |
| DHT22 GND | GND |
| DHT22 DATA | D2 |
| LED anode (+) | 220Ω resistor → D8 |
| LED cathode (-) | GND |
| Buzzer positive (+) | D9 |
| Buzzer negative (-) | GND |

## How It Works
1. The DHT22 measures temperature and humidity.
2. The Arduino reads the sensor data.
3. The readings appear in the Serial Monitor.
4. The temperature is compared with the 30°C threshold.
5. If the temperature exceeds 30°C, the LED and buzzer activate.
6. If the temperature is 30°C or lower, the LED and buzzer turn OFF.

## Modification Challenge
The example modified temperature threshold is 30°C.

The alert activates only when the temperature is greater than 30°C.

## Expected Test Observations
- DHT22 temperature and humidity data appear in the Serial Monitor.
- The temperature threshold works.
- The LED activates during an alert.
- The buzzer activates during an alert.
- Both turn OFF when the temperature returns to the threshold or below.

## Files Included
- diagram.json - Wokwi circuit layout
- sketch.ino - Arduino program
- app.py - Streamlit simulation
- README.md - Project documentation

## Required Arduino Library
Install the following libraries:
- DHT sensor library by Adafruit
- Adafruit Unified Sensor

## How to Run the Streamlit App
1. Install Streamlit using `pip install streamlit`.
2. Open the project folder.
3. Run `streamlit run app.py`.

## Troubleshooting
- Check the DHT22 DATA connection to D2.
- Make sure the DHT library is installed.
- Allow enough time between DHT22 readings.
- Check LED polarity and the 220Ω resistor.
- Verify the buzzer connections.
- Make sure all GND connections are common.
- Open the Serial Monitor at 9600 baud.

**Note:** The Streamlit app is a visual simulation only. The Arduino sketch controls the actual circuit.

