import numpy as np
import plotly.graph_objects as go
from dash import Dash, dcc, html, Input, Output
from datetime import datetime, timezone

from src.data.tle_fetcher import fetch_tle_data
from src.physics.orbital_engine import OrbitalEngine


# -------------------------
# DATA
# -------------------------
sats = fetch_tle_data()
engine = OrbitalEngine(sats)


# -------------------------
# EARTH
# -------------------------
def create_earth():
    u = np.linspace(0, 2 * np.pi, 60)
    v = np.linspace(0, np.pi, 60)

    x = 6371 * np.outer(np.cos(u), np.sin(v))
    y = 6371 * np.outer(np.sin(u), np.sin(v))
    z = 6371 * np.outer(np.ones_like(u), np.cos(v))

    return go.Surface(
        x=x, y=y, z=z,
        colorscale=[[0, "#0b1d39"], [0.5, "#1f4e79"], [1, "#4fa3ff"]],
        showscale=False,
        opacity=0.95,
        lighting=dict(
            ambient=0.7,
            diffuse=0.8,
            specular=0.4,
            roughness=0.9
        )
    )


# -------------------------
# INITIAL FIGURE (NEVER REBUILT)
# -------------------------
fig = go.Figure()

fig.add_trace(create_earth())

fig.add_trace(go.Scatter3d(
    x=[], y=[], z=[],
    mode="markers",
    marker=dict(size=2, color="red"),
))

fig.update_layout(
    paper_bgcolor="black",
    margin=dict(l=0, r=0, t=40, b=0),

    # THIS is the only camera protection needed
    uirevision="fixed-camera",

    scene=dict(
        xaxis=dict(visible=False),
        yaxis=dict(visible=False),
        zaxis=dict(visible=False),
        aspectmode="data",
        camera=dict(
            eye=dict(x=2.6, y=2.6, z=1.3),
            up=dict(x=0, y=0, z=1)
        ),
        bgcolor="black"
    ),
    showlegend=False
)


# -------------------------
# APP
# -------------------------
app = Dash(__name__)

app.layout = html.Div([
    dcc.Graph(
        id="space",
        figure=fig,
        config={
            "scrollZoom": True,
            "displayModeBar": True
        }
    ),

    dcc.Interval(
        id="tick",
        interval=5000,   # SGP4-safe timestep
        n_intervals=0
    )
])


# -------------------------
# ONLY UPDATE DATA (NO CAMERA / NO LAYOUT TOUCH)
# -------------------------
@app.callback(
    Output("space", "extendData"),
    Input("tick", "n_intervals")
)
def update(n):
    now = datetime.now(timezone.utc)

    positions = engine.get_positions(now)

    xs, ys, zs = [], [], []

    for p in positions[:300]:
        x, y, z = p["position_km"]
        xs.append(x)
        ys.append(y)
        zs.append(z)

    return (
        dict(x=[xs], y=[ys], z=[zs]),
        [1],
        300
    )


# -------------------------
# RUN
# -------------------------
if __name__ == "__main__":
    app.run(debug=False)