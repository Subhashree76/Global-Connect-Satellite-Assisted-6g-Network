# GlobalConnect-satellite-assisted-6g-network
An IoT-based smart connectivity prototype integrating tower, drone, and satellite networks with intelligent network selection, sensor monitoring, and a real-time web dashboard for next-generation 6G communication.
🌐 GlobalConnect – Satellite-Assisted 6G Network
Intelligent Hybrid Connectivity Using Terrestrial Towers, Drones & Satellite Networks

<p align="center">
<b>Building a smarter, more reliable and accessible connectivity ecosystem for the next generation of communication.</b>
</p>

<p align="center">
<img src="https://img.shields.io/badge/Domain-6G%20Communication-blueviolet?style=for-the-badge" />
<img src="https://img.shields.io/badge/Technology-IoT-success?style=for-the-badge" />
<img src="https://img.shields.io/badge/Platform-ESP32-orange?style=for-the-badge" />
<img src="https://img.shields.io/badge/Backend-Python%20%7C%20Flask-blue?style=for-the-badge" />
<img src="https://img.shields.io/badge/Status-Prototype-yellow?style=for-the-badge" />
</p>

📌 Overview

GlobalConnect – Satellite-Assisted 6G Network is an IoT-based smart connectivity prototype designed to demonstrate intelligent network selection using three different communication infrastructures:

📡 Terrestrial Tower Network
🚁 Drone-Based Network
🛰️ Satellite Communication Network

The project explores how multiple communication infrastructures can work together to provide more flexible and reliable connectivity, especially in remote areas, disaster-affected regions, rural locations, and places where conventional network infrastructure is unavailable or unreliable.

The system combines an ESP32-based hardware prototype, environmental sensor monitoring, network-selection logic, Python-based processing, and a real-time web dashboard.

The dashboard displays temperature, humidity, signal strength, network selection status, and a live signal-strength graph.

The primary goal is to demonstrate the concept of intelligent hybrid connectivity as a foundation for future 6G communication systems.

🎯 Project Objectives
Develop a hybrid connectivity model integrating terrestrial, aerial, and satellite communication concepts.
Demonstrate intelligent selection between available network options.
Monitor environmental parameters using IoT sensors.
Display real-time sensor and network information through a web-based dashboard.
Explore connectivity solutions for areas with limited or disrupted network infrastructure.
Build a prototype that can be extended with AI-based network optimization and future 6G technologies.
✨ Key Features
1. Hybrid Network Architecture

The project represents three communication layers:

Network	Role
📡 Tower Network	Primary terrestrial connectivity
🚁 Drone Network	Aerial connectivity support
🛰️ Satellite Network	Connectivity option for remote and underserved areas
2. Intelligent Network Selection

The prototype includes network-selection logic to determine which network should be selected.

The Python module (ai_network.py) demonstrates network availability checks and network selection using simulated signal and availability values.

The ESP32 firmware also demonstrates threshold-based network selection using generated signal-strength values.

Note: The current implementation is a prototype. It does not yet perform real communication handovers between physical tower, drone, and satellite networks.
3. IoT-Based Environmental Monitoring

An ESP32 microcontroller collects environmental information using a DHT11 sensor.

The monitored parameters include:

Temperature (°C)
Relative humidity (%)
Simulated signal strength (%)
Selected network type
4. Real-Time Web Dashboard

The web dashboard provides a visual representation of the system's current status.

Dashboard features include:

Live temperature monitoring
Live humidity monitoring
Network selection display
Tower, drone, and satellite status indicators
Signal-strength monitoring
Dynamic signal-strength graph
Automatic data refresh
5. Hardware Status Indicators

Three LEDs indicate the selected network:

LED	Network	Indication
🟢 Green	Tower	Tower selected
🟡 Yellow	Drone	Drone selected
🔴 Red	Satellite	Satellite selected
6. LCD-Based Monitoring

A 16×2 I2C LCD displays the selected network, signal strength, temperature, and humidity directly on the hardware prototype.

🏗️ System Architecture

The project consists of four major layers:

Layer 1: Hardware and Sensor Layer

The ESP32 acts as the primary microcontroller.

It receives environmental data from the DHT11 sensor and controls the LCD and LED indicators.

Layer 2: Network Selection Layer

The prototype uses network-selection logic to represent the selection of tower, drone, or satellite connectivity.

The current firmware uses signal-strength thresholds, while the standalone Python module demonstrates availability-based selection.

Layer 3: Backend Processing Layer

Python and Flask handle serial communication with the ESP32 and expose the collected data through a web API.

Layer 4: Visualization Layer

The frontend uses HTML, CSS, JavaScript, and Chart.js to display live monitoring information.

Architecture Flow
text
                 GLOBALCONNECT SYSTEM
                          |
                          |
                   ESP32 Controller
                          |
                +---------+---------+
                |                   |
             DHT11              Network Logic
             Sensor                  |
                |          +---------+---------+
                |          |         |         |
                |        Tower     Drone   Satellite
                |          |         |         |
                |          +---------+---------+
                |                    |
                +--------------------+
                          |
                  Serial Communication
                          |
                    Python Backend
                       (Flask)
                          |
                     REST API
                     (/data)
                          |
                   Web Dashboard
                          |
              +-----------+-----------+
              |           |           |
          Temperature  Humidity  Signal Strength
                                      |
                               Live Chart

🔄 How the System Works

The working process can be divided into the following steps:

Step 1: Sensor Data Collection

The ESP32 reads temperature and humidity values from the DHT11 sensor.

Step 2: Network Selection

The prototype generates a signal-strength value and selects a network according to the programmed thresholds:

Signal Strength	Selected Network
Above 70%	Tower
41%–70%	Drone
1%–40%	Satellite

Step 3: Hardware Indication

The corresponding LED is activated, and the selected network information is displayed on the LCD.

Step 4: Serial Data Transmission

The ESP32 sends sensor and network information to the computer through serial communication.

Step 5: Backend Processing

The Python Flask application reads serial data and makes the latest values available through the /data endpoint.

Step 6: Dashboard Visualization

The frontend periodically requests updated information from the Flask API and refreshes the displayed values and signal-strength graph.

🛠️ Technologies Used
Hardware
Component	Purpose
ESP32	Main microcontroller
DHT11	Temperature and humidity monitoring
16×2 I2C LCD	Hardware information display
Green LED	Tower network indication
Yellow LED	Drone network indication
Red LED	Satellite network indication
Jumper Wires	Hardware connections
Breadboard	Circuit prototyping
Software and Programming
Technology	Purpose
Python	Backend development and network-selection demonstration
Flask	Web application and API
Arduino C++	ESP32 programming
HTML5	Dashboard structure
CSS3	Dashboard styling
JavaScript	Dynamic dashboard updates
Chart.js	Live signal-strength visualization
PySerial	ESP32 serial communication
📁 Project Structure
text
Global-Connect-Satellite-Assisted-6g-Network/
│
├── Arduino code.txt     # ESP32 firmware
│
├── ai_network.py        # Network selection demonstration
│
├── app.py               # Flask backend application
│
├── index.html           # Web dashboard interface
│
├── style.css            # Dashboard styling
│
└── README.md            # Project documentation


Note: The current repository keeps the frontend files in the root directory. Flask's render_template() and static file conventions expect the following structure when using the existing application code:

text
Global-Connect-Satellite-Assisted-6g-Network/
│
├── app.py
├── ai_network.py
├── Arduino code.txt
│
├── templates/
│   └── index.html
│
└── static/
    └── style.css


Move index.html into templates/ and style.css into static/ before running the Flask application without changing its existing paths.

⚙️ Hardware Setup
Required Connections

The following pin assignments are used in the current ESP32 firmware.

Component	ESP32 Pin
DHT11 Data	GPIO 4
Green LED	GPIO 18
Yellow LED	GPIO 5
Red LED	GPIO 19
I2C LCD SDA	Board-specific I2C SDA
I2C LCD SCL	Board-specific I2C SCL

The LCD uses I2C address 0x27 in the current firmware.

Important: Verify the I2C pins for your ESP32 board and use appropriate current-limiting resistors for the LEDs. Check the sensor and LCD voltage requirements before connecting the hardware.

💻 Installation and Setup
Prerequisites

Make sure the following are installed:

Python 3.9 or later
Arduino IDE
ESP32 board support package
USB cable for ESP32
Required Arduino libraries
A modern web browser
Step 1: Clone the Repository
bash
git clone https://github.com/Subhashree76/Global-Connect-Satellite-Assisted-6g-Network.git


Navigate to the project directory:

bash
cd Global-Connect-Satellite-Assisted-6g-Network

Step 2: Install Python Dependencies

Install the required packages:

bash
pip install flask pyserial

Step 3: Configure the ESP32
Open Arduino IDE.
Open Arduino code.txt.
Install the required libraries:
Wire
LiquidCrystal_I2C
DHT sensor library
Select the appropriate ESP32 board.
Connect the ESP32 through USB.
Upload the firmware.
Step 4: Configure the Serial Port

Open app.py and locate:

python
ser = serial.Serial('COM6', 115200, timeout=1)


Replace COM6 with the serial port assigned to your ESP32.

Examples:

Windows:

python
ser = serial.Serial('COM6', 115200, timeout=1)


Linux:

python
ser = serial.Serial('/dev/ttyUSB0', 115200, timeout=1)


macOS:

python
ser = serial.Serial('/dev/cu.usbserial-0001', 115200, timeout=1)


Use the actual serial port available on your computer.

Make sure the Arduino Serial Monitor is closed before starting the Flask application, because the same serial port cannot normally be accessed by both applications simultaneously.

Step 5: Start the Flask Application

Run:

bash
python app.py


After successful startup, the Flask application will be available at:

text
http://127.0.0.1:5000


Open this address in your browser to access the GlobalConnect dashboard.

Step 6: Monitor Live Data

Once the ESP32 is connected and transmitting serial data, the dashboard will display:

Temperature
Humidity
Selected network
Signal strength
Network status
Live signal-strength graph
📊 Dashboard Preview

The GlobalConnect dashboard is designed to provide a centralized monitoring interface.

The dashboard includes:

Dashboard Section	Information
Temperature	Current temperature in °C
Humidity	Current relative humidity
Tower Status	Tower selection status
Drone Status	Drone selection status
Satellite Status	Satellite selection status
AI Selected Network	Selected network
Signal Strength	Current signal value
Network Performance	Live signal-strength graph

The graph displays recent signal-strength readings over time.

🧠 Network Selection Logic

The project demonstrates two approaches to network selection.

ESP32-Based Selection

The ESP32 firmware generates a signal-strength value and applies threshold-based selection.

cpp
if (signalStrength > 70)
{
    network = "Tower";
}
else if (signalStrength > 40)
{
    network = "Drone";
}
else
{
    network = "Satellite";
}

Python-Based Selection

The ai_network.py module demonstrates availability-based selection using simulated network statuses.

Its current priority is:

Satellite
Tower
Drone
No Network Available

The Python module is a standalone demonstration and is not currently integrated into the live Flask dashboard's network-selection pipeline.

🌍 Real-World Applications

GlobalConnect explores potential applications in several areas:

1. Remote and Rural Connectivity

Providing alternative connectivity concepts for locations where terrestrial communication infrastructure is limited.

2. Disaster Management

Exploring hybrid connectivity solutions for emergency communication when conventional network infrastructure becomes unavailable.

3. Smart Cities

Supporting future research into intelligent connectivity management for smart infrastructure.

4. Agriculture and Remote Monitoring

Supporting IoT-based monitoring systems in geographically isolated agricultural regions.

5. Emergency Communication

Exploring the use of multiple connectivity layers to improve communication availability during critical situations.

6. Future 6G Research

Serving as an educational prototype for understanding heterogeneous networks, aerial communication, satellite-assisted connectivity, and intelligent network selection.

🚀 Future Enhancements

The project can be extended with the following improvements:

Implement real-time network availability detection.
Integrate an actual AI/ML-based network selection model.
Connect the network-selection module with the Flask dashboard.
Implement real signal-strength measurements instead of simulated values.
Explore real drone-based communication infrastructure.
Integrate satellite communication hardware or a suitable satellite connectivity service.
Implement intelligent handover between different network technologies.
Add latency, bandwidth, packet loss, and network reliability monitoring.
Develop a cloud-based monitoring platform.
Add historical data storage and analytics.
Implement mobile-friendly dashboard support.
Explore software-defined networking for intelligent connectivity management.
🔬 Project Scope and Limitations

This project is an educational and experimental prototype demonstrating the concept of satellite-assisted hybrid connectivity for future 6G networks.

The current implementation:

Uses generated signal-strength values in the ESP32 firmware.
Uses simulated network availability and signal values in the standalone Python module.
Uses USB serial communication between the ESP32 and the Flask backend.
Demonstrates network selection through software logic rather than actual radio-network handover.
Does not establish real satellite or drone communication links.

Actual 6G connectivity, satellite integration, drone communication, and autonomous network handover require additional hardware, communication interfaces, protocols, and infrastructure.

These capabilities are potential directions for future development.

🤝 Contributing

Contributions, suggestions, and improvements are welcome!

To contribute:

Fork this repository.
Create a new feature branch.
bash
git checkout -b feature/your-feature-name

Make your changes.
Commit your changes.
bash
git commit -m "Add: your feature description"

Push the branch.
bash
git push origin feature/your-feature-name

Open a Pull Request.
🔮 Vision

Our vision is to explore a future where connectivity is not limited by geographical boundaries or dependence on a single communication infrastructure.

By combining terrestrial networks, aerial platforms, and satellite communication with intelligent network selection, GlobalConnect aims to demonstrate a flexible connectivity architecture for future-generation communication systems.

One Network Is Not Enough. Connect Everywhere with GlobalConnect.

👩‍💻 Author
Subhashree
GitHub: @Subhashree76
Project Repository: Global Connect – Satellite-Assisted 6G Network

📜 License
No license is currently specified in this repository.

If you intend to make this project open source, consider adding an appropriate license, such as the MIT License, after confirming that it matches your distribution and usage requirements.

<p align="center">
<b>🌐 GLOBALCONNECT</b>
<br/>
<i>Connecting the Present. Exploring the Future of 6G.</i>
</p>
