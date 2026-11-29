from flask import Flask, render_template, jsonify
import serial
import time
import threading

app = Flask(__name__)


temperature = "0"
humidity = "0"
signal = "0"
network = "No Network"

def read_serial():
    global temperature, humidity, signal, network
    try:
        ser = serial.Serial('COM6', 115200, timeout=1) 
        time.sleep(3)
        ser.reset_input_buffer()
        print("ESP32 connected")

        while True:
            if ser.in_waiting > 0:
                line = ser.readline().decode('utf-8').strip()
                print(f"ESP se aaya: {line}") 

                parts = line.split(',')
                if len(parts) == 4:
                    temperature = parts[0]
                    humidity = parts[1]
                    signal = parts[2]
                    network = parts[3] 

    except Exception as e:
        print(f"COM6 error: {e}")

threading.Thread(target=read_serial, daemon=True).start()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/data')
def get_data():
    return jsonify({
        'temperature': temperature,
        'humidity': humidity,
        'signal': signal,
        'network': network
    })

if __name__ == '__main__':
    app.run(debug=True, use_reloader=False)