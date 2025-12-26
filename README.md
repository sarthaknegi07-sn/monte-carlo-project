# Monte Carlo Stock Price Simulator

This project is a web-based application that simulates future stock prices using the Monte Carlo method.

## What we have done today

*   Set up a new project structure with a Flask backend and a web frontend.
*   Created a Python backend with Flask to perform the Monte Carlo simulation.
*   Developed an HTML, CSS, and JavaScript frontend to provide an interactive user interface.
*   Established communication between the frontend and backend using a JSON API.
*   The application is now fully functional and can be run locally.

## Algorithms Used

*   **Monte Carlo Simulation:** The core of the application is the Monte Carlo simulation, which models the future stock price by generating a large number of random paths. Each path is a sequence of daily price changes, where each change is a random step determined by the stock's volatility.
*   **Statistical Analysis:** After running the simulations, the application performs a statistical analysis of the results. It calculates the average final price, the best and worst-case scenarios (maximum and minimum final prices), and the probability of reaching a target price.

## Data Structures

*   **NumPy Arrays:** The backend uses NumPy arrays to efficiently store and process the simulated price paths.
*   **Pandas DataFrames:** Pandas DataFrames are used for data analysis and manipulation of the simulation results.
*   **JSON:** JSON is the data format used for communication between the frontend and backend.

## Libraries Used

### Backend (Python)

*   **Flask:** A micro web framework for Python, used to create the backend API.
*   **NumPy:** A library for numerical computing in Python, used for the Monte Carlo simulation.
*   **Pandas:** A library for data manipulation and analysis.

### Frontend (JavaScript)

*   **Chart.js:** A JavaScript library for creating interactive charts and graphs.

## How to Run

1.  **Install dependencies:** Open a terminal in the project directory and run `pip install -r requirements.txt`.
2.  **Run the backend:** In the same terminal, run `python app.py`.
3.  **Open in browser:** Open your web browser and go to `http://127.0.0.1:5000`.
