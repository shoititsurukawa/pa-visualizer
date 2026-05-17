# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.

http://127.0.0.1:8050/](http://127.0.0.1:8050/
"""

import dash
from dash import dcc, html
from dash.dependencies import Input, Output
import plotly.graph_objects as go
import numpy as np

# 1. Generate dummy PA Data (Replace with your actual data)
t = np.linspace(0, 100, 1000)
x = np.sin(t) * np.exp(-t/200) # Input amplitude variation
y = x / (1 + 0.2 * x**2)        # AM-AM distortion
phase_deg = 5 * x**2           # AM-PM distortion

app = dash.Dash(__name__)

app.layout = html.Div([
    html.H1("Power Amplifier Interactive Analysis"),
    dcc.Graph(id='time-plot'),
    html.Div([
        dcc.Graph(id='amam-plot', style={'display': 'inline-block', 'width': '50%'}),
        dcc.Graph(id='ampm-plot', style={'display': 'inline-block', 'width': '50%'})
    ])
])

def create_figures(selected_idx=None):
    # Base markers/lines configuration
    marker_config = dict(size=6, color='blue')
    if selected_idx is not None:
        # Highlight the selected point in red
        colors = ['blue'] * len(x)
        colors[selected_idx] = 'red'
        sizes = [6] * len(x)
        sizes[selected_idx] = 14
        marker_config = dict(size=sizes, color=colors)

    # Time Domain Plot
    fig_time = go.Figure()
    fig_time.add_trace(go.Scatter(y=x, name='Input', mode='lines+markers', marker=marker_config))
    fig_time.add_trace(go.Scatter(y=y, name='Output', mode='lines'))
    fig_time.update_layout(title="Time Domain", clickmode='event+select')

    # AM-AM Plot
    fig_amam = go.Figure()
    fig_amam.add_trace(go.Scatter(x=x, y=y, mode='markers', marker=marker_config))
    fig_amam.update_layout(title="AM-AM", xaxis_title="|X|", yaxis_title="|Y|", clickmode='event+select')

    # AM-PM Plot
    fig_ampm = go.Figure()
    fig_ampm.add_trace(go.Scatter(x=x, y=phase_deg, mode='markers', marker=marker_config))
    fig_ampm.update_layout(title="AM-PM", xaxis_title="|X|", yaxis_title="Phase Dev (deg)", clickmode='event+select')

    return fig_time, fig_amam, fig_ampm

@app.callback(
    [Output('time-plot', 'figure'), Output('amam-plot', 'figure'), Output('ampm-plot', 'figure')],
    [Input('amam-plot', 'clickData'), Input('time-plot', 'clickData'), Input('ampm-plot', 'clickData')]
)
def update_plots(click_amam, click_time, click_ampm):
    # Determine which plot was clicked and get the sample index
    ctx = dash.callback_context
    if not ctx.triggered:
        return create_figures()
    
    trigger_input = ctx.triggered[0]['value']
    if trigger_input and 'points' in trigger_input:
        selected_idx = trigger_input['points'][0]['pointIndex']
        return create_figures(selected_idx)
    
    return create_figures()

if __name__ == '__main__':
    # Changed from app.run_server(debug=True) to comply with the updated Dash API
    app.run(debug=True)