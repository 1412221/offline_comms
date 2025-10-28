cmake_minimum_required(VERSION 3.0.2)
project(detect)

# 查找 catkin 和任何其他依赖项
find_package(catkin REQUIRED)

# 将 detect 声明为一个 catkin 包
catkin_package()

# 安装 launch 文件
install(DIRECTORY launch/
  DESTINATION ${CATKIN_PACKAGE_SHARE_DESTINATION}/launch
)

# 安装 scripts 目录中的 Python 脚本
install(DIRECTORY scripts/
  DESTINATION ${CATKIN_PACKAGE_SHARE_DESTINATION}/scripts
  PATTERN "*.py" PERMISSIONS OWNER_READ OWNER_WRITE OWNER_EXECUTE GROUP_READ GROUP_EXECUTE WORLD_READ WORLD_EXECUTE
)
