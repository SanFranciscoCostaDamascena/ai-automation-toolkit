"""Try the refinement batch: autonomy, phrases and adapter simulation."""

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))

from automation_toolkit import (
    autonomous_by_exception_decision,
    essential_phrase_pack,
    hero_refinement_plan,
    one_button_start,
    run_simulated_adapter,
)


print(one_button_start(
    "GLOBAL", "home", responsible_on_call=True,
    language="Portuguese", country="Brazil"))
print(autonomous_by_exception_decision())
print(autonomous_by_exception_decision(status="transient_error"))
print(autonomous_by_exception_decision(risk="HIGH", reversible=False))
print(essential_phrase_pack("pt"))
print(run_simulated_adapter("ros2", ["read_status", "move_robot"]))
print(hero_refinement_plan())
