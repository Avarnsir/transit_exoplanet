# -*- coding: utf-8 -*-
"""
Exoplanet Transit Detection: Kepler-10b
Author: Your Name
"""
import lightkurve as lk
import numpy as np
import matplotlib.pyplot as plt

# ----------------------
# 1. DOWNLOAD KEPLER DATA
# ----------------------
print("Searching for Kepler-10b data...")
search_result = lk.search_lightcurve("Kepler-10", author="Kepler", quarter=3)
lc = search_result.download().remove_nans().normalize()

# Plot raw light curve
lc.plot(title="Kepler-10 Raw Light Curve (Quarter 3)")
plt.show()

# ----------------------
# 2. REMOVE STELLAR NOISE
# ----------------------
print("Removing stellar variability...")
flat_lc = lc.flatten(window_length=401)  # Flatten to remove star's brightness changes
flat_lc.plot(title="Flattened Light Curve")
plt.show()

# ----------------------
# 3. FOLD AT TRANSIT PERIOD
# ----------------------
period = 0.8375  # Known orbital period of Kepler-10b (days)
print(f"Folding light curve at period = {period} days...")
folded_lc = flat_lc.fold(period=period)

# Plot folded light curve
folded_lc.scatter()
plt.title("Folded Light Curve: Transit of Kepler-10b")
plt.xlabel("Phase (Days)")
plt.ylabel("Normalized Brightness")
plt.grid()
plt.show()

# ----------------------
# 4. MEASURE TRANSIT DEPTH
# ----------------------
phase = folded_lc.phase.value  # Time values (in days)
flux = folded_lc.flux.value    # Brightness values

# Identify the transit window (phase ± 0.02 days)
transit_mask = (phase > -0.02) & (phase < 0.02)
transit_depth = 1 - np.min(flux[transit_mask])

print(f"\nResults:")
print(f"- Transit Depth = {transit_depth:.4f} ({transit_depth*100:.2f}% dimming)")
print(f"- Orbital Period = {period} days")

# ----------------------
# 5. ESTIMATE PLANET SIZE
# ----------------------
# Transit depth ≈ (Planet radius / Star radius)²
star_radius = 1.07 * 695_700  # Kepler-10's radius in km (1.07 × Sun)
planet_radius_km = np.sqrt(transit_depth) * star_radius
planet_radius_earth = planet_radius_km / 6371  # Earth radii

print(f"- Estimated Planet Radius = {planet_radius_km:.0f} km ({planet_radius_earth:.2f}× Earth)")

# ----------------------
# 6. SAVE RESULTS TO FILE
# ----------------------
with open("kepler10b_results.txt", "w") as f:
    f.write(f"Transit Depth: {transit_depth:.4f}\n")
    f.write(f"Planet Radius: {planet_radius_km:.0f} km\n")
    f.write(f"Orbital Period: {period} days\n")

print("\nAnalysis complete! Results saved to 'kepler10b_results.txt'.")