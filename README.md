# ProjectSem3_2026

## Project Overview
This project monitors soil moisture. It contains two parts:

1. A simulated soil moisture pipeline: data generation, preprocessing, and future prediction.
2. A Raspberry Pi hardware test using an FC-28 soil moisture sensor with digital output (DO).

The FC-28 AO pin is available, but the Raspberry Pi does not have a built-in ADC. Therefore, continuous analog moisture values are not collected. The DO pin only provides a binary dry/wet signal (0 or 1). The simulated dataset is used for preprocessing and model training.

## Files
- `generate_data.py`: generates 48 hours of simulated soil moisture data at 30-minute intervals.
- `sim_data.csv`: raw simulated data.
- `preprocess.py`: applies moving average denoising and Min-Max normalization.
- `preprocessed.csv`: preprocessed data.
- `denoise_plot.png`: comparison between raw and denoised data.
- `model.py`: builds sequences, splits the data into training and testing sets, and uses Linear Regression and LSTM to predict the next 12 hours (24 steps).
- `prediction_result.png`: prediction result figure.
- `test_do.py`: continuously prints the DO value.
- `collect_do.py`: records timestamp and DO value every 30 seconds.
- `real_do.csv`: real dry/wet records collected from the FC-28 sensor.

## Hardware Connection
- FC-28 VCC -> Raspberry Pi 3.3V (physical pin 1)
- FC-28 GND -> Raspberry Pi GND (physical pin 9)
- FC-28 DO -> GPIO17 (physical pin 11)
- Buzzer is not used in this project.

## How to Run
```bash
python3 generate_data.py
python3 preprocess.py
python3 model.py
python3 test_do.py
python3 collect_do.py
