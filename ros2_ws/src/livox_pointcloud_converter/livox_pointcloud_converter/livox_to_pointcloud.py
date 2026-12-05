import rclpy
from rclpy.node import Node

from livox_ros_driver2.msg import CustomMsg
from sensor_msgs.msg import PointCloud2, PointField
from sensor_msgs_py import point_cloud2


class LivoxToPointCloud(Node):

    def __init__(self):
        super().__init__('livox_to_pointcloud')

        self.subscription = self.create_subscription(
            CustomMsg,
            '/livox/lidar',
            self.callback,
            10
        )

        self.publisher = self.create_publisher(
            PointCloud2,
            '/livox/points',
            10
        )

        self.get_logger().info(
            'Livox CustomMsg to PointCloud2 converter started.'
        )

    def callback(self, msg):
        fields = [
            PointField(
                name='x', offset=0,
                datatype=PointField.FLOAT32, count=1
            ),
            PointField(
                name='y', offset=4,
                datatype=PointField.FLOAT32, count=1
            ),
            PointField(
                name='z', offset=8,
                datatype=PointField.FLOAT32, count=1
            ),
            PointField(
                name='intensity', offset=12,
                datatype=PointField.FLOAT32, count=1
            ),
        ]

        points = [
            (
                p.x,
                p.y,
                p.z,
                float(p.reflectivity)
            )
            for p in msg.points
        ]

        cloud = point_cloud2.create_cloud(
            msg.header,
            fields,
            points
        )

        self.publisher.publish(cloud)


def main(args=None):
    rclpy.init(args=args)
    node = LivoxToPointCloud()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
