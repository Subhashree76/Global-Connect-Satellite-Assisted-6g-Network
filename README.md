# 🌐 GlobalConnect – Satellite-Assisted 6G Network

### AI-Driven Intelligent Connectivity Using IoT, Tower, Drone & Satellite Networks

\<p align="center">   \<b>Connecting People Beyond Network Boundaries\</b> \</p>

\<p align="center">   \<img src="[https://img.shields.io/badge/Project-GlobalConnect-blue?style=for-the-badge](https://img.shields.io/badge/Project-GlobalConnect-blue?style=for-the-badge)" />   \<img src="[https://img.shields.io/badge/Technology-IoT-green?style=for-the-badge](https://img.shields.io/badge/Technology-IoT-green?style=for-the-badge)" />   \<img src="[https://img.shields.io/badge/Network-6G-purple?style=for-the-badge](https://img.shields.io/badge/Network-6G-purple?style=for-the-badge)" />   \<img src="[https://img.shields.io/badge/Status-Prototype-orange?style=for-the-badge](https://img.shields.io/badge/Status-Prototype-orange?style=for-the-badge)" /> \</p>

---

## 📌 About the Project

**GlobalConnect – Satellite-Assisted 6G Network** is an IoT-based smart connectivity prototype designed to demonstrate intelligent network selection using three different communication options: terrestrial towers, aerial drones, and satellite networks.

The project aims to provide reliable connectivity in different network conditions by selecting an available communication network based on signal strength and network availability.

The system uses an ESP32 microcontroller to collect environmental data through a DHT11 sensor. It monitors temperature, humidity, and signal strength, and displays the selected network through an LCD display and LED indicators.

A Python-based network selection module demonstrates intelligent network selection, while a Flask-based web application provides a real-time monitoring dashboard.

The main idea is to explore how terrestrial, aerial, and satellite communication technologies can work together to support future 6G connectivity.

## 🎯 Project Objectives

- To develop an intelligent connectivity prototype for future 6G networks.
- To demonstrate the integration of Tower, Drone, and Satellite networks.
- To monitor environmental conditions using IoT sensors.
- To demonstrate network selection based on signal strength and availability.
- To display network information through an LCD and LED indicators.
- To develop a web-based dashboard for monitoring network information.
- To explore the concept of seamless connectivity in remote and low-network areas.

## 🌍 Proposed Network Architecture

The GlobalConnect prototype demonstrates three connectivity options:

### 1. 📡 Tower Network

- Represents terrestrial mobile network connectivity.
- Selected when the signal strength is strong in the ESP32 prototype.
- Indicated using a Green LED.

### 2. 🚁 Drone Network

- Represents an aerial communication platform.
- Selected when the signal strength is at a medium level in the ESP32 prototype.
- Indicated using a Yellow LED.

### 3. 🛰️ Satellite Network

- Represents satellite-assisted connectivity.
- Selected when the signal strength is weak in the ESP32 prototype.
- Indicated using a Red LED.

## ⚙️ How the System Works

The project follows these steps:

1. The ESP32 starts the system and initializes the connected components.
2. The DHT11 sensor collects temperature and humidity readings.
3. Signal strength is generated for the prototype.
4. The system checks the signal strength.
5. Based on predefined conditions, it selects Tower, Drone, or Satellite connectivity.
6. The selected network is displayed on the 16×2 LCD.
7. The corresponding LED indicator turns ON.
8. Sensor readings, signal strength, and selected network are transmitted through Serial Communication.
9. The Flask-based web application provides a dashboard for monitoring the available information.

## ✨ Key Features

- **Intelligent Network Selection:** Demonstrates selection among Tower, Drone, and Satellite networks.
- **IoT-Based Monitoring:** Collects temperature and humidity data using DHT11.
- **Signal Strength Monitoring:** Demonstrates network selection using signal strength values.
- **LCD Display:** Displays signal strength, temperature, humidity, and selected network.
- **LED Indicators:** Provides visual identification of the selected network.
- **AI Network Module:** Demonstrates network availability and selection logic using Python.
- **Web Dashboard:** Provides a browser-based interface for monitoring network information.
- **Satellite-Assisted Connectivity Concept:** Explores connectivity support for areas with limited terrestrial network coverage.

## 🛠️ Technologies Used

### Hardware Components

| Component                   | Purpose                             |
| --------------------------- | ----------------------------------- |
| ESP32 DevKit V1             | Main microcontroller                |
| DHT11 Sensor                | Temperature and humidity monitoring |
| 16×2 I2C LCD                | Displaying system information       |
| Green LED                   | Tower network indication            |
| Yellow LED                  | Drone network indication            |
| Red LED                     | Satellite network indication        |
| Breadboard and Jumper Wires | Hardware connections                |

### Software Technologies

| Technology           | Purpose                             |
| -------------------- | ----------------------------------- |
| Python               | Network selection logic             |
| Flask                | Web application                     |
| HTML                 | Dashboard structure                 |
| CSS                  | Dashboard styling                   |
| JavaScript           | Dashboard interactions              |
| Arduino IDE          | ESP32 programming                   |
| Serial Communication | ESP32-to-computer data transmission |
| VS Code              | Development environment             |

## 🧠 Network Selection Logic

The ESP32 prototype uses the following signal-strength conditions:

| Signal Strength | Selected Network | LED    |
| --------------- | ---------------- | ------ |
| Above 70%       | Tower            | Green  |
| 41%–70%         | Drone            | Yellow |
| 1%–40%          | Satellite        | Red    |

The Python network module separately demonstrates network availability-based selection.

It generates sample signal and availability values for Tower, Drone, and Satellite networks and selects an available network using predefined priority logic.

**Note:** These are prototype-level demonstration mechanisms, not a production-grade AI model or real satellite communication connection.

## 🔌 Hardware Pin Configuration

### ESP32 Connections

| Component      | ESP32 GPIO Pin |
| -------------- | -------------- |
| DHT11 Data Pin | GPIO 4         |
| Green LED      | GPIO 18        |
| Yellow LED     | GPIO 5         |
| Red LED        | GPIO 19        |
| LCD SDA        | I2C SDA        |
| LCD SCL        | I2C SCL        |

**LCD Configuration:**

- Display: 16×2 I2C LCD
- I2C Address: 0x27

## 📁 Project Structure

```text
Global-Connect-Satellite-Assisted-6g-Network/
│
├── Arduino code.txt    # ESP32 hardware programming
│
├── ai_network.py       # Network selection module
│
├── app.py              # Flask web application
│
├── index.html          # Dashboard interface
│
├── style.css           # Dashboard styling
│
└── README.md           # Project documentation
```

## 💻 Installation and Setup

### Prerequisites

Make sure you have installed:

- Python 3.x
- Arduino IDE
- Visual Studio Code
- ESP32 Board Package
- Required Arduino libraries

### Step 1: Clone the Repository

Open your terminal and execute:

```bash
git clone https://github.com/Subhashree76/Global-Connect-Satellite-Assisted-6g-Network.git
```

### Step 2: Open the Project

```bash
cd Global-Connect-Satellite-Assisted-6g-Network
```

Open the folder in Visual Studio Code.

### Step 3: Install Python Dependencies

```bash
pip install flask pyserial
```

### Step 4: Install Arduino Libraries

Install the following libraries through Arduino IDE Library Manager:

- DHT sensor library
- LiquidCrystal I2C
- Adafruit Unified Sensor

### Step 5: Upload ESP32 Code

1. Open Arduino IDE.
2. Open `Arduino code.txt`.
3. Select the ESP32 DevKit V1 board.
4. Select the correct COM port.
5. Upload the program to ESP32.
6. Connect the hardware components properly.

### Step 6: Run the Python Network Module

```bash
python ai_network.py
```

This executes the Python network selection demonstration.

### Step 7: Start the Flask Application

```bash
python app.py
```

Open the local address displayed in the terminal in your web browser.

## 📊 Expected Output

The project demonstrates the following outputs:

**Hardware Output**

- Temperature readings.
- Humidity readings.
- Signal strength percentage.
- Selected network name.
- Corresponding LED indication.
- LCD-based system monitoring.

**Software Output**

- Network availability information.
- Network selection results.
- Web-based monitoring interface.
- Dashboard representation of system information.

## 🌟 Applications

The proposed GlobalConnect concept can be useful in exploring connectivity solutions for:

- Remote and rural areas.
- Disaster management communication.
- Emergency connectivity systems.
- Smart city infrastructure.
- IoT-based communication systems.
- Areas with limited terrestrial network coverage.
- Future satellite-assisted communication networks.

## 🚀 Future Scope

The project can be extended with the following improvements:

1. **Real AI/ML Integration:** Develop a trained machine learning model for intelligent network selection.
2. **Real Satellite Connectivity:** Integrate compatible satellite communication hardware.
3. **Drone-Based Communication:** Explore UAV-based communication infrastructure.
4. **Advanced Network Monitoring:** Include latency, bandwidth, packet loss, and network availability.
5. **5G and 6G Integration:** Explore advanced terrestrial and non-terrestrial network integration.
6. **Cloud Integration:** Store and monitor network information through cloud services.
7. **Advanced Dashboard:** Add detailed network performance analysis and historical data visualization.
8. **Dynamic Network Switching:** Develop a more advanced handover mechanism between different network types.

## ⚠️ Project Limitations

- This is an academic prototype demonstrating the concept of satellite-assisted 6G connectivity.
- Signal strength values in the ESP32 demonstration are generated using random values.
- The Python network module uses randomly generated signal and availability values.
- The project does not establish an actual connection with a satellite or drone.
- The prototype demonstrates network selection logic rather than a complete 6G communication infrastructure.

## 🎓 Project Information

| Detail                | Information                                             |
| --------------------- | ------------------------------------------------------- |
| Project Name          | GlobalConnect – Satellite-Assisted 6G Network           |
| Project Domain        | Internet of Things (IoT), AI and Wireless Communication |
| Project Type          | Academic / Prototype                                    |
| Main Controller       | ESP32 DevKit V1                                         |
| Programming Languages | Python, C++                                             |
| Web Framework         | Flask                                                   |
| Communication Concept | Tower, Drone and Satellite Integration                  |

## 👩‍💻 Author

**Subhashree Panda**

Computer Science Engineering Student

GitHub: [Subhashree76](https://github.com/Subhashree76)

## 🔗 Project Repository

[GlobalConnect – Satellite-Assisted 6G Network](https://github.com/Subhashree76/Global-Connect-Satellite-Assisted-6g-Network)

## 📚 References

- [ESP32 Documentation](https://docs.espressif.com/projects/esp-idf/en/stable/esp32/)
- [Arduino Documentation](https://docs.arduino.cc/)
- [Python Documentation](https://docs.python.org/3/)
- [Flask Documentation](https://flask.palletsprojects.com/)
- [6G and Satellite Network Research](https://www.indiascienceandtechnology.gov.in/research/architectures-and-protocols-integrated-6g-satellite-networks?language=en)

## 📜 License

This project is available for educational and learning purposes. Please contact the repository owner for permission before redistributing or reusing the project.

---

\<p align="center">
&#x20; \<b>🌐 GlobalConnect – Building the Future of Intelligent Connectivity\</b>
&#x20; \<br>
&#x20; \<i>Connecting Towers, Drones and Satellites for a Smarter Connected World.\</i>
\</p>
