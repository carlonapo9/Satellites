# Satellite Orbital Visualizer

Real-time satellite orbit simulation using SGP4 propagation and TLE data.

## Live Repo
https://github.com/carlonapo9/Satellites

## Features
- Real-time satellite propagation using SGP4
- Interactive 3D Earth visualization (Plotly + Dash)
- Smooth live updates without camera reset
- Automatic TLE fetching with local fallback cache
- Stable client-side interaction (zoom, rotate, drag preserved)

## Tech Stack
- Python
- NumPy
- Plotly
- Dash
- SGP4
- Requests

## How it works
The system:
1. Fetches TLE orbital elements
2. Converts them using SGP4 propagation
3. Streams updated satellite positions every second
4. Renders them in a WebGL 3D scene

## Installation

```bash
git clone https://github.com/carlonapo9/Satellites.git
cd Satellites
pip install -r requirements.txt