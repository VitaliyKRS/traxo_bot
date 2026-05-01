# Distributed under the OSI-approved BSD 3-Clause License.  See accompanying
# file Copyright.txt or https://cmake.org/licensing for details.

cmake_minimum_required(VERSION 3.5)

file(MAKE_DIRECTORY
  "/home/vitalii/robot_ws/build/micro_ros_agent/agent/src/xrceagent"
  "/home/vitalii/robot_ws/build/micro_ros_agent/agent/src/xrceagent-build"
  "/home/vitalii/robot_ws/install/micro_ros_agent"
  "/home/vitalii/robot_ws/build/micro_ros_agent/agent/tmp"
  "/home/vitalii/robot_ws/build/micro_ros_agent/agent/src/xrceagent-stamp"
  "/home/vitalii/robot_ws/build/micro_ros_agent/agent/src"
  "/home/vitalii/robot_ws/build/micro_ros_agent/agent/src/xrceagent-stamp"
)

set(configSubDirs )
foreach(subDir IN LISTS configSubDirs)
    file(MAKE_DIRECTORY "/home/vitalii/robot_ws/build/micro_ros_agent/agent/src/xrceagent-stamp/${subDir}")
endforeach()
if(cfgdir)
  file(MAKE_DIRECTORY "/home/vitalii/robot_ws/build/micro_ros_agent/agent/src/xrceagent-stamp${cfgdir}") # cfgdir has leading slash
endif()
