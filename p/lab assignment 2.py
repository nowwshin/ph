from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import random
import time
import os


WINDOW_WIDTH = 600
WINDOW_HEIGHT = 600

last_time = time.time()
score = 0
game_state = 'paused'


def get_random_color(min_val=0.0, max_val=1.0):
    return (
        random.uniform(min_val, max_val),
        random.uniform(min_val, max_val),
        random.uniform(min_val, max_val)
    )


current_draw_color = (1.0, 1.0, 1.0)

#  Diamond
diamond_x = random.randint(100, 500)
diamond_y = 500
diamond_size = 16
diamond_speed = 120
diamond_color = get_random_color()

#  Catcher
catcher_x = 250
catcher_y = 60
catcher_width = 60
catcher_height = 12
catcher_color = (1.0, 1.0, 1.0)
catcher_speed = 180

#  Cross , Arrow , Pause
cross_x = 520
cross_y = 530
cross_size = 10
cross_color = (1.0, 0.0, 0.0)

arrow_x = 70
arrow_y = 560
arrow_size = 14
arrow_color = (0.0, 0.0, 1.0)

pause_btn_x = 320
pause_btn_y = 540
pause_btn_size = 12
pause_btn_color = (1.0, 0.65, 0.0)

keys_held_left = False
keys_held_right = False


def draw_pixel(x, y, color=None):

    c = color if color is not None else current_draw_color
    glColor3f(*c)
    glBegin(GL_POINTS)
    glVertex2i(int(x), int(y))
    glEnd()

def get_zone(x1, y1, x2, y2):
    dx = x2 - x1
    dy = y2 - y1
    abs_dx = abs(dx)
    abs_dy = abs(dy)
    h_dominant = abs_dx >= abs_dy

    if h_dominant:
        if dx >= 0 and dy >= 0:
            return 0
        elif dx >= 0 and dy < 0:
            return 7
        elif dx < 0 and dy < 0:
            return 4
        else:
            return 3
    else:
        if dx >= 0 and dy >= 0:
            return 1
        elif dx >= 0 and dy < 0:
            return 6
        elif dx < 0 and dy < 0:
            return 5
        else:
            return 2

def t_forward(x, y, zone):
    if zone == 0:
        return x, y
    elif zone == 1:
        return y, x
    elif zone == 2:
        return y, -x
    elif zone == 3:
        return -x, y
    elif zone == 4:
        return -x, -y
    elif zone == 5:
        return -y, -x
    elif zone == 6:
        return -y, x
    elif zone == 7:
        return x, -y
    else:
        raise ValueError("Invalid zone")

def t_backward(x, y, zone):
    if zone == 0:
        return x, y
    elif zone == 1:
        return y, x
    elif zone == 2:
        return -y, x
    elif zone == 3:
        return -x, y
    elif zone == 4:
        return -x, -y
    elif zone == 5:
        return -y, -x
    elif zone == 6:
        return y, -x
    elif zone == 7:
        return x, -y
    else:
        raise ValueError("Invalid zone")

def draw_line(x1, y1, x2, y2, color=None):

    zone = get_zone(x1, y1, x2, y2)
    x1_, y1_ = t_forward(x1, y1, zone)
    x2_, y2_ = t_forward(x2, y2, zone)

    dx = x2_ - x1_
    dy = y2_ - y1_
    if dx == 0:

        step = 1 if y1_ <= y2_ else -1
        y = y1_
        while True:
            rx, ry = t_backward(x1_, y, zone)
            draw_pixel(rx, ry, color)
            if y == y2_: break
            y += step
        return

    d = 2 * dy - dx
    incE = 2 * dy
    incNE = 2 * (dy - dx)
    x, y = x1_, y1_

    while x <= x2_:
        rx, ry = t_backward(x, y, zone)
        draw_pixel(rx, ry, color)
        if d > 0:
            d += incNE
            y += 1
        else:
            d += incE
        x += 1


def draw_diamond(center_x, center_y, size, color=None):
    top = (center_x, center_y + size)
    right = (center_x + size, center_y)
    bottom = (center_x, center_y - size)
    left = (center_x - size, center_y)
    draw_line(*top, *right, color)
    draw_line(*right, *bottom, color)
    draw_line(*bottom, *left, color)
    draw_line(*left, *top, color)

def draw_catcher(center_x, center_y, w, h, color=None):
    left_top = (center_x - 20 - w // 2, center_y)
    right_top = (center_x + 20 + w // 2, center_y)
    left_bottom = (left_top[0] + 5, center_y - h - 3)
    right_bottom = (right_top[0] - 5, center_y - h - 3)
    draw_line(*left_top, *right_top, color)
    draw_line(*left_top, *left_bottom, color)
    draw_line(*right_top, *right_bottom, color)
    draw_line(*left_bottom, *right_bottom, color)

def draw_arrow(center_x, center_y, size, color=None):
    right = (center_x + size, center_y)
    left = (center_x - size, center_y)
    top = (center_x - size + 12, center_y + 12)
    bottom = (center_x - size + 12, center_y - 12)
    draw_line(*left, *right, color)
    draw_line(*left, *top, color)
    draw_line(*left, *bottom, color)

def draw_pause(center_x, center_y, size, color=None):
    gap = 6
    left_top = (center_x - gap, center_y + size)
    left_bottom = (center_x - gap, center_y - size)
    right_top = (center_x + gap, center_y + size)
    right_bottom = (center_x + gap, center_y - size)
    draw_line(*left_bottom, *left_top, color)
    draw_line(*right_bottom, *right_top, color)

def draw_play(center_x, center_y, size, color=None):
    left_top = (center_x - size // 2, center_y + size)
    left_bottom = (center_x - size // 2, center_y - size)
    right = (center_x + size, center_y)
    draw_line(*left_bottom, *right, color)
    draw_line(*right, *left_top, color)
    draw_line(*left_top, *left_bottom, color)

def draw_cross(center_x, center_y, size, color=None):

    draw_line(center_x - size, center_y - size, center_x + size, center_y + size, color)
    draw_line(center_x - size, center_y + size, center_x + size, center_y - size, color)


def has_collided_vars():

    d_left = diamond_x - diamond_size
    d_right = diamond_x + diamond_size
    d_bottom = diamond_y - diamond_size
    d_top = diamond_y + diamond_size

    c_left = catcher_x - catcher_width // 2
    c_right = catcher_x + catcher_width // 2
    c_bottom = catcher_y - catcher_height - 3
    c_top = catcher_y

    horizontal_overlap = (d_left < c_right) and (d_right > c_left)
    vertical_overlap = (d_bottom < c_top) and (d_top > c_bottom)
    return horizontal_overlap and vertical_overlap

def new_diamond():
    global diamond_x, diamond_y, diamond_speed, diamond_color
    diamond_x = random.randint(100, 500)
    diamond_y = 500
    diamond_speed += 10
    diamond_color = (
        random.uniform(0.5, 1.0),
        random.uniform(0.5, 1.0),
        random.uniform(0.5, 1.0)
    )

def new_game():
    global score, game_state, catcher_x, catcher_color, diamond_speed
    score = 0
    game_state = 'playing'
    catcher_x = 250
    catcher_color = (1.0, 1.0, 1.0)
    diamond_speed = 120
    new_diamond()
    print("Starting new game")


def mouse_click(button, state, mx, my):
    if button == GLUT_LEFT_BUTTON and state == GLUT_DOWN:

        y = WINDOW_HEIGHT - my

        if (arrow_x - arrow_size <= mx <= arrow_x + arrow_size) and (arrow_y - arrow_size <= y <= arrow_y + arrow_size):
            new_game()
            return

        if (cross_x - cross_size <= mx <= cross_x + cross_size) and (cross_y - cross_size <= y <= cross_y + cross_size):
            print("Goodbye. Final Score:", score)
            os._exit(0)

        if (pause_btn_x - pause_btn_size <= mx <= pause_btn_x + pause_btn_size) and (pause_btn_y - pause_btn_size <= y <= pause_btn_y + pause_btn_size):
            t_pause()

def t_pause():
    global game_state
    if game_state == 'playing':
        game_state = 'paused'
    elif game_state == 'paused':
        game_state = 'playing'

def special_input(key, x, y):
    global keys_held_left, keys_held_right
    if key == GLUT_KEY_LEFT:
        keys_held_left = True
    elif key == GLUT_KEY_RIGHT:
        keys_held_right = True

def special_up(key, x, y):
    global keys_held_left, keys_held_right
    if key == GLUT_KEY_LEFT:
        keys_held_left = False
    elif key == GLUT_KEY_RIGHT:
        keys_held_right = False


def update():
    global last_time, game_state, score, catcher_x, catcher_color, diamond_y
    current_time = time.time()
    dt = current_time - last_time
    last_time = current_time

    if game_state == 'playing':

        diamond_y -= diamond_speed * dt

        if keys_held_left:
            catcher_x -= catcher_speed * dt
        if keys_held_right:
            catcher_x += catcher_speed * dt


        total_half_width = 35 + (catcher_width // 2)
        catcher_x = max(total_half_width, min(WINDOW_WIDTH - total_half_width, catcher_x))


        if has_collided_vars():
            score += 1
            print("Score:", score)
            new_diamond()
        elif diamond_y < 0:
            game_state = 'over'

            try:

                globals()['catcher_color'] = (1.0, 0.0, 0.0)
            except Exception:
                pass
            print("Game Over! Final Score:", score)

def display():
    global current_draw_color
    glClear(GL_COLOR_BUFFER_BIT)
    glLoadIdentity()


    current_draw_color = catcher_color
    draw_catcher(catcher_x, catcher_y, catcher_width, catcher_height, current_draw_color)

    current_draw_color = cross_color
    draw_cross(cross_x, cross_y, cross_size, current_draw_color)


    current_draw_color = arrow_color
    draw_arrow(arrow_x, arrow_y, arrow_size, current_draw_color)


    if game_state != 'over':
        current_draw_color = diamond_color
        draw_diamond(int(diamond_x), int(diamond_y), diamond_size, current_draw_color)


    current_draw_color = pause_btn_color
    if game_state == 'playing':
        draw_pause(pause_btn_x, pause_btn_y, pause_btn_size, current_draw_color)
    else:
        draw_play(pause_btn_x, pause_btn_y, pause_btn_size, current_draw_color)

    h_x = 10
    h_y = WINDOW_HEIGHT - 20
    current_draw_color = (1.0, 1.0, 1.0)
    for i in range(min(score, 50)):
        draw_pixel(h_x + i*4, h_y, current_draw_color)

    glutSwapBuffers()

def idle():
    update()
    glutPostRedisplay()


def setup_projection():
    glViewport(0, 0, WINDOW_WIDTH, WINDOW_HEIGHT)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluOrtho2D(0.0, WINDOW_WIDTH, 0.0, WINDOW_HEIGHT)
    glMatrixMode(GL_MODELVIEW)

def main():
    glutInit()
    glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB)
    glutInitWindowSize(WINDOW_WIDTH, WINDOW_HEIGHT)
    glutCreateWindow(b"Diamonds - Bresenham Style")
    glClearColor(0.0, 0.0, 0.0, 1.0)
    setup_projection()

    glutDisplayFunc(display)
    glutIdleFunc(idle)
    glutSpecialFunc(special_input)
    glutSpecialUpFunc(special_up)
    glutMouseFunc(mouse_click)

    glPointSize(2)
    print("Press LEFT/RIGHT arrow keys to move.")
    glutMainLoop()

if __name__ == "__main__":
    main()
