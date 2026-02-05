#!/usr/bin/env python3
"""
Assembly Line Python Mock - Minimal Demo

This demo implements the full workflow in a tiny, readable example:
- Tag database (GVL-style shared variables)
- Deterministic PLC scan cycle
- Explicit station state machine (SFC-like)
- Simple simulator that converts actuator outputs to sensor inputs

Run:
    python examples/assembly_line_demo.py
"""

from dataclasses import dataclass
from enum import Enum, auto


class StationState(Enum):
    IDLE = auto()
    READY = auto()
    TRANSFER = auto()
    PROCESSING = auto()
    EJECT = auto()


@dataclass
class Tags:
    """Shared tag database (GVL emulation)."""

    # HMI inputs
    hmi_start: bool = False
    hmi_stop: bool = False

    # Worker input
    worker_load_button: bool = False

    # Sensors
    sensor_queue: bool = False
    sensor_station: bool = False
    sensor_done: bool = False

    # Actuators
    motor_conveyor: bool = False
    actuator_clamp: bool = False

    # Indicators
    lamp_running: bool = False


class TonTimer:
    """Simple TON (on-delay) timer."""

    def __init__(self, preset_s: float) -> None:
        self.preset_s = preset_s
        self.elapsed_s = 0.0
        self.done = False

    def update(self, condition: bool, dt_s: float) -> None:
        if condition:
            self.elapsed_s += dt_s
            self.done = self.elapsed_s >= self.preset_s
        else:
            self.elapsed_s = 0.0
            self.done = False


class MockPlc:
    """Deterministic PLC scan-cycle controller."""

    def __init__(self) -> None:
        self.state = StationState.IDLE
        self.process_timer = TonTimer(preset_s=3.0)

    def scan(self, tags: Tags, dt_s: float) -> None:
        """One PLC scan: read inputs -> run logic -> write outputs."""

        # Global stop is dominant.
        if tags.hmi_stop:
            self.state = StationState.IDLE

        if self.state == StationState.IDLE:
            tags.motor_conveyor = False
            tags.actuator_clamp = False
            tags.lamp_running = False
            self.process_timer.update(False, dt_s)
            if tags.hmi_start:
                self.state = StationState.READY

        elif self.state == StationState.READY:
            tags.lamp_running = True
            tags.motor_conveyor = False
            tags.actuator_clamp = False
            self.process_timer.update(False, dt_s)
            if tags.sensor_queue:
                self.state = StationState.TRANSFER

        elif self.state == StationState.TRANSFER:
            tags.lamp_running = True
            tags.motor_conveyor = True
            tags.actuator_clamp = False
            self.process_timer.update(False, dt_s)
            if tags.sensor_station:
                self.state = StationState.PROCESSING

        elif self.state == StationState.PROCESSING:
            tags.lamp_running = True
            tags.motor_conveyor = False
            tags.actuator_clamp = True
            self.process_timer.update(True, dt_s)
            if self.process_timer.done:
                self.state = StationState.EJECT

        elif self.state == StationState.EJECT:
            tags.lamp_running = True
            tags.motor_conveyor = True
            tags.actuator_clamp = False
            self.process_timer.update(False, dt_s)
            if tags.sensor_done:
                self.state = StationState.READY


class SimpleAssemblyLineSim:
    """Physical layer: updates sensors based on actuator commands."""

    def __init__(self) -> None:
        self.pallet_state = "none"
        self.travel_timer_s = 0.0
        self.done_timer_s = 0.0
        self.prev_worker_button = False
        self.travel_time_to_station_s = 2.0
        self.travel_time_to_done_s = 2.0

    def update_sensors(self, tags: Tags) -> None:
        tags.sensor_queue = self.pallet_state == "queue"
        tags.sensor_station = self.pallet_state == "station"
        tags.sensor_done = self.pallet_state == "done"

    def step(self, tags: Tags, dt_s: float) -> None:
        # Worker places a pallet at the queue with a button press.
        if tags.worker_load_button and not self.prev_worker_button:
            if self.pallet_state == "none":
                self.pallet_state = "queue"
        self.prev_worker_button = tags.worker_load_button

        # Move pallet from queue to station when conveyor runs.
        if tags.motor_conveyor and self.pallet_state == "queue":
            self.travel_timer_s += dt_s
            if self.travel_timer_s >= self.travel_time_to_station_s:
                self.pallet_state = "station"
                self.travel_timer_s = 0.0

        # Move pallet from station to done when clamp is released.
        if tags.motor_conveyor and not tags.actuator_clamp and self.pallet_state == "station":
            self.pallet_state = "moving_to_done"
            self.travel_timer_s = 0.0

        if tags.motor_conveyor and self.pallet_state == "moving_to_done":
            self.travel_timer_s += dt_s
            if self.travel_timer_s >= self.travel_time_to_done_s:
                self.pallet_state = "done"
                self.travel_timer_s = 0.0

        # Clear pallet after a short dwell at the done sensor.
        if self.pallet_state == "done":
            self.done_timer_s += dt_s
            if self.done_timer_s >= 1.0:
                self.pallet_state = "none"
                self.done_timer_s = 0.0


def is_pulse(time_s: float, start_s: float, duration_s: float) -> bool:
    return start_s <= time_s < (start_s + duration_s)


def main() -> None:
    tags = Tags()
    plc = MockPlc()
    sim = SimpleAssemblyLineSim()

    dt_s = 0.1
    total_time_s = 20.0

    print("=" * 70)
    print("Assembly Line Python Mock - Minimal Demo")
    print("=" * 70)

    time_s = 0.0
    step = 0

    while time_s <= total_time_s:
        # ------------------------------------------------------------------
        # 1) Provide HMI and worker inputs (simulated buttons).
        # ------------------------------------------------------------------
        tags.hmi_start = time_s >= 0.5
        tags.hmi_stop = False
        tags.worker_load_button = (
            is_pulse(time_s, 2.0, 0.2) or
            is_pulse(time_s, 10.0, 0.2)
        )

        # ------------------------------------------------------------------
        # 2) Update sensors from the physical simulation.
        # ------------------------------------------------------------------
        sim.update_sensors(tags)

        # ------------------------------------------------------------------
        # 3) Run one PLC scan (logic).
        # ------------------------------------------------------------------
        plc.scan(tags, dt_s)

        # ------------------------------------------------------------------
        # 4) Advance the physical simulation based on outputs.
        # ------------------------------------------------------------------
        sim.step(tags, dt_s)

        # Minimal logging every 1.0 second.
        if step % int(1.0 / dt_s) == 0:
            print(
                f"t={time_s:4.1f}s | "
                f"state={plc.state.name:10} | "
                f"queue={int(tags.sensor_queue)} "
                f"station={int(tags.sensor_station)} "
                f"done={int(tags.sensor_done)} | "
                f"motor={int(tags.motor_conveyor)} "
                f"clamp={int(tags.actuator_clamp)}"
            )

        time_s += dt_s
        step += 1

    print("=" * 70)
    print("Demo complete. Use this file as a template for your own system.")


if __name__ == "__main__":
    main()
