load("@rules_cc//cc:defs.bzl", "cc_library")

package(default_visibility = ["//visibility:public"])

CANBUS_COPTS = ["-DMODULE_NAME=\\\"canbus\\\""]

cc_library(
    name = "canbus_%(car_type)s_protocol",
    srcs = glob([
        "*.cc",
    ]),
    hdrs = glob([
        "*.h",
    ]),
    copts = CANBUS_COPTS,
    include_prefix = "modules/canbus/vehicle/%(car_type)s/protocol",
    strip_include_prefix = "/generated/protocol",
    deps = [
        "//generated/proto:%(car_type)s_cc_proto",
        "%(api_dep)s:chassis_extension_tools",
        "@hardware.canbus//can_comm:message_manager_base",
        "@hardware.canbus//common:canbus_common",
        "@wheelos_msgs//wheelos_msgs/chassis_msgs:chassis_detail_cc_proto",
    ],
)
