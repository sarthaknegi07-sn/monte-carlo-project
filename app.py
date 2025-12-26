from flask import Flask, render_template, request, jsonify
import numpy as np
import pandas as pd

app = Flask(__name__)

def run_monte_carlo(initial_price, volatility, num_days, num_simulations):
    simulations = np.zeros((num_days + 1, num_simulations))
    simulations[0, :] = initial_price
    for i in range(num_simulations):
        for j in range(1, num_days + 1):
            random_shock = np.random.normal(0, volatility)
            simulations[j, i] = simulations[j - 1, i] * (1 + random_shock)
    return simulations

def analyze_results(simulations, target_price):
    final_prices = simulations[-1, :]
    avg_final_price = np.mean(final_prices)
    best_case_price = np.max(final_prices)
    worst_case_price = np.min(final_prices)
    probability = None
    if target_price is not None:
        probability = np.sum(final_prices >= target_price) / len(final_prices) * 100
    return avg_final_price, best_case_price, worst_case_price, probability, final_prices

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/simulate', methods=['POST'])
def simulate():
    data = request.get_json()
    initial_price = float(data['initial_price'])
    volatility = float(data['volatility']) / 100
    num_days = int(data['num_days'])
    num_simulations = int(data['num_simulations'])
    target_price = float(data['target_price']) if data.get('target_price') else None

    simulations = run_monte_carlo(initial_price, volatility, num_days, num_simulations)
    avg_final_price, best_case, worst_case, probability, final_prices = analyze_results(simulations, target_price)

    return jsonify({
        'simulations': simulations.tolist(),
        'avg_final_price': avg_final_price,
        'best_case_price': best_case,
        'worst_case_price': worst_case,
        'probability': probability
    })

if __name__ == '__main__':
    app.run(debug=True)
