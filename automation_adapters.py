"""Safe in-memory adapter simulators.

These classes model the boundary an optional real adapter must respect.
They make no network calls, move no robot, unlock no door and spend no
money. A real Home Assistant, MQTT, ROS 2 or business-system adapter
must live outside the zero-dependency core, use the owner's explicit
permissions, and leave physical control to certified systems.
"""

from __future__ import annotations

from dataclasses import dataclass, field


_ADAPTERS = {
    "home_assistant": {
        "purpose": "smart-home routines through the owner's local hub",
        "safe_actions": ["read_sensor", "plan_scene", "notify_owner"],
        "approval_actions": ["unlock_door", "open_gate", "change_alarm"],
    },
    "mqtt": {
        "purpose": "local device messages with topic allowlists",
        "safe_actions": ["read_status", "publish_test_message"],
        "approval_actions": ["publish_command", "change_firmware"],
    },
    "ros2": {
        "purpose": "robot planning and status through certified motion layers",
        "safe_actions": ["read_status", "plan_route", "request_safe_stop"],
        "approval_actions": ["move_robot", "change_speed_limit"],
    },
    "store_system": {
        "purpose": "store stock, queue and attendant support",
        "safe_actions": ["read_stock", "plan_queue", "draft_customer_reply"],
        "approval_actions": ["charge_customer", "refund", "send_message"],
    },
    "business_system": {
        "purpose": "company workflow planning and exception routing",
        "safe_actions": ["read_status", "draft_report", "plan_schedule"],
        "approval_actions": ["pay_invoice", "delete_record", "send_contract"],
    },
}

_ALWAYS_BLOCKED = {
    "weaponize", "attack", "spy_without_consent", "bypass_security",
    "disable_safety", "move_without_certified_layer",
}


def simulator_adapter_plan(kind: str) -> dict:
    """Describe one optional adapter boundary and its simulator."""
    key = str(kind or "").strip().lower()
    if key not in _ADAPTERS:
        return {
            "ok": False,
            "escalate": True,
            "kind": kind,
            "supported": sorted(_ADAPTERS),
            "reason": "unknown adapter; design and review it before use",
        }
    spec = _ADAPTERS[key]
    return {
        "ok": True,
        "escalate": False,
        "kind": key,
        "purpose": spec["purpose"],
        "simulator_first": True,
        "network_in_core": False,
        "safe_actions": list(spec["safe_actions"]),
        "approval_actions": list(spec["approval_actions"]),
        "always_blocked": sorted(_ALWAYS_BLOCKED),
        "rules": [
            "simulate before connecting anything real",
            "allowlist devices, topics and actions",
            "dangerous switches off by default",
            "audit every request, decision and result",
            "unknown outcome blocks automatic repetition",
            "certified systems and qualified people command physical movement",
        ],
    }


@dataclass
class AdapterSimulator:
    """A deterministic simulator for adapter actions."""

    kind: str
    approved_actions: set[str] = field(default_factory=set)
    audit_log: list[dict] = field(default_factory=list)

    def __post_init__(self) -> None:
        self.kind = str(self.kind or "").strip().lower()
        if self.kind not in _ADAPTERS:
            raise ValueError(f"unknown adapter: {self.kind}")
        self.approved_actions = set(self.approved_actions or set())

    def run(self, action: str, payload: dict | None = None) -> dict:
        action = str(action or "").strip().lower()
        spec = _ADAPTERS[self.kind]
        if action in _ALWAYS_BLOCKED:
            result = {"status": "blocked", "reason": "always_blocked"}
        elif action in spec["safe_actions"]:
            result = {"status": "simulated", "reason": "safe_action"}
        elif action in spec["approval_actions"]:
            if action in self.approved_actions:
                result = {"status": "simulated_after_approval",
                          "reason": "owner_approved_in_simulator"}
            else:
                result = {"status": "needs_approval",
                          "reason": "approval_action_not_enabled"}
        else:
            result = {"status": "blocked", "reason": "action_not_allowlisted"}
        entry = {
            "adapter": self.kind,
            "action": action,
            "payload_keys": sorted((payload or {}).keys()),
            **result,
            "real_effect": False,
        }
        self.audit_log.append(entry)
        return dict(entry)


def run_simulated_adapter(kind: str, actions: list[str],
                          approved_actions: list[str] | None = None) -> dict:
    """Run a list of actions in a simulator and return the audit trail."""
    simulator = AdapterSimulator(kind, set(approved_actions or []))
    results = [simulator.run(action) for action in actions]
    return {
        "ok": all(item["status"] != "blocked" for item in results),
        "escalate": any(item["status"] in ("blocked", "needs_approval")
                        for item in results),
        "kind": simulator.kind,
        "results": results,
        "audit_log": list(simulator.audit_log),
        "real_effect": False,
        "rule": "simulation proves the boundary, not real-world safety",
    }
