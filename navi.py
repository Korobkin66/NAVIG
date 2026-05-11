
SQUARE_SIZE = 4
CHECKER_UP = False
CHECKER_DOWN = False
CHECKER_LIFT = False
CHECKER_RIGHT = False

city_map_list = [
    [1, 1, 0, 0, 1],
    [1, 1, 0, 0, 1],
    [1, 1, 1, 1, 1],
    [0, 0, 0, 0, 1],
    [0, 0, 0, 0, 1]
]

courier_location = (0, 0)  
orders_location = [(4, 0), (0, 2), (4, 3)]  # координаты для доставки трех товаров


def direction_check(n, city_map_list):
    if n[0] == 5 or n[0] < 0:
        # print(direction_check, 'left and up', False)
        return False
    # print(direction_check, True)

    if n[1] < 0 or n[1] == 5:
        # print(direction_check, 'right and down', False)
        return False
    # print(direction_check, True)

    if city_map_list[n[0]][n[1]] == 0:
        return False
    return True


def four_step_check (step, city_map_list):
    cross = [(step[0]+1, step[1]), (step[0]-1, step[1]), (step[0], step[1]+1), (step[0], step[1]-1)]
    step_movement_recorder = []
    for i in cross:
        # print(i)
        if direction_check(i, city_map_list):
           step_movement_recorder.append(i)
           print(i)
    return step_movement_recorder


def step_by_step(step, circle_step, step1, step2, step_list, point):

    courier_path_variants = [courier_location]

    slovarik = {courier_location:None}
    {(0,0):(0,1),
    (0,1):(0,2),
    (0,2):(1,2)}

    while courier_path_variants:
        target = courier_path_variants.pop(0)
        if point == target:
            break
        for i in four_step_check(target, city_map_list):
            courier_path_variants.append(i)
            slovarik[i] = target

    goal = point

    while goal is not None:
        print(goal)
        goal = slovarik.get(goal)

    return step, circle_step, step1, step2, step_list


def go_go_gadget():
    global courier_location

    step = list(courier_location)  # [::-1]
    for point in orders_location:
        circle_step = 0
        step1 = ''
        step2 = ''
        step_list = []

        step_2, circle_step, step1, step2, step_list = step_by_step(step, circle_step, step1, step2, step_list, point)
        step = step_2

        print('end')
        
        courier_location = tuple(step)

go_go_gadget()