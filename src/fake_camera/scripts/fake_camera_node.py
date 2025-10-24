#!/usr/bin/env python3
import rospy, cv2, glob, os
from sensor_msgs.msg import Image
from cv_bridge import CvBridge

rospy.init_node('fake_camera_node')
pub = rospy.Publisher('/camera/image_raw', Image, queue_size=10)
fps = rospy.get_param('~fps', 10)
png_dir = rospy.get_param('~png_dir', '/mnt/hgfs/raw_frames')
rate = rospy.Rate(fps)
bridge = CvBridge()

files = sorted(glob.glob(os.path.join(png_dir, '*.jpg')))   # 你的图是 jpg
if not files:
    rospy.logerr("No JPG in %s", png_dir)
    rospy.signal_shutdown("no jpg")
idx = 0
while not rospy.is_shutdown():
    img = cv2.imread(files[idx])
    msg = bridge.cv2_to_imgmsg(img, 'bgr8')
    msg.header.stamp = rospy.Time.now()
    pub.publish(msg)
    idx = (idx + 1) % len(files)
    rate.sleep()
  
