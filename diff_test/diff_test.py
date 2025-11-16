

from functions.prod_functions import *

SAVE_TO_FILE = False

generation_params = dict(
    tube_len=300,
    i_diam=80, # 60+
    o_diam=105, # 300-
    fabric_thickness=0.6, # 0.6 (новое значение 0.425)
    punch_step_r=1, # 1
    needle_step=8, # 8
    volumetric_density=15,
    punch_head_len=264, # 264
    punch_depth=16, # 12+
    punch_offset=10,
    shoe_depth=5,
    idling_speed=5000, # 3000-5000
    move_speed=1000, # 1500
    rotate_speed=1500, # 1000
    random_border=0,
    needle_num=3,
    needle_step_r=8
)



def simple_array_compare(arr1, arr2, filename="differences.txt"):
    """
    Упрощенное сравнение массивов с сохранением в файл
    Возвращает список различий или None если различий нет
    """

    # Фильтруем только G01 и M строки
    filtered1 = [line for line in arr1 if str(line).strip().startswith(('G01', 'M'))]
    filtered2 = [line for line in arr2 if str(line).strip().startswith(('G01', 'M'))]

    differences = []
    consecutive_count = 0

    for i in range(min(len(filtered1), len(filtered2))):
        if filtered1[i] != filtered2[i]:
            consecutive_count += 1
            if consecutive_count <= 5:
                differences.append(f"Позиция {i+1}:\n {filtered1[i]} ≠\n {filtered2[i]}")
        else:
            consecutive_count = 0

    # Сохраняем в файл
    with open(filename, 'w', encoding='utf-8') as f:
        if differences:
            f.write(f"Найдено различий: {len(differences)}\n\n")
            f.write("\n".join(differences))
        else:
            f.write("Различий не найдено")

    return differences if differences else None


if __name__ == '__main__':


    try:
        print("1st generation begins. Please wait...")
        gcode_commands_1=triangle_punch_radial_spiral_universal_cli(generation_params)

        if SAVE_TO_FILE:
            file='gc_1.txt'
            print(f"Save to {file}")
            write_in_file_by_lines(gcode_commands_1, file)
        else:
            print('No save to file')

        print("1st generation finished!")
    except:
        raise SyntaxError

    try:
        print("2nd generation begins. Please wait...")
        gcode_commands_2 = triangle_punch_radial_spiral_3_needle_full_random_upd(generation_params)

        if SAVE_TO_FILE:
            file = 'gc_2.txt'
            print(f"Save to {file}")
            write_in_file_by_lines(gcode_commands_2, file)
        else:
            print('No save to file')

        print("2st generation finished!")
    except:
        raise SyntaxError

    diffs = simple_array_compare(gcode_commands_1, gcode_commands_2)

    if diffs:
        print("Найдены различия:")
    else:
        print("Различий нет")
