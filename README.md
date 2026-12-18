
# Mining Water Pump Controller

## Project Overview
A Python-based simulation of an automated mining water pump controller designed for a fictional mining operation, Ubuntu Platinum Mine.

The system monitors water levels and automatically determines whether a pump should start or stop using conditional logic and hysteresis.

## Project Objectives
- Simulate automated water pump control.
- Apply Python programming to an industrial engineering problem.
- Implement hysteresis to prevent unnecessary pump switching.
- Validate operator inputs.
- Handle invalid numerical inputs using exception handling.

## Technologies Used
- Python
- Visual Studio Code
- GitHub

## System Specifications

| Parameter | Value |
|---|---|
| Mine | Ubuntu Platinum Mine |
| Water level range | 0–100% |
| Pump start threshold | Below 25% |
| Pump stop threshold | At or above 85% |
| Initial pump state | Entered by operator |

## Control Logic

The controller operates using the following conditions:

1. If water level is below 25%, the pump switches ON.
2. If water level is at or above 85%, the pump switches OFF.
3. If water level is between 25% and 85%, the previous pump state is maintained.

This behaviour is known as hysteresis.

## Input Validation and Error Handling

Version 2.0 introduces:
- Numeric validation for water-level readings.
- Water-level range validation (0–100%).
- Previous pump-state validation (ON/OFF).
- Error handling using try and except ValueError.
- Prevention of control decisions when inputs are invalid.

## Testing

| Test | Water Level | Previous State | Expected Result |
|---|---:|---|---|
| A | 20% | OFF | ON |
| B | 60% | OFF | OFF |
| C | 60% | ON | ON |
| D | 90% | ON | OFF |
| E | 120% | OFF | Rejected |
| F | abc | OFF | Rejected |
| G | 60% | RUNNING | Rejected |

## Skills Developed
- Python variables and data types
- User input and type conversion
- Conditional statements
- Comparison and logical operators
- Hysteresis control
- Boolean validation
- Exception handling
- Software testing and debugging

## Future Improvements
- Continuous monitoring using Python loops.
- SQL database integration for recording water-level readings.
- Pump runtime tracking.
- Simulated sensor readings.
- PLC and SCADA integration concepts.

## Disclaimer
This project is an educational software simulation. It is for skill and experience development. It is therefore not a safety-rated industrial control system and must not be used to operate real mining equipment.

## 10. Project Status

Completed: Initial Python controller and basic test cases.

Future development: Input validation, improved state handling and further automation features.
