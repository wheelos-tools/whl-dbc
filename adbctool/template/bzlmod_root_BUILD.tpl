package(default_visibility = ["//visibility:public"])

alias(
    name = "%(car_type_lower)s_vehicle_factory",
    actual = "//src:%(car_type_lower)s_vehicle_factory",
)

alias(
    name = "%(car_type_lower)s_protocol",
    actual = "//generated/protocol:canbus_%(car_type_lower)s_protocol",
)
