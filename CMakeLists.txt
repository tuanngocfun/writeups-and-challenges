cmake_minimum_required(VERSION 3.10)
project(cpp_tests)

set(CMAKE_CXX_STANDARD 14)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

find_package(GTest REQUIRED)
include_directories(${GTEST_INCLUDE_DIRS})

file(GLOB CPP_SOURCES "*.cpp")
add_executable(tests ${CPP_SOURCES})
target_link_libraries(tests ${GTEST_LIBRARIES} pthread)
