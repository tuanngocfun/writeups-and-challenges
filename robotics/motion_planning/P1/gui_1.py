#!/usr/bin/env python3
# coding: utf-8
import sys

from PySide6.QtWidgets import (QLineEdit, QPushButton, QApplication,
    QVBoxLayout, QDialog, QGridLayout)

from coppeliasim_zmqremoteapi_client import *

class Form(QDialog):
    def __init__(self, leftMotor, rightMotor, parent=None):
        super(Form, self).__init__(parent)

        self.leftMotor = leftMotor
        self.rightMotor = rightMotor
        self.speed = 1.0

        self.buttonStart = QPushButton("Start")
        self.buttonStop = QPushButton("Stop")
        layout = QGridLayout()
        layout.addWidget(self.buttonStart,4,1)
        layout.addWidget(self.buttonStop,5,1)
        self.setLayout(layout)

        self.buttonStart.clicked.connect(self.startSim)
        self.buttonStop.clicked.connect(self.stopSim)

    def startSim(self):
        sim.setJointTargetVelocity(self.leftMotor, 0.0)
        sim.setJointTargetVelocity(self.rightMotor, 0.0)
        sim.startSimulation()
        print("Simulation started")
        sim.setJointTargetVelocity(self.leftMotor, -self.speed)
        sim.setJointTargetVelocity(self.rightMotor, self.speed)

    def stopSim(self):
        sim.setJointTargetVelocity(self.leftMotor, 0.0)
        sim.setJointTargetVelocity(self.rightMotor, 0.0)
        print("Simulation stopped")

if __name__ == '__main__':
    print('Program started')

    client = RemoteAPIClient()
    sim = client.getObject('sim')

    leftMotor = sim.getObject("/bubbleRob/leftMotor")
    rightMotor = sim.getObject("/bubbleRob/rightMotor")

    app = QApplication(sys.argv)
    form = Form(leftMotor, rightMotor)
    form.show()
    app.exec()
    print("GUI closed")


