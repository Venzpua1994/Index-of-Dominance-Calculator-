85# Enter your species counts here (edit these numbers with your own data)
species_counts = {
    "Species_A": 85,
    "Species_B": 10,
    "Species_C": 5
}

N = sum(species_counts.values())

# 1. Simpson's Index of Dominance: sum((ni / N)^2)
simpson_c = sum((n / N) ** 2 for n in species_counts.values())

# 2. Berger-Parker Index: N_max / N
berger_parker = max(species_counts.values()) / N

# 3. McNaughton's Community Dominance Index (% of top 2 species)
top_two = sorted(species_counts.values(), reverse=True)[:2]
mcnaughton_cdi = (sum(top_two) / N) * 100

print(f"Total Individuals (N): {N}")
print(f"Simpson's Index of Dominance (C): {simpson_c:.4f}")
print(f"Berger-Parker Index (d): {berger_parker:.4f}")
print(f"McNaughton's CDI (%): {mcnaughton_cdi:.2f}%")
