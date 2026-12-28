load("@rules_cc//cc:defs.bzl", "cc_library")

package(default_visibility = ["//visibility:public"])

CANBUS_COPTS = ["-DMODULE_NAME=\\\"canbus\\\""]

cc_library(
    name = "%(car_type_lower)s_vehicle_factory",
    srcs = [
        "%(car_type_lower)s_vehicle_factory.cc",
    ],
    hdrs = [
        "%(car_type_lower)s_vehicle_factory.h",
    ],
    alwayslink = True,
    copts = CANBUS_COPTS,
    include_prefix = "modules/canbus/vehicle/%(car_type_lower)s",
    strip_include_prefix = "/src",
    deps = [
        ":%(car_type_lower)s_controller",
        ":%(car_type_lower)s_message_manager",
        "%(api_dep)s:abstract_vehicle_factory",
        "%(api_dep)s:vehicle_factory_core",
        "@core//cyber",
        "@wheelos_common//modules/common/util",
    ],
)

cc_library(
    name = "%(car_type_lower)s_message_manager",
    srcs = [
        "%(car_type_lower)s_message_manager.cc",
    ],
    hdrs = [
        "%(car_type_lower)s_message_manager.h",
    ],
    copts = CANBUS_COPTS,
    include_prefix = "modules/canbus/vehicle/%(car_type_lower)s",
    strip_include_prefix = "/src",
    deps = [
        "//generated/protocol:canbus_%(car_type_lower)s_protocol",
        "@hardware.canbus//can_comm:message_manager_base",
        "@hardware.canbus//common:canbus_common",
        "@wheelos_msgs//wheelos_msgs/chassis_msgs:chassis_detail_cc_proto",
    ],
)

cc_library(
    name = "%(car_type_lower)s_controller",
    srcs = [
        "%(car_type_lower)s_controller.cc",
    ],
    hdrs = [
        "%(car_type_lower)s_controller.h",
    ],
    copts = CANBUS_COPTS,
    include_prefix = "modules/canbus/vehicle/%(car_type_lower)s",
    strip_include_prefix = "/src",
    deps = [
        ":%(car_type_lower)s_message_manager",
        "//generated/proto:%(car_type_lower)s_cc_proto",
        "//generated/protocol:canbus_%(car_type_lower)s_protocol",
        "%(api_dep)s:canbus_conf_cc_proto",
        "%(api_dep)s:chassis_extension_tools",
        "%(api_dep)s:vehicle_controller_base",
        "%(api_dep)s:vehicle_parameter_cc_proto",
        "@core//cyber",
        "@hardware.canbus//can_comm:can_sender",
        "@hardware.canbus//can_comm:message_manager_base",
        "@hardware.canbus//common:canbus_common",
        "@wheelos_msgs//wheelos_msgs/basic_msgs:error_code_cc_proto",
        "@wheelos_msgs//wheelos_msgs/basic_msgs:vehicle_signal_cc_proto",
        "@wheelos_msgs//wheelos_msgs/chassis_msgs:chassis_cc_proto",
        "@wheelos_msgs//wheelos_msgs/chassis_msgs:chassis_detail_cc_proto",
        "@wheelos_msgs//wheelos_msgs/control_msgs:control_cmd_cc_proto",
    ],
)
