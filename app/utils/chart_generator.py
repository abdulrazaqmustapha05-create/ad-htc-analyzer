import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import io
import base64

def create_hs_diagram(states):
    steam_points = [s for s in states if s['point'] in [1,2,3,4]]
    if len(steam_points) < 2:
        return ""
    steam_points.sort(key=lambda x: x['point'])
    s_vals = [p['s'] for p in steam_points]
    h_vals = [p['h'] for p in steam_points]

    plt.figure(figsize=(6,4), dpi=100)
    plt.plot(s_vals, h_vals, 'bo-', linewidth=2, markersize=8, label='Steam Cycle')
    for p in steam_points:
        plt.annotate(str(p['point']), (p['s'], p['h']), xytext=(5,5), textcoords='offset points', ha='center')
    plt.xlabel('Entropy (kJ/kg·K)')
    plt.ylabel('Enthalpy (kJ/kg)')
    plt.title('h‑s Diagram (Steam Heating Loop)')
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.legend()
    plt.tight_layout()

    buf = io.BytesIO()
    plt.savefig(buf, format='png', dpi=100, bbox_inches='tight')
    plt.close()
    buf.seek(0)
    return base64.b64encode(buf.getvalue()).decode('utf-8')

def create_th_diagram(states):
    gas_points = [s for s in states if s['point'] in [5,6,7,8]]
    if len(gas_points) < 2:
        return ""
    gas_points.sort(key=lambda x: x['point'])
    x_vals = list(range(len(gas_points)))
    T_vals = [p['T'] for p in gas_points]

    plt.figure(figsize=(6,4), dpi=100)
    plt.plot(x_vals, T_vals, 'ro-', linewidth=2, markersize=8, label='Gas Cycle')
    for i, p in enumerate(gas_points):
        plt.annotate(str(p['point']), (x_vals[i], T_vals[i]), xytext=(5,5), textcoords='offset points', ha='center')
    plt.xlabel('Process Step (Compressor → Combustor → Turbine)')
    plt.ylabel('Temperature (°C)')
    plt.title('T‑H Diagram (Gas Cycle)')
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.legend()
    plt.tight_layout()

    buf = io.BytesIO()
    plt.savefig(buf, format='png', dpi=100, bbox_inches='tight')
    plt.close()
    buf.seek(0)
    return base64.b64encode(buf.getvalue()).decode('utf-8')