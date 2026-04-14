Here is the clean, simplified version of the README.md file. I have removed the icons and special formatting to keep it purely professional and practical for your GitHub repository.
InduSense Predict v3.5
Industrial HMI and Control Logic Simulator

InduSense Predict is an Industrial Human-Machine Interface (HMI) and process control simulator. It manages temperature and liquid levels in industrial boiler systems, using engineering logic to ensure safety and equipment longevity.
Key Features

    Hysteresis Logic (Deadband Control): Prevents short cycling by implementing a safety gap between activation and deactivation points to protect motors from mechanical wear.

    Automated Self-Protection: An autonomous emergency shutdown protocol halts operations if the temperature hits a critical threshold (110°C).

    Fault Injection Mode: Allows users to simulate real-world failure scenarios like overheat and overflow with randomized root-cause analysis.

    Data Logging: Records all sensor readings and actuator states with timestamps into a factory_log.csv file.

Project Structure

    core.py: Defines the hardware abstraction layer (Classes for Sensors and Actuators).

    app.py: The main controller and HMI handling the logic, simulation, and GUI.

Installation and Setup

    Ensure Python 3.x is installed on your system.

    Place core.py inside a folder named last_version (or update the import statement in app.py).

    Run the application:
    python app.py

Operational Logic

    Cooling Logic: The cooling pump activates at 95°C and remains active until the temperature is stabilized down to 80°C.

    Filling Logic: The water pump triggers when the level drops below 20% and stops when the tank reaches 90%.

    Emergency Management: Manual or automated "Emergency Stop" resets all actuators to a safe state (OFF).

Roadmap and Future Hardware Integration

This project is designed to evolve into a Cyber-Physical System (CPS):

    Hardware-in-the-Loop (HIL):

        Integration with Arduino or Raspberry Pi to process data from physical sensors (e.g., DS18B20 and HC-SR04).

        Driving physical DC pumps and solenoids via Relay modules.

    Industrial Protocols:

        Implementation of Modbus TCP/RTU protocols to allow the HMI to communicate with industrial PLCs (e.g., Siemens S7 or Schneider Electric).

        Expansion into a SCADA system for monitoring multiple boilers simultaneously.

    Predictive Maintenance:

        Developing Machine Learning models for anomaly detection to predict pump failure by analyzing abnormal temperature patterns.

        Implementing IoT alerts for remote emergency notifications.

Developed by: Mohamed-Said Bouzitouna
Focusing on intelligent automation and localized technical solutions.