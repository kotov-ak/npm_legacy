
from functions.prod_functions import *


file_path = '../gcode/g_code_random.txt'


punch_params_dict = dict(
    tube_len=300,
    i_diam=80, # 60+
    o_diam=100, # 300-
    fabric_thickness=0.5, # 0.6 (новое значение 0.425)
    punch_step_r=1, # 1
    needle_step=8, # 8
    volumetric_density=25,
    punch_head_len=264, # 264
    punch_depth=15, # 12+
    punch_offset=10,
    shoe_depth=5,
    idling_speed=5000, # 3000-5000
    move_speed=1000, # 1500
    rotate_speed=2000, # 1000
    random_border=0.0,
    needle_num=3,
    needle_step_r=8
)

if __name__ == '__main__':
    """
    Записать в файл и вывод информации о программе 
    """
    try:
        print("Generation begins. Please wait...")
        write_in_file_by_lines(triangle_punch_radial_spiral_universal_cli(punch_params_dict), file_path)
        print("Generation finished!")
    except:
        raise SyntaxError
