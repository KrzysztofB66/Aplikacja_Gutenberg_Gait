from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure


class PlotCanvas(FigureCanvas):
    def __init__(self, parent=None, width=5, height=4, dpi=100):
        fig = Figure(figsize=(width, height), dpi=dpi)
        self.axes = fig.add_subplot(111)
        super().__init__(fig)

    def plot_data(self, data):
        self.axes.clear()
        # Replace this with your real plotting code
        # Example plot: replace `data["F_AP_PRO_1"]` with actual data columns
        self.axes.plot(data, label="Example Plot")
        self.axes.set_title("Measurement Plot")
        self.draw()
