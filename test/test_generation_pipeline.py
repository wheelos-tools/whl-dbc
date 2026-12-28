#!/usr/bin/env python3

# Copyright 2026 The WheelOS Team. All Rights Reserved.

# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at

#     http://www.apache.org/licenses/LICENSE-2.0

# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

# Created Date: 2026-02-27
# Author: daohu527

import os
import tempfile
import unittest

import yaml

from adbctool.gen_proto_file import gen_proto_file
from adbctool.gen_protocols import gen_protocols
from adbctool.gen_vehicle_controller_and_manager import (
    gen_bzlmod_repo_files,
    gen_vehicle_controller_and_manager,
)


def _sample_protocol_config():
    return {
        "car_type": "testcar",
        "can_interface": "socketcan",
        "protocols": {
            "100": {
                "id": "100",
                "name": "steer_cmd_100",
                "sender": "ADAS",
                "protocol_type": "control",
                "vars": [
                    {
                        "name": "STEER_EN",
                        "bit": 0,
                        "len": 1,
                        "order": "intel",
                        "is_signed_var": False,
                        "offset": 0.0,
                        "precision": 1.0,
                        "physical_range": "[0|1]",
                        "physical_unit": "",
                        "type": "bool",
                    }
                ],
            },
            "101": {
                "id": "101",
                "name": "steer_status_101",
                "sender": "EPS",
                "protocol_type": "report",
                "vars": [
                    {
                        "name": "STEER_ANGLE",
                        "bit": 0,
                        "len": 8,
                        "order": "intel",
                        "is_signed_var": False,
                        "offset": 0.0,
                        "precision": 1.0,
                        "physical_range": "[0|255]",
                        "physical_unit": "deg",
                        "type": "int",
                    }
                ],
            },
        },
    }


class TestGenerationPipeline(unittest.TestCase):

    def test_generate_proto_file_from_config(self):
        with tempfile.TemporaryDirectory() as tmp_dir:
            config_file = os.path.join(tmp_dir, "dbc.yml")
            with open(config_file, "w") as fp:
                yaml.safe_dump(_sample_protocol_config(), fp)

            proto_dir = os.path.join(tmp_dir, "proto")
            gen_proto_file(config_file, proto_dir)

            proto_file = os.path.join(proto_dir, "testcar.proto")
            self.assertTrue(os.path.exists(proto_file))
            with open(proto_file, "r") as fp:
                content = fp.read()

            self.assertIn("message Steer_cmd_100", content)
            self.assertIn("message Steer_status_101", content)
            self.assertIn("// control message", content)
            self.assertIn("// report message", content)

    def test_generate_protocols_and_vehicle_manager_files(self):
        with tempfile.TemporaryDirectory() as tmp_dir:
            config_file = os.path.join(tmp_dir, "dbc.yml")
            with open(config_file, "w") as fp:
                yaml.safe_dump(_sample_protocol_config(), fp)

            protocol_dir = os.path.join(
                tmp_dir, "vehicle", "testcar", "protocol") + "/"
            gen_protocols(config_file, protocol_dir)

            self.assertTrue(os.path.exists(
                os.path.join(protocol_dir, "steer_cmd_100.h")))
            self.assertTrue(os.path.exists(
                os.path.join(protocol_dir, "steer_cmd_100.cc")))
            self.assertTrue(os.path.exists(
                os.path.join(protocol_dir, "steer_status_101.h")))
            self.assertTrue(os.path.exists(os.path.join(
                protocol_dir, "steer_status_101.cc")))
            self.assertTrue(os.path.exists(
                os.path.join(protocol_dir, "BUILD")))

            vehicle_dir = os.path.join(tmp_dir, "vehicle", "testcar") + "/"
            gen_vehicle_controller_and_manager(config_file, vehicle_dir)

            self.assertTrue(os.path.exists(os.path.join(
                vehicle_dir, "testcar_controller.h")))
            self.assertTrue(os.path.exists(os.path.join(
                vehicle_dir, "testcar_controller.cc")))
            self.assertTrue(os.path.exists(os.path.join(
                vehicle_dir, "testcar_message_manager.h")))
            self.assertTrue(os.path.exists(os.path.join(
                vehicle_dir, "testcar_message_manager.cc")))
            self.assertTrue(os.path.exists(os.path.join(
                vehicle_dir, "testcar_vehicle_factory.h")))
            self.assertTrue(os.path.exists(os.path.join(
                vehicle_dir, "testcar_vehicle_factory.cc")))
            self.assertTrue(os.path.exists(os.path.join(vehicle_dir, "BUILD")))

    def test_control_protocol_uses_explicit_cast_and_mask(self):
        config = {
            "car_type": "testcar",
            "can_interface": "socketcan",
            "protocols": {
                "183": {
                    "id": "183",
                    "name": "adcuthrottlectrl_183",
                    "sender": "ADAS",
                    "protocol_type": "control",
                    "vars": [
                        {
                            "name": "THROTTLE_PEDAL_REQ",
                            "bit": 8,
                            "len": 16,
                            "order": "intel",
                            "is_signed_var": False,
                            "offset": 0.0,
                            "precision": 0.1,
                            "physical_range": "[0|100]",
                            "physical_unit": "",
                            "type": "double",
                        },
                        {
                            "name": "GEAR_TARGET",
                            "bit": 0,
                            "len": 4,
                            "order": "intel",
                            "is_signed_var": False,
                            "offset": 0.0,
                            "precision": 1.0,
                            "physical_range": "[0|15]",
                            "physical_unit": "",
                            "type": "enum",
                            "enum": {
                                0: "GEAR_TARGET_PARK",
                                1: "GEAR_TARGET_DRIVE",
                            },
                        },
                    ],
                }
            },
        }

        with tempfile.TemporaryDirectory() as tmp_dir:
            config_file = os.path.join(tmp_dir, "dbc.yml")
            with open(config_file, "w") as fp:
                yaml.safe_dump(config, fp)

            protocol_dir = os.path.join(
                tmp_dir, "vehicle", "testcar", "protocol") + "/"
            gen_protocols(config_file, protocol_dir)

            control_file = os.path.join(
                protocol_dir, "adcuthrottlectrl_183.cc")
            self.assertTrue(os.path.exists(control_file))
            with open(control_file, "r") as fp:
                content = fp.read()

            self.assertIn("int64_t x = static_cast<int64_t>(", content)
            self.assertIn("uint64_t ux = static_cast<uint64_t>(x);", content)
            self.assertIn("ux &= 0xFFFFULL;", content)
            self.assertIn("ux &= 0xFULL;", content)
            self.assertIn("t = static_cast<uint8_t>(ux &", content)

    def test_bzlmod_layout_generates_standalone_module(self):
        with tempfile.TemporaryDirectory() as tmp_dir:
            config_file = os.path.join(tmp_dir, "dbc.yml")
            with open(config_file, "w") as fp:
                yaml.safe_dump(_sample_protocol_config(), fp)

            proto_dir = os.path.join(tmp_dir, "proto")
            protocol_dir = os.path.join(tmp_dir, "protocol")

            gen_proto_file(config_file, proto_dir, layout="bzlmod")
            gen_protocols(config_file, protocol_dir, layout="bzlmod",
                          api_dep="@hardware.vehicle//api")
            gen_vehicle_controller_and_manager(config_file, tmp_dir,
                                               layout="bzlmod",
                                               api_dep="@hardware.vehicle//api")
            gen_bzlmod_repo_files("testcar", tmp_dir,
                                  api_dep="@hardware.vehicle//api")

            with open(os.path.join(tmp_dir, "MODULE.bazel")) as fp:
                module_text = fp.read()
            self.assertIn('name = "hardware.vehicle.testcar"', module_text)
            self.assertIn('bazel_dep(name = "hardware.vehicle"', module_text)

            with open(os.path.join(proto_dir, "BUILD")) as fp:
                proto_build = fp.read()
            self.assertIn('strip_import_prefix = "/proto"', proto_build)

            with open(os.path.join(protocol_dir, "BUILD")) as fp:
                protocol_build = fp.read()
            self.assertIn('"@hardware.vehicle//api:chassis_extension_tools"', protocol_build)
            self.assertIn('strip_include_prefix = "/protocol"', protocol_build)

            with open(os.path.join(tmp_dir, "testcar_vehicle_factory.cc")) as fp:
                factory_cc = fp.read()
            self.assertIn('REGISTER_VEHICLE_FACTORY(TestcarVehicleFactory, "testcar");', factory_cc)
            self.assertTrue(os.path.exists(os.path.join(tmp_dir, "testcar_message_manager.cc")))
            self.assertTrue(os.path.exists(os.path.join(tmp_dir, "testcar_vehicle_factory.h")))

            with open(os.path.join(tmp_dir, "testcar_controller.h")) as fp:
                controller_h = fp.read()
            self.assertIn("wheelos_msgs/basic_msgs/error_code.pb.h", controller_h)
            self.assertNotIn("modules/common_msgs/", controller_h)

            with open(os.path.join(tmp_dir, "BUILD.bazel")) as fp:
                root_build = fp.read()
            self.assertIn("alwayslink = True", root_build)
            self.assertIn('strip_include_prefix = "/"', root_build)
            self.assertIn('"@hardware.vehicle//api:vehicle_controller_base"', root_build)
            self.assertFalse(os.path.exists(os.path.join(tmp_dir, "BUILD")))

    def test_bzlmod_normalizes_root_api_dep_label(self):
        with tempfile.TemporaryDirectory() as tmp_dir:
            config_file = os.path.join(tmp_dir, "dbc.yml")
            with open(config_file, "w") as fp:
                yaml.safe_dump(_sample_protocol_config(), fp)

            protocol_dir = os.path.join(tmp_dir, "protocol")

            gen_protocols(config_file, protocol_dir, layout="bzlmod",
                          api_dep="@hardware.vehicle_api")
            gen_vehicle_controller_and_manager(config_file, tmp_dir,
                                               layout="bzlmod",
                                               api_dep="@hardware.vehicle_api")
            gen_bzlmod_repo_files("testcar", tmp_dir,
                                  api_dep="@hardware.vehicle_api")

            with open(os.path.join(tmp_dir, "MODULE.bazel")) as fp:
                self.assertIn('bazel_dep(name = "hardware.vehicle_api"', fp.read())
            with open(os.path.join(protocol_dir, "BUILD")) as fp:
                self.assertIn('"@hardware.vehicle_api//:chassis_extension_tools"', fp.read())
            with open(os.path.join(tmp_dir, "BUILD.bazel")) as fp:
                self.assertIn('"@hardware.vehicle_api//:vehicle_controller_base"', fp.read())


if __name__ == '__main__':
    unittest.main()
