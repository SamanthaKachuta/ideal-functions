"""Draws the results with Bokeh and saves them as one HTML page."""

from bokeh.layouts import column
from bokeh.plotting import figure, output_file, save


def plot_results(train, ideal, selection, mapping, path="results.html"):
    """Save one chart per training function and one of the test points."""
    output_file(path, title="Ideal function selection")
    charts = []

    # Training data as dots, the chosen ideal function as a line
    for train_col, (ideal_col, _) in selection.items():
        chart = figure(
            title=f"Training {train_col} and ideal {ideal_col}",
            x_axis_label="x", y_axis_label="y", width=700, height=350,
        )
        chart.scatter(train["x"], train[train_col], size=3,
                      legend_label=f"training {train_col}")
        chart.line(ideal["x"], ideal[ideal_col], line_width=2,
                   color="red", legend_label=f"ideal {ideal_col}")
        charts.append(chart)

    # Mapped test points, coloured by the ideal function they belong to
    chart = figure(title="Mapped test points", x_axis_label="x",
                   y_axis_label="y", width=700, height=350)
    colours = ["navy", "green", "orange", "purple"]
    for (ideal_col, _), colour in zip(selection.values(), colours):
        chart.line(ideal["x"], ideal[ideal_col], color=colour, alpha=0.4,
                   legend_label=ideal_col)
        points = mapping[mapping["No. of ideal func"] == ideal_col]
        chart.scatter(points["X"], points["Y"], size=6, color=colour)
    charts.append(chart)

    save(column(*charts))