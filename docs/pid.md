# PID Controller Documentation

## Parameters
- `kp`: Proportional gain
- `ki`: Integral gain
- `kd`: Derivative gain
- `output_min` / `output_max`: Actuator saturation limits (default `-100` to `100`)
- `dt`: Sampling timestep in seconds (must be positive)

## Running the Simulation
```bash
python3 firmware/simulation.py
