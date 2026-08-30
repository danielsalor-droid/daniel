import sys
from PySide6.QtWidgets import (QApplication, QWidget, QLabel, QLineEdit, QPushButton,
                               QGridLayout, QMessageBox)
import matplotlib.pyplot as plt

class PresupuestoApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("💰 Presupuesto Mensual")
        self.setStyleSheet("""
            QWidget {
                background-color: #1e1e2f;
                color: #ffffff;
                font-family: Segoe UI;
                font-size: 12pt;
            }
            QLineEdit {
                background-color: #2e2e3f;
                border: 1px solid #555;
                border-radius: 5px;
                padding: 5px;
                color: #ffffff;
            }
            QPushButton {
                background-color: #4CAF50;
                color: white;
                font-weight: bold;
                border-radius: 8px;
                padding: 10px;
            }
            QPushButton:hover {
                background-color: #45a049;
            }
        """)
        self.initUI()

    def initUI(self):
        layout = QGridLayout()

        # Campos organizados en grid
        labels = ["Ingreso mensual", "Arriendo", "Servicios públicos", "Transporte",
                  "Salud/Seguros", "Mercado", "Entretenimiento", "Ropa",
                  "Streaming", "Café/Comidas fuera", "Ahorro"]
        self.inputs = {}

        for i, label in enumerate(labels):
            lbl = QLabel(label + ":")
            inp = QLineEdit()
            layout.addWidget(lbl, i, 0)
            layout.addWidget(inp, i, 1)
            self.inputs[label] = inp

        # Botón
        boton = QPushButton("Calcular Presupuesto")
        boton.clicked.connect(self.calcular_presupuesto)
        layout.addWidget(boton, len(labels), 0, 1, 2)

        self.setLayout(layout)

    def calcular_presupuesto(self):
        try:
            ingreso = float(self.inputs["Ingreso mensual"].text())
            arriendo = float(self.inputs["Arriendo"].text())
            servicios = float(self.inputs["Servicios públicos"].text())
            transporte = float(self.inputs["Transporte"].text())
            salud = float(self.inputs["Salud/Seguros"].text())
            mercado = float(self.inputs["Mercado"].text())
            entretenimiento = float(self.inputs["Entretenimiento"].text())
            ropa = float(self.inputs["Ropa"].text())
            streaming = float(self.inputs["Streaming"].text())
            cafe = float(self.inputs["Café/Comidas fuera"].text())
            ahorro = float(self.inputs["Ahorro"].text())

            gastos_fijos = arriendo + servicios + transporte + salud
            gastos_variables = mercado + entretenimiento + ropa
            gustos = streaming + cafe
            total_gastos = gastos_fijos + gastos_variables + gustos + ahorro
            balance = ingreso - total_gastos

            if balance > 0:
                resultado = f"✅ Superávit: {balance:,.0f} COP"
            elif balance == 0:
                resultado = "⚖️ Presupuesto equilibrado"
            else:
                resultado = f"❌ Déficit: {balance:,.0f} COP"

            QMessageBox.information(self, "Resultado", resultado)

            # Gráfico circular
            etiquetas = ["Gastos Fijos", "Gastos Variables", "Gustos", "Ahorro"]
            valores = [gastos_fijos, gastos_variables, gustos, ahorro]

            plt.figure(figsize=(6,6))
            plt.pie(valores, labels=etiquetas, autopct="%1.1f%%", startangle=90)
            plt.title("Distribución de Gastos")
            plt.show()

        except ValueError:
            QMessageBox.warning(self, "Error", "Por favor ingrese valores numéricos válidos.")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana = PresupuestoApp()
    ventana.show()
    sys.exit(app.exec())
