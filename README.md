# Mining Water Pump Controller

## 1. Project Overview

This project is a Python-based simulation of an automated water pump controller for a fictional mining operation.
The system monitors the water level in a storage tank from the main water pump and determines whether a pump should start, stop, or maintain its previous operating state.
The project demonstrates fundamental programming concepts used in industrial automation.

## 2. Project Objectives

- Simulate water-level monitoring.
- Apply Python variables and data types.
- Use conditional statements to make control decisions.
- Implement basic hysteresis logic.
- Test the controller under different operating conditions.

## 3. Technologies Used

- Python
- Visual Studio Code
- GitHub

## 4. Control Requirements

| Condition | Controller response |
|---|---|
| Water level below 25% | Start pump |
| Water level at or above 85% | Stop pump |
| Water level between 25% and below 85% | Maintain previous state |

Initial pump state: OFF.

## 5. Control Logic

The program receives a water-level reading from the user and evaluates it against the specified thresholds.

Hysteresis is implemented using separate start and stop thresholds. This prevents the controller from changing its operating state unnecessarily when the water level is between the thresholds.

## 6. Testing and Results

| Test | Water level | Previous state | Expected result |
|---|---:|---|---|
| A | 20% | OFF | ON |
| B | 60% | OFF | OFF |
| C | 60% | ON | ON |
| D | 90% | ON | OFF |

All four tests were completed successfully.

## 7. Skills Developed

- Python variables and data types
- User input and output
- Arithmetic and comparison operators
- Conditional statements
- Basic industrial control logic
- Testing and troubleshooting

## 8. Future Improvements

- Add validation for incorrect water-level inputs.
- Allow the previous pump state to be entered.
- Simulate continuous water-level monitoring.
- Add fault and alarm conditions.
- Explore integration with SQL maintenance records.
- Later investigate PLC-based implementation.

## 9. Important Engineering Note

This is an educational software simulation. It is for skill and experience development. It is therefore not a safety-rated control system and must not be used to operate actual industrial equipment.

## 10. Project Status

Completed: Initial Python controller and basic test cases.

Future development: Input validation, improved state handling and further automation features.
