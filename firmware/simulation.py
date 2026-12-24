from pid import PID

pid = PID(kp=2.0, ki=0.5, kd=0.1, output_min=-100, output_max=100)
setpoint = 50.0
actual = 10.0
dt = 0.1

print("Time | Setpoint | Actual | Output")
for step in range(100):
    t = step * dt
    output = pid.update(setpoint, actual, dt)
    actual += (output - actual) * 0.08
    print(f"{t:.1f}s | {setpoint:8.2f} | {actual:6.2f} | {output:6.2f}")
