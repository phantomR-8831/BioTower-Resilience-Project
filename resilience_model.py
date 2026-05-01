import numpy as np

def simulate_radiation_effects(dose_r):
    """
    Моделирование выживаемости и мутагенеза Phaseolus vulgaris.
    Dose_r: доза в Рентгенах.
    """
    # Конвертация в Грей (для научных расчетов)
    dose_gy = dose_r / 100
    
    # Коэффициенты радиочувствительности для бобовых
    alpha = 0.025  # Линейный компонент (повреждение ДНК)
    beta = 0.0002  # Квадратичный компонент (сложные разрывы)
    
    # Формула выживаемости (Linear-Quadratic Model)
    survival = np.exp(-(alpha * dose_gy + beta * (dose_gy**2)))
    
    # Определение вероятности полезной мутации (M2 поколение)
    # Максимальный шанс мутаций обычно при выживаемости 30-50% (LD50)
    mutation_potential = (1 - survival) * survival * 4 
    
    return {
        "survival_rate": round(survival * 100, 2),
        "mutation_index": round(mutation_potential, 4),
        "status": "Resilient" if survival > 0.4 else "Critical Stress"
    }

# Тест для твоих 5600 Рентген
my_experiment = simulate_radiation_effects(5600)
print(f"--- Phaseolus Radiation Test (5600 R) ---")
print(f"Survival: {my_experiment['survival_rate']}%")
print(f"Mutation Potential: {my_experiment['mutation_index']}")
print(f"Outcome: {my_experiment['status']}")
