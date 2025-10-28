#!/usr/bin/env python3
import rospy
import cv2
import numpy as np
from sensor_msgs.msg import Image
from geometry_msgs.msg import Point
from visualization_msgs.msg import Marker
from cv_bridge import CvBridge

# 全局变量
pub = None
marker_pub = None
bridge = CvBridge()

def callback(msg):
    global pub, marker_pub, bridge
    try:
        img = bridge.imgmsg_to_cv2(msg, 'bgr8')
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        blur = cv2.GaussianBlur(gray, (9, 9), 2)
        
        circles = cv2.HoughCircles(blur, cv2.HOUGH_GRADIENT, 1, 50,
                                  param1=50, param2=30, minRadius=20, maxRadius=60)

        if circles is not None:
            circles = np.uint16(np.around(circles))
            x, y, r = circles[0][0]
            
            # 发布 Point 消息
            pt = Point()
            pt.x = x
            pt.y = y
            pt.z = r
            pub.publish(pt)
            
            # 发布 Marker 消息在 RViz 中显示
            marker = Marker()
            marker.header.frame_id = "camera_frame"  # 需要根据你的坐标系修改
            marker.header.stamp = rospy.Time.now()
            marker.ns = "circle_center"
            marker.id = 0
            marker.type = Marker.SPHERE
            marker.action = Marker.ADD
            
            # 设置圆心位置（需要转换为3D坐标）
            marker.pose.position.x = x / 100.0  # 假设像素到米的缩放
            marker.pose.position.y = y / 100.0
            marker.pose.position.z = 0.0
            
            # 设置大小
            marker.scale.x = 0.05  # 5cm
            marker.scale.y = 0.05
            marker.scale.z = 0.05
            
            # 设置颜色 (红色)
            marker.color.r = 1.0
            marker.color.g = 0.0
            marker.color.b = 0.0
            marker.color.a = 1.0  # 不透明度
            
            marker.lifetime = rospy.Duration()  # 永久显示
            
            marker_pub.publish(marker)
            
            rospy.loginfo("圆心位置: x=%d, y=%d, 半径=%d 像素", x, y, r)
        else:
            rospy.loginfo("未检测到圆形")
            
    except Exception as e:
        rospy.logerr("Error in callback: %s", str(e))

def main():
    global pub, marker_pub
    rospy.init_node('detect_node')
    
    pub = rospy.Publisher('/circle_pose_pixel', Point, queue_size=10)
    marker_pub = rospy.Publisher('/circle_center_marker', Marker, queue_size=10)
    rospy.Subscriber('/camera/image_raw', Image, callback)
    
    rospy.loginfo("Detect node started - 等待图像数据...")
    rospy.spin()

if __name__ == '__main__':
    main()
