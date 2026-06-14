# 🌍 IoT-Based Air Quality & Pollution Monitoring System

## 📌 Overview
This project is a real-time IoT-based Air Quality Monitoring System developed using ESP32 (Wokwi simulation), MQ2 gas sensor, DHT22 sensor, LEDs, and buzzer. It measures air quality parameters like gas level, temperature, and humidity, calculates a real-time AQI (Air Quality Index), and provides visual alerts using LEDs and buzzer.

The system is also designed with cloud integration (ThingSpeak) and supports dashboard visualization (Streamlit optional extension).

---

## 🚨 Problem Statement
Air pollution is increasing rapidly in urban areas and can cause serious health issues. There is a need for a low-cost, real-time monitoring system that can detect pollution levels and alert users immediately.

---

## ⚙️ Features
- 🌡 Real-time Temperature & Humidity monitoring (DHT22)
- 🌫 Gas detection using MQ2 sensor (simulated in Wokwi)
- 📊 AQI calculation based on sensor data
- 🟢🟡🟠🔴 LED status indicators
- 🔊 Buzzer alarm for hazardous conditions
- 📡 Serial monitor output for real-time tracking
- ☁️ ThingSpeak cloud integration (optional)
- 🔄 Real-time simulation using Wokwi ESP32

---

## 🧠 AQI Classification
- 🟢 0–49 → Good Air
- 🟡 50–99 → Moderate Air
- 🟠 100–149 → Poor Air
- 🔴 150+ → Hazardous Air

---

## 🛠️ Hardware Components (Simulated in Wokwi)
- ESP32 Dev Board
- MQ2 Gas Sensor
- DHT22 Temperature & Humidity Sensor
- LED (Green, Yellow, Red)
- Buzzer
- Resistors & jumper wires

---

## 🔌 Working Principle
1. Sensors collect environmental data  
2. ESP32 reads sensor values  
3. AQI is calculated using weighted formula  
4. System classifies air quality level  
5. LEDs and buzzer indicate safety status  
6. Data is printed on Serial Monitor  
7. Optional: Data sent to ThingSpeak cloud  

---

## 📂 Project Structure
IoT-Air-Quality/
│
├── sketch.ino          # ESP32 Wokwi code  
├── simulator.py        # (optional Python simulation)  
├── app.py              # (optional dashboard)  
├── images/             # Screenshots  
└── README.md  

---

## 🚀 How to Run (Wokwi Simulation)
1. Open https://wokwi.com/
2. Create new ESP32 project
3. Paste sketch.ino code
4. Add components:
   - MQ2 → GPIO 34  
   - DHT22 → GPIO 4  
   - Green LED → GPIO 12  
   - Yellow LED → GPIO 14  
   - Red LED → GPIO 27  
   - Buzzer → GPIO 26  
5. Click Start Simulation  
6. Open Serial Monitor  

---

## 📸 Screenshots Required
### Wokwi circuit setup  
![setup](images/circuit_diag.png)

### ThingSpeak dashboard 
![dashboard](images/thingspeak_dashboard.png)

---

## 🔮 Future Improvements
- AI-based pollution prediction  
- Mobile app integration  
- Real hardware ESP32 deployment  
- GPS-based air quality mapping  
- Smart city integration  

---

## 🎯 Learning Outcomes
- IoT system design  
- Sensor integration  
- Embedded programming (ESP32)  
- Cloud IoT basics (ThingSpeak)  
- Real-time data visualization  
- Embedded decision systems  

---

## 👨‍💻 Author
Nidhi Apotikar
