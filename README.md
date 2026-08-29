# Monte Carlo Stock Price Simulator

A web-based stock price simulation application that uses the Monte Carlo method to generate multiple possible future stock price paths based on user-defined inputs such as initial price, volatility, simulation period, and number of simulations.

## Overview

The application provides an interactive interface where users can enter stock parameters and run multiple Monte Carlo simulations. The Flask backend performs the simulation and statistical analysis, while the frontend displays the results and simulated price paths using Chart.js.

## Features

- Monte Carlo simulation for generating multiple possible stock price paths
- User-defined initial stock price
- User-defined daily volatility
- Custom simulation period
- Configurable number of simulations
- Optional target price input
- Average final price calculation
- Best-case final price calculation
- Worst-case final price calculation
- Probability of reaching the target price
- Interactive visualization of simulated price paths
- JSON-based communication between frontend and backend

## Tech Stack

### Backend
- Python
- Flask
- NumPy
- Pandas

### Frontend
- HTML
- CSS
- JavaScript
- Chart.js

## System Workflow

```text
User Input
    ↓
JavaScript Frontend
    ↓
JSON POST Request
    ↓
Flask API (/simulate)
    ↓
Monte Carlo Simulation
    ↓
Statistical Analysis
    ↓
JSON Response
    ↓
Results + Chart.js Visualization
