#include <WiFi.h>
#include <HTTPClient.h>

// SoftAP config (ESP32 as hotspot)
const char* AP_SSID = "DoorAP-1234";
const char* AP_PASS = "opensesame"; // >=8 chars

// Laptop (Flask) server URL (client IP on SoftAP)
// After you join the ESP32 AP on your laptop, it'll usually be 192.168.4.2
const char* SERVER_URL = "http://192.168.4.2:5000/update";

// Ultrasonic pins + logic
const int TRIG_PIN = 18;
const int ECHO_PIN = 19;
const float ACTIVE_MIN_CM = 0.0;
const float ACTIVE_MAX_CM = 15.0;
const int MEDIAN_N = 5;

unsigned long echoUS() {
  digitalWrite(TRIG_PIN, LOW); delayMicroseconds(2);
  digitalWrite(TRIG_PIN, HIGH); delayMicroseconds(10);
  digitalWrite(TRIG_PIN, LOW);
  return pulseIn(ECHO_PIN, HIGH, 60000UL);
}

float readDistanceCM() {
  unsigned long u[MEDIAN_N];
  for (int i=0;i<MEDIAN_N;i++){
    u[i]=echoUS();
    if(u[i]==0){ delay(20); u[i]=echoUS(); }
    delay(10);
  }
  for (int i=0;i<MEDIAN_N;i++)
    for (int j=i+1;j<MEDIAN_N;j++)
      if (u[j]<u[i]) { auto t=u[i]; u[i]=u[j]; u[j]=t; }
  unsigned long med = u[MEDIAN_N/2];
  if (med==0) return NAN;
  return (med * 0.0343f) / 2.0f;
}

void sendState(const char* state, float distCm) {
  HTTPClient http;
  String url = String(SERVER_URL) + "?state=" + state + "&dist=" + String(distCm,1) + "&device=esp32";
  http.begin(url);
  http.GET();
  http.end();
}

void setup() {
  Serial.begin(9600);
  pinMode(TRIG_PIN, OUTPUT);
  pinMode(ECHO_PIN, INPUT);

  // Start SoftAP
  WiFi.mode(WIFI_AP);
  bool ok = WiFi.softAP(AP_SSID, AP_PASS);
  delay(200);
  Serial.println(ok ? "[AP] SoftAP started" : "[AP] SoftAP FAILED");
  Serial.print("[AP] ESP32 AP IP: "); Serial.println(WiFi.softAPIP()); // usually 192.168.4.1
  Serial.println("[AP] Connect your laptop to this SSID, then Flask should be reachable at 192.168.4.2:5000");
}

void loop() {
  static String lastState = "";

  float d = readDistanceCM();
  String state = (!isnan(d) && d >= ACTIVE_MIN_CM && d <= ACTIVE_MAX_CM) ? "ACTIVE" : "0";

  if (state != lastState) {
    lastState = state;
    Serial.println(state);
    // Only try to send once a client is likely connected; if first try fails it's ok.
    sendState(state.c_str(), d);
  }

  delay(15);
}
