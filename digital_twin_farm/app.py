from flask import Flask, render_template, jsonify
from engine.simulator import Simulator

app = Flask(__name__)
sim = Simulator()

@app.route("/")
def index():
    """Render the main dashboard"""
    return render_template("index.html")

@app.route("/simulate")
def simulate():
    """Simulate one day and return the status"""
    return jsonify(sim.run_day())

@app.route("/add-animal")
def add_animal():
    """Add a new animal (Cow by default)"""
    sim.farm.add_animal("Cow")  
    return jsonify({"status": "ok", "total_animals": len(sim.farm.animals)})

@app.route("/feed-all")
def feed_all():
    """Feed all animals (reset hunger to 0)"""
    for animal in sim.farm.animals:
        animal.hunger = 0
    return jsonify({"status": "all fed"})

@app.route("/random-event")
def random_event():
    """Trigger a random event"""
    msg = sim.random_event()
    return jsonify({"message": msg})

@app.route("/health-stats")
def health_stats():
    """Return average health of all animals"""
    avg = sim.average_health()
    return jsonify({"average_health": avg})

if __name__ == "__main__":
    app.run(debug=True)
