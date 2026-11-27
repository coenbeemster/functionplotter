"""GUI for plotting sine function from a certain start value to a certain stop value in a certain amount of steps, those 3 parameters can all live be changed and user will see the results directly in the interface."""

import math
import sys

import numpy as np
import pyqtgraph as pg
from numpy import pi
from PySide6 import QtWidgets
from PySide6.QtCore import Slot

# PyQtGraph global options
pg.setConfigOption("background", "w")
pg.setConfigOption("foreground", "k")


def main():
    """Starting up and showing GUI."""
    app = QtWidgets.QApplication(sys.argv)
    ui = UserInterface()
    ui.show()
    sys.exit(app.exec())


class UserInterface(QtWidgets.QMainWindow):
    def __init__(self):
        """Generates a GUI where something can be plotted depending on function plot(). It will generate a GUI with the plot on the left en changing start/stop parameters and amount of steps trough Q(Double)SpinBoxes on the right."""
        super().__init__()
        central_widget = QtWidgets.QWidget()
        self.setCentralWidget(central_widget)
        hbox = QtWidgets.QHBoxLayout()
        central_widget.setLayout(hbox)
        vbox = QtWidgets.QVBoxLayout()
        hbox.addLayout(vbox)
        self.plot_widget = pg.PlotWidget()
        vbox.addWidget(self.plot_widget)
        # self.setCentralWidget(self.plot_widget)

        self.start_value = QtWidgets.QDoubleSpinBox(minimum=-100000, maximum=100000)
        hbox.addWidget(self.start_value)
        self.stop_value = QtWidgets.QDoubleSpinBox(minimum=-100000, maximum=100000)
        hbox.addWidget(self.stop_value)
        self.amount_of_points = QtWidgets.QSpinBox(minimum=0, maximum=100000)
        hbox.addWidget(self.amount_of_points)

        self.start_value.setValue(-1 * math.pi)
        self.stop_value.setValue(math.pi)
        self.amount_of_points.setValue(100)

        self.start_value.valueChanged.connect(self.plot)
        self.stop_value.valueChanged.connect(self.plot)
        self.amount_of_points.valueChanged.connect(self.plot)

        self.plot()

    @Slot()
    def plot(self):
        """Creates a sin wave from start to stop value with total steps depended on users preference, self.plot_widget.clear so the different graphs wont overwrite eachother."""
        self.plot_widget.clear()
        start = self.start_value.value()
        stop = self.stop_value.value()
        points = self.amount_of_points.value()
        x = np.linspace(start, stop, points)
        self.plot_widget.plot(x, np.sin(x), symbol=None, pen={"color": "m", "width": 5})
        self.plot_widget.setLabel("left", "y-axis [units]")
        self.plot_widget.setLabel("bottom", "x-axis [units]")


if __name__ == "__main__":
    main()
