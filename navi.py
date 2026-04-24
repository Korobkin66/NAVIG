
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

courier_location = (1, 1)  # стартовая позиция курьера (y, x)
orders_location = [(4, 0), (0, 2), (4, 3)]  # координаты для доставки трех товаров


def up_check(n, m):  # up_check(step[1], city_map_list[step[0]+1][step[1]]):
    if n == 0:
        global CHECKER_UP
        CHECKER_UP = True
        print(up_check, False)
        return False
    if m == 0 or n == -1:
        print(up_check, False)
        return False
    print(up_check, True)
    return True


def down_check(n, m):
    if n == SQUARE_SIZE:
        global CHECKER_DOWN
        CHECKER_DOWN = True
        print(down_check, False)
        return False
    if m == 0 or n == 5:
        print(down_check, False)
        return False
    print(down_check, True)
    return True


def left_check(n, m):
    if n == 0:
        global CHECKER_LEFT
        CHECKER_LEFT = True
        print(left_check, False)
        return False
    if m == 0 or n == -1:
        print(left_check, False)
        return False
    print(left_check, True)
    return True


def right_check(n, m):
    if n == SQUARE_SIZE:
        global CHECKER_RIGHT
        CHECKER_RIGHT = True
        print(right_check, False)
        return False
    if m == 0 or n == 5:
        print(right_check, False)
        return False
    print(right_check, True)
    return True


def check_circle(step, step1, where):
    if step == list(courier_location) and step1 == where:
        print(check_circle, True)
        return True
    print(check_circle, False)
    return False


def step_by_step(step, circle_step, step1, step2, step_list, step_movement_recorder):
    # step = list(courier_location)
    # cml = city_map_list[step[0]][step[1]]
    if step == list(courier_location):
        if step not in step_movement_recorder:
            circle_step = 1

        else:
            d = {'right': 'left', 'down': 'up', 'left': 'right', 'up': 'down'}
            if len(step_list) > 0:
                step1 = d[step_list[0]]
            if len(step_list) > 1:
                step2 = d[step_list[1]]
    step_movement_recorder.append(step)
    # if (step[0] < orders_location[0][0] and
    #         right_check(step[0], city_map_list[step[1]][step[0]+1])) or check_circle(step, step1, 'right'):
    if (right_check(step[0], city_map_list[step[1]][step[0]+1]) and
            (check_circle(step, step1, 'right') or
                step[0] < orders_location[0][0])):
    # if step[0] < orders_location[0][0] and right_check(step[0], city_map_list[step[1]][step[0]+1]):
        step[0] += 1
        if circle_step == 1:
            step_list.append('rigth')
        print(step, 'right_check')
        step_movement_recorder.append(step)
    elif left_check(step[0], city_map_list[step[1]][step[0]-1]):
        # or check_circle(step, step1, 'left'):
        step[0] -= 1
        if circle_step == 1:
            step_list.append('left')
        print(step, 'left_check')
        step_movement_recorder.append(step)
    # if step[1] > orders_location[0][1] and up_check(step[1], city_map_list[step[1]-1][step[0]]) or check_circle(step, step2, 'up'): 
    if (up_check(step[1], city_map_list[step[1]-1][step[0]]) and
            (check_circle(step, step2, 'up') or
                step[1] > orders_location[0][1])):
        step[1] -= 1
        if circle_step == 1:
            step_list.append('up')
            circle_step = 0
        print(step, 'up_check')
    elif down_check(step[1], city_map_list[step[1]+1][step[0]]): 
        # or check_circle(step, step2, 'down'):
        step[1] += 1
        if circle_step == 1:
            step_list.append('down')
            circle_step = 0
        print(step, 'down_check')
    return step, circle_step, step1, step2, step_list, step_movement_recorder


def go_go_gadget():
    global courier_location
    # circle_step = 0
    # step1 = ''
    # step2 = ''
    # step_list = []
    # step_movement_recorder = []
    # j = 0
    step = list(courier_location)  # [::-1]
    for point in orders_location:
        circle_step = 0
        step1 = ''
        step2 = ''
        step_list = []
        step_movement_recorder = []
        j = 0
        while step != list(point):  # [::-1]:
            # print(step, orders_location[0])
            if j == 14:
                break
            step_2, circle_step, step1, step2, step_list, step_movement_recorder = step_by_step(step, circle_step, step1, step2, step_list, step_movement_recorder)
            step = step_2
            j += 1
        print('end')
        
        courier_location = tuple(step)

go_go_gadget()