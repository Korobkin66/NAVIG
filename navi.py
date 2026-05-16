import pandas as pd

url='https://drive.google.com/uc?id=1-crPzL6qMinByPzsrEHhGn1EJ1MfD3GX'
df = pd.read_csv(url, names=list(range(0, 100, 1)))
city_map_list = df.values.tolist()


SQUARE_SIZE = 4
CHECKER_UP = False
CHECKER_DOWN = False
CHECKER_LIFT = False
CHECKER_RIGHT = False

# city_map_list = [
#     [1, 1, 0, 0, 1],
#     [1, 1, 0, 0, 1],
#     [1, 1, 1, 1, 1],
#     [0, 0, 0, 0, 1],
#     [0, 0, 0, 0, 1]
# ]

courier_location = (10, 10)  
orders_location = [(1, 1), (92, 13), (46, 33)]  # координаты для доставки трех товаров


def direction_check(n, city_map_list):
    if n[0] == len(city_map_list) or n[0] < 0:
        return False
    if n[1] < 0 or n[1] == len(city_map_list):
        return False
    if city_map_list[n[1]][n[0]] == 0:
        return False
    return True


def four_step_check (step, city_map_list):
    cross = [(step[0]+1, step[1]), (step[0]-1, step[1]), (step[0], step[1]+1), (step[0], step[1]-1)]
    step_movement_recorder = []
    for i in cross:
        if direction_check(i, city_map_list):
           step_movement_recorder.append(i)
    return step_movement_recorder


def step_by_step(step, circle_step, step1, step2, step_list, route, point):

    courier_path_variants = [step]

    slovarishe = {step:None}

    while courier_path_variants:
        target = courier_path_variants.pop(0)

        for i in four_step_check(target, city_map_list):
            if i not in slovarishe:
                courier_path_variants.append(i)
                slovarishe[i] = target
        if point == target:
            break

    goal = point
    step = point
    list_to_print = []

    while goal is not None:
        list_to_print.append(goal)
        goal = slovarishe.get(goal)
    route.extend(list_to_print[::-1][1:])

    return step, circle_step, step1, step2, step_list, route


def go_go_gadget():
    global courier_location
    step = courier_location
    route = [step]
    for point in orders_location:
        circle_step = 0
        step1 = ''
        step2 = ''
        step_list = []

        step_2, circle_step, step1, step2, step_list, route = step_by_step(step, circle_step, step1, step2, step_list, route, point)
        step = step_2
        
        courier_location = tuple(step)
    print(route)
    return route

route = go_go_gadget()