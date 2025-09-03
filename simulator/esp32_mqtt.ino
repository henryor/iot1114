
/*
 * Ejemplo para Wokwi (ESP32) publicando lecturas a MQTT en JSON.
 * Ajusta WIFI_SSID, WIFI_PASS, MQTT broker y TOPIC.
 */
#include <WiFi.h>
#include <PubSubClient.h>
#include <ArduinoJson.h>

// ==== CONFIG ====
const char* WIFI_SSID = "Wokwi-GUEST";
const char* WIFI_PASS = "";
const char* MQTT_HOST = "broker.emqx.io";
const uint16_t MQTT_PORT = 1883;
const char* MQTT_TOPIC = "wokwi/sensors/esp32";
const char* DEVICE_ID = "esp32-01";
// ================

WiFiClient wifiClient;
PubSubClient mqtt(wifiClient);
unsigned long lastPublish = 0;

void setup() {
  Serial.begin(115200);
  delay(500);

  WiFi.begin(WIFI_SSID, WIFI_PASS);
  Serial.print("Conectando WiFi");
  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
    Serial.print(".");
  }
  Serial.println("\\nWiFi OK");

  mqtt.setServer(MQTT_HOST, MQTT_PORT);
  connectMQTT();
}

void connectMQTT(){
  Serial.print("Conectando MQTT");
  while (!mqtt.connected()) {
    String clientId = "wokwi-esp32-" + String(random(0xffff), HEX);
    if (mqtt.connect(clientId.c_str())) {
      Serial.println("\\nMQTT conectado");
    } else {
      Serial.print(".");
      delay(1000);
    }
  }
}

void loop() {
  if (!mqtt.connected()) connectMQTT();
  mqtt.loop();

  unsigned long now = millis();
  if (now - lastPublish > 2000) {
    lastPublish = now;

    // Simula lecturas
    float temperature = 24.5 + (random(-20, 20) / 10.0); // 22.5 .. 26.5
    float pressure = 2.80 + (random(-5, 5) / 100.0);     // 2.75 .. 2.85

    // Publica como JSON (temperatura)
    StaticJsonDocument<200> doc;
    doc["device"] = DEVICE_ID;
    doc["metric"] = "temperature";
    doc["value"] = temperature;
    doc["unit"] = "C";
    doc["ts"] = (long)(millis()/1000);
    char buffer[256];
    size_t n = serializeJson(doc, buffer);
    mqtt.publish(MQTT_TOPIC, buffer, n);

    // También podrías publicar otra métrica si deseas (ej. pressure).
  }
}
