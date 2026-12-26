race_laps = 30
normal_pit_loss = 21.0
vsc_pit_loss = 11.0
vsc_laps = {12, 13, 14}

compounds = {
    "Soft": {"base": 81.1, "early_wear": 0.14, "cliff_age": 7, "late_wear": 0.50},
    "Medium": {"base": 82.0, "early_wear": 0.12, "cliff_age": 10, "late_wear": 0.35},
    "Hard": {"base": 82.9, "early_wear": 0.08, "cliff_age": 16, "late_wear": 0.22},
}

def simulate_strategy(stints):
    total_time = 0.0
    current_lap = 1
    for idx, (name, stint_laps) in enumerate(stints):
        if idx > 0:
            total_time += vsc_pit_loss if current_lap in vsc_laps else normal_pit_loss
        c = compounds[name]
        for tyre_age in range(stint_laps):
            wear = c["early_wear"] if tyre_age < c["cliff_age"] else c["late_wear"]
            lap_time = c["base"] + tyre_age * wear
            if current_lap in vsc_laps:
                lap_time *= 1.35
            total_time += lap_time
            current_lap += 1
    return round(total_time, 2)

best_one_stop = (float("inf"), None)
for c1 in compounds:
    for c2 in compounds:
        if c1 == c2:
            continue
        for split in range(5, race_laps - 4):
            t = simulate_strategy([(c1, split), (c2, race_laps - split)])
            if t < best_one_stop[0]:
                best_one_stop = (t, [(c1, split), (c2, race_laps - split)])

best_two_stop = (float("inf"), None)
for c1 in compounds:
    for c2 in compounds:
        for c3 in compounds:
            if len({c1, c2, c3}) < 2:
                continue
            for l1 in range(5, race_laps - 9):
                for l2 in range(5, race_laps - l1 - 4):
                    l3 = race_laps - l1 - l2
                    t = simulate_strategy([(c1, l1), (c2, l2), (c3, l3)])
                    if t < best_two_stop[0]:
                        best_two_stop = (t, [(c1, l1), (c2, l2), (c3, l3)])

print("Best 1-stop (VSC):", best_one_stop)
print("Best 2-stop (VSC):", best_two_stop)

def race_trace(stints):
    cumulative = []
    total_time = 0.0
    current_lap = 1
    for idx, (name, stint_laps) in enumerate(stints):
        if idx > 0:
            total_time += vsc_pit_loss if current_lap in vsc_laps else normal_pit_loss
        c = compounds[name]
        for tyre_age in range(stint_laps):
            wear = c["early_wear"] if tyre_age < c["cliff_age"] else c["late_wear"]
            lap_time = c["base"] + tyre_age * wear
            if current_lap in vsc_laps:
                lap_time *= 1.35
            total_time += lap_time
            cumulative.append(round(total_time, 2))
            current_lap += 1
    return cumulative

one_trace = race_trace(best_one_stop[1])
two_trace = race_trace(best_two_stop[1])

print("\nLap | 2-Stop Gap vs 1-Stop (negative = ahead)")
for lap in [1, 11, 12, 13, 14, 20, 21, 25, 30]:
    gap = two_trace[lap - 1] - one_trace[lap - 1]
    print(f"{lap:3d} | {gap:+6.2f} s")
