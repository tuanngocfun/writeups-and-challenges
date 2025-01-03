cmake_minimum_required(VERSION 3.10)
project(my_subtest)

set(CMAKE_CXX_STANDARD 14)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

# Add GTest search path
set(GTEST_ROOT /usr/local/lib)

find_package(GTest REQUIRED)
include_directories(${GTEST_INCLUDE_DIRS})

file(GLOB SUBTEST_SOURCES "*.cpp")
add_executable(tests ${SUBTEST_SOURCES})
target_link_libraries(tests GTest::GTest GTest::Main pthread)
