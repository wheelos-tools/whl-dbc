module(
    name = "hardware.vehicle.%(car_type_lower)s",
    version = "0.1.0",
)

bazel_dep(name = "googletest", version = "1.17.0.bcr.2", repo_name = "com_google_googletest")
bazel_dep(name = "hardware.canbus", version = "0.1.0")
bazel_dep(name = "%(api_module)s", version = "0.1.0")
bazel_dep(name = "platforms", version = "1.1.0")
bazel_dep(name = "protobuf", version = "36.2", repo_name = "com_google_protobuf")
bazel_dep(name = "rules_cc", version = "0.2.26")
bazel_dep(name = "wheelos_common", version = "0.1.3")
bazel_dep(name = "wheelos_core", version = "1.0.6", repo_name = "core")
bazel_dep(name = "wheelos_msgs", version = "0.1.6")
