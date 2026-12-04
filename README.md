# Hi, I'm Ganesh 👋

Embedded systems & measurement engineer in Munich. I build sensing and control systems that work on real hardware, from the sensor front end through the firmware to the data.

- 🎓 M.Eng Analytical Instruments, Measurement & Sensor Technology, Hochschule Coburg (exchange semester at USST Shanghai, 2026)
- 🚀 Embedded Systems Engineer Intern @ Elara Aerospace: test-bench controller on STM32N6 – 4–20 mA pressure calibration up to 200 bar, PI valve control under ThreadX RTOS, UDP telemetry, OTA updates with A/B fallback, power-fail-safe flash logging and a Python operator GUI
- 🔍 Open to internships, working-student roles, full-time roles from April 2027 and PhD positions

## Featured projects

| Project | What it shows | Stack |
|---|---|---|
| [fedsense](https://github.com/Ganesh999-tech/fedsense) | Federated learning across sensor sites; per-site calibration lifts FedAvg from 70.1% to 90.8% on unseen data | Python, PyTorch |
| [BMI270-Thermal-Drift-Compensation](https://github.com/Ganesh999-tech/BMI270-Thermal-Drift-Compensation) | IMU drift characterised from 13–50 °C and compensated in real-time firmware | C, STM32H743, MATLAB |
| [SINDy Mass Depletion](https://github.com/Ganesh999-tech/Sparse-Identification-of-Nonlinear-Dynamics-for-Mass-Depletion) | Data-driven identification of mass depletion in a simulated aircraft | MATLAB, SINDy |
| [SINDy-Pendulum-Discovery](https://github.com/Ganesh999-tech/SINDy-Pendulum-Discovery) | Pendulum equation of motion discovered from raw smartphone gyroscope data | MATLAB, SINDy |
| [Lunar thermal anomaly detection](https://github.com/Ganesh999-tech/Guidance_Navigation_Control) | Isolation Forest on Chandrayaan-3 ChaSTE lunar surface temperature data | MATLAB, ML |
| [Computer_Based_Measurement_Control](https://github.com/Ganesh999-tech/Computer_Based_Measurement_Control) | Automated V–I characterisation of instruments over SCPI | Python, PyVISA, PyQt |
| [Smart-Explorer-Robot](https://github.com/Ganesh999-tech/Smart-Explorer-Robot) | PID heading control with IMU, stuck detection and sector scanning | C++, Arduino |
| [VISOR](https://github.com/Ganesh999-tech/VISOR) | Camera-based odometry and recognition prototype | Python, OpenCV |

## Skills

**Embedded:** C, STM32 (Cortex-M55/M7), ThreadX, FreeRTOS, NetX Duo, SPI/I2C/CAN/RS-485, OTA updates, Jetson Orin Nano  
**Signals & control:** sensor calibration, drift compensation, FFT, PID, Kalman filters, SINDy, MATLAB  
**ML:** PyTorch, 1D CNNs for sensor data, federated learning, anomaly detection  
**Hardware & lab:** PCB design, LTspice, ADI Signal Chain Designer, oscilloscope, instrument automation (PyVISA), FPGA basics (Verilog, Vivado, Artix-7)

## Currently working on

- 📡 **Heterodyne ADC test bench:** ADF4351 PLL + AD831 mixer + AD9226 12-bit 65 MSPS ADC, captured on an Artix-7 FPGA (Basys 3) – ADC characterisation (SNR, SINAD, SFDR, ENOB per IEEE 1241)
- 📶 60 GHz FMCW radar (Infineon BGT60TR13C): FreeRTOS firmware streaming raw data over Wi-Fi, range/Doppler FFT in Python
- ⏱️ IEEE 1588 PTP time synchronisation on STM32N6 Ethernet for synchronised multi-controller data acquisition
- 🔬 Analog fundamentals: op amps, filters and ADC front ends, simulation vs. bench

📫 [LinkedIn](https://www.linkedin.com/in/ganesh-yerramsetti-7a72043a7) · Ganeshyerramsetty999@gmail.com
