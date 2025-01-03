cmake_minimum_required(VERSION 3.10)
project(my_subtest)

set(CMAKE_CXX_STANDARD 14)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

find_package(GTest REQUIRED)
include_directories(${GTEST_INCLUDE_DIRS})

file(GLOB SUBTEST_SOURCES "*.cpp")
add_executable(tests ${SUBTEST_SOURCES})
target_link_libraries(tests ${GTEST_LIBRARIES} pthread)

