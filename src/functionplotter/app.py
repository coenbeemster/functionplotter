import numpy as np
import pyqtgraph as pg
from numpy import pi
from PySide6 import QtWidgets

# PyQtGraph global options
pg.setConfigOption("background", "w")
pg.setConfigOption("foreground", "k")


self.plot_widget = pg.PlotWidget()


class UserInterface(QtWidgets.QMainWindow):
    # hier moet nog teringzooi staan
    def plot(self):
        x = np.linspace(-pi, pi, 100)
        self.plot_widget.plot(x, np.sin(x), symbol=None, pen={"color": "m", "width": 5})
        self.plot_widget.setLabel("left", "y-axis [units]")
        self.plot_widget.setLabel("bottom", "x-axis [units]")
