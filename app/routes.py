from flask import Blueprint, render_template, request, jsonify
from app.models import run_full_cycle
from app.utils import chart_generator
from app.utils import validators

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def index():
    return render_template('index.html')

@main_bp.route('/health')
def health():
    return jsonify({"status": "healthy"})

@main_bp.route('/analyze', methods=['POST'])
def analyze():
    try:
        data = request.get_json()
        if not data:
            return jsonify({"error": "No input data provided"}), 400

        validation_errors = validators.validate_all(data)
        if validation_errors:
            return jsonify({"error": "Validation failed", "details": validation_errors}), 400

        result = run_full_cycle(data)
        state_props = result.get('state_properties', [])

        # Prepare interactive chart data (for Plotly)
        steam_points = [s for s in state_props if s['point'] in [1,2,3,4]]
        steam_points.sort(key=lambda x: x['point'])
        gas_points = [s for s in state_props if s['point'] in [5,6,7,8]]
        gas_points.sort(key=lambda x: x['point'])

        hs_data = {
            'entropy': [p['s'] for p in steam_points],
            'enthalpy': [p['h'] for p in steam_points],
            'labels': [str(p['point']) for p in steam_points]
        }

        th_data = {
            'steps': list(range(len(gas_points))),
            'temperature': [p['T'] for p in gas_points],
            'labels': [str(p['point']) for p in gas_points]
        }

        # Generate static diagrams (fallback)
        try:
            hs_diagram = chart_generator.create_hs_diagram(state_props)
        except Exception as e:
            print(f"Error generating h-s diagram: {e}")
            hs_diagram = ""

        try:
            th_diagram = chart_generator.create_th_diagram(state_props)
        except Exception as e:
            print(f"Error generating T-H diagram: {e}")
            th_diagram = ""

        response = {
            "success": True,
            "hs_diagram": hs_diagram,
            "th_diagram": th_diagram,
            "state_properties": state_props,
            "hs_data": hs_data,
            "th_data": th_data
        }

        return jsonify(response)

    except Exception as e:
        print(f"Error in /analyze: {e}")
        return jsonify({"error": str(e)}), 400