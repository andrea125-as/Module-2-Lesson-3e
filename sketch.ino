
#include <DHT.h>

#define DHTPIN 2
#define DHTTYPE DHT22

DHT dht(DHTPIN, DHTTYPE);

const int LED = 8;
const int BUZZER = 9;
const float TEMP_THRESHOLD = 30.0;

void setup() {
  Serial.begin(9600);
  dht.begin();

  pinMode(LED, OUTPUT);
  pinMode(BUZZER, OUTPUT);
}

void loop() {
  float temperature = dht.readTemperature();
  float humidity = dht.readHumidity();

  if (isnan(temperature) || isnan(humidity)) {
    Serial.println("Failed to read from DHT22 sensor!");
    digitalWrite(LED, LOW);
    noTone(BUZZER);
    delay(2000);
    return;
  }

  Serial.print("Temperature: ");
  Serial.print(temperature);
  Serial.print(" °C | Humidity: ");
  Serial.print(humidity);
  Serial.println(" %");

  if (temperature > TEMP_THRESHOLD) {
    digitalWrite(LED, HIGH);
    tone(BUZZER, 1000);
    Serial.println("TEMPERATURE ALERT!");
  } else {
    digitalWrite(LED, LOW);
    noTone(BUZZER);
    Serial.println("Temperature Normal");
  }

  delay(2000);
}
