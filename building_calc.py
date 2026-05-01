import math

def calculate_bio_tower(floors, base_radius):
    """
    Расчет параметров вертикальной экосистемы.
    """
    tower_data = []
    total_green_area = 0
    
    print(f"{'Floor':<6} | {'Radius (m)':<12} | {'Green Zone (m2)':<15}")
    print("-" * 40)
    
    for floor in range(1, floors + 1):
        # Имитация формы кроны: расширение к середине, сужение к верху
        relative_height = floor / floors
        # Коэффициент формы (синусоида)
        shape_factor = 1 + 0.5 * math.sin(relative_height * math.pi)
        current_radius = base_radius * shape_factor
        
        floor_area = math.pi * (current_radius**2)
        # 40% площади каждого этажа отведено под гидропонику и сады
        green_area = floor_area * 0.4
        total_green_area += green_area
        
        if floor % 10 == 0 or floor == 1:
            print(f"{floor:<6} | {current_radius:<12.2f} | {green_area:<15.2f}")
            
    return total_green_area

# Проектируем башню на 50 этажей
print("\n--- Vertical Ark Construction Plan ---")
total_green = calculate_bio_tower(50, 15)
print("-" * 40)
print(f"Total Area for Agriculture: {total_green:,.2f} m2")
print(f"Estimated Bean Yield: {int(total_green * 0.8)} kg per harvest")
