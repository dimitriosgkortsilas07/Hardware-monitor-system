from flask import Flask, render_template, jsonify
from collector import get_metrics, get_colors, get_health, get_date
from tempretaturemonitor import get_temperatures

app = Flask(__name__)


def get_dashboard_data():
    metrics=get_metrics()
    temps=get_temperatures()

    cpu=metrics["cpu"]
    memory=metrics["memory"]
    disk=metrics["disk"]
    gpu_value =temps["gpu_value"]
    
    
    return {
        "health":get_health(),
        "now":get_date(),

        "cpu": cpu,
        "cpu_col": get_colors(cpu),
        "cpu_temp": temps["cpu_temp"],
        "cpu_name": temps["cpu_name"],



        "gpu_value": gpu_value,
        "gpu_col": get_colors(gpu_value) if gpu_value is not None else "#334155",
        "gpu_temp": temps["gpu_temp"],
        "gpu_name": temps["gpu_name"],
        "disk":metrics["total"],
        "memory":metrics["memory"],
        "totalmemory":metrics["totalmemory"],
        "memorypercentage":metrics["memorypercentage"],
        "diskpercentage":metrics["diskpercentage"],
        "disk_col":get_colors(disk.percent),
        "ram_col":get_colors(memory.percent),
        "usedmemory":metrics["usedmemory"],
        "totaldisk": metrics["total"],
        "useddisk": metrics["used"],
        "freedisk": metrics["free"],
        "diskpercent": metrics["percent"]
    }


@app.route("/")
def index():
    return render_template(
        "dashboard.html",
        **get_dashboard_data()
    )


@app.route("/api/data")
def api_data():
    return jsonify(get_dashboard_data())


if __name__ == "__main__":
    app.run(debug=True)
