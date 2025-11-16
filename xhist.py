import matplotlib.pyplot as plt
import re
import numpy as np

# Чтение файла
filename = 'g_code_random.txt'
x_values = []
seen = set()

with open(filename, 'r') as file:
    for line in file:
        match = re.search(r'X([-+]?\d*\.\d+|\d+)', line)
        if match:
            x_val = float(match.group(1))
            if x_val not in seen:
                x_values.append(x_val)
                seen.add(x_val)

x_values.sort()

# Заданные диапазоны
ranges = [
    (-1, 9, "Диапазон 1: -1 до 9"),
    (263, 273, "Диапазон 2: 263 до 273"),
    (527, 537, "Диапазон 3: 527 до 537")
]

# Строим отдельные графики
fig, axes = plt.subplots(1, 3, figsize=(18, 5))

for i, (range_start, range_end, title) in enumerate(ranges):
    range_values = [x for x in x_values if range_start <= x <= range_end]

    if range_values:
        axes[i].hist(range_values, bins=90, alpha=0.7, color=f'C{i}', edgecolor='black')
        axes[i].set_xlabel('X')
        axes[i].set_ylabel('Частота')
        axes[i].set_title(f'{title}\n{len(range_values)} значений')
        axes[i].grid(True, alpha=0.3)

        # Добавляем границы
        axes[i].axvline(x=range_start, color='red', linestyle='--')
        axes[i].axvline(x=range_end, color='red', linestyle='--')

        # Статистика на графике
        stats_text = f'Мин: {min(range_values):.3f}\nМакс: {max(range_values):.3f}\nСр: {np.mean(range_values):.3f}'
        axes[i].text(0.05, 0.95, stats_text, transform=axes[i].transAxes,
                     verticalalignment='top', bbox=dict(boxstyle='round', facecolor='white', alpha=0.8))
    else:
        axes[i].text(0.5, 0.5, 'Нет значений', transform=axes[i].transAxes,
                     ha='center', va='center', fontsize=12)
        axes[i].set_title(title)

plt.tight_layout()
plt.show()

# Выводим статистику в консоль
print("СТАТИСТИКА ПО ДИАПАЗОНАМ:")
for range_start, range_end, title in ranges:
    range_values = [x for x in x_values if range_start <= x <= range_end]
    if range_values:
        print(f"\n{title}:")
        print(f"  Количество: {len(range_values)}")
        print(f"  Значения: {[f'{x:.3f}' for x in range_values]}")