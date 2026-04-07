import rclpy
from rclpy.node import Node
from std_msgs.msg import String
import matplotlib
# Usar el backend 'Agg' es fundamental en Docker para evitar errores de interfaz gráfica
matplotlib.use('Agg') 
import matplotlib.pyplot as plt
import re

class PlotterNode(Node):
    def __init__(self):
        super().__init__('plotter_node')
        self.subscription = self.create_subscription(
            String, 'sensor_data', self.listener_callback, 10)

        # Timer para graficar cada 5 segundos
        self.timer = self.create_timer(5.0, self.plot_data)
        self.temperaturas = []

    def listener_callback(self, msg):
        # Buscamos solo los números dentro del mensaje de texto
        match = re.search(r'\d+', msg.data)
        if match:
            temp = int(match.group())
            self.temperaturas.append(temp)
            self.get_logger().info(f'Dato registrado para gráfica: {temp}°C')

    def plot_data(self):
        if not self.temperaturas:
            return # No graficar si no hay datos

        plt.figure()
        plt.plot(self.temperaturas, marker='o', linestyle='-', color='r')
        plt.title('Evolución de la Temperatura Simulada')
        plt.xlabel('Número de Lecturas')
        plt.ylabel('Temperatura (°C)')
        plt.grid(True)

        # Guardar la imagen en el volumen compartido
        plt.savefig('/ros2_ws/data/sensor_plot.png')
        plt.close() # Cerrar figura para liberar memoria

        self.get_logger().info('✅ Gráfico guardado en /ros2_ws/data/sensor_plot.png')

def main(args=None):
    rclpy.init(args=args)
    node = PlotterNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
