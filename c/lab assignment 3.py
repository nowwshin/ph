from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import math
import random


camera_pos = (0, 500, 500)

fovY = 120  
GRID_LENGTH = 600  
tile_size = 100
offset = (12.7 * tile_size) / 2
player_x = 0
player_y = 0
player_speed = 30
player_angle = 0

player_vel_x = 0
player_vel_y = 0
acceleration = 5
friction = 0.8

player_life = 5
score = 0
bullets_missed = 0
game_over = False
game_over_reason = ""

enemy_count = 5
enemy_positions = []
enemy_min_distance = 100
enemy_speed = 0.3

enemy_scale = 1.0
scale_growing = True


first_person = False 

rand_var = 423


def create_enemies():
    """Generate initial enemy positions randomly within the arena."""
    global enemy_positions
    enemy_positions = []
    lower_bound = -offset + 50
    upper_bound = offset - 50

    for _ in range(enemy_count):
        enemy_positions.append([
            random.randint(int(lower_bound), int(upper_bound)),
            random.randint(int(lower_bound), int(upper_bound))
        ])

def get_random_spawn(min_distance=150):
    """Return a random position on the grid, ensuring it's far enough from the player."""
    grid_min = int(-offset + 50)
    grid_max = int(-offset + 13 * tile_size - 50)

    for _ in range(100):
        x = random.randint(grid_min, grid_max)
        y = random.randint(grid_min, grid_max)
        if math.hypot(x - player_x, y - player_y) >= min_distance:
            return [x, y]

    
    return [grid_min, grid_min]


create_enemies()


bullets = []
bullet_speed = 25.0
bullet_size = 10.0
bullet_max_distance = 100000.0



def draw_text(x, y, text, font=GLUT_BITMAP_HELVETICA_18):
    glColor3f(1, 1, 1)
    glMatrixMode(GL_PROJECTION)
    glPushMatrix()
    glLoadIdentity()
    gluOrtho2D(0, 1000, 0, 800) 
    glMatrixMode(GL_MODELVIEW)
    glPushMatrix()
    glLoadIdentity()
    glRasterPos2f(x, y)
    for ch in text:
        glutBitmapCharacter(font, ord(ch))
    glPopMatrix()
    glMatrixMode(GL_PROJECTION)
    glPopMatrix()
    glMatrixMode(GL_MODELVIEW)

def within_grid(x, y, pad=0.0):
    grid_min = -offset + pad
    grid_max = -offset + 13 * tile_size - pad
    return (grid_min <= x <= grid_max) and (grid_min <= y <= grid_max)



def draw_player():
    glPushMatrix()
    glTranslatef(player_x, player_y, 0)

    if game_over:
        glRotatef(100, 0, -1, 0)  
    else:
        glRotatef(player_angle, 0, 0, 1)

    
    glPushMatrix()
    glColor3f(0.0, 0.0, 1.0)      
    glTranslatef(-14, 0, 0)       
    gluCylinder(gluNewQuadric(), 5, 9, 45, 20, 20)
    glPopMatrix()

   
    glPushMatrix()
    glColor3f(0.0, 0.0, 1.0)
    glTranslatef(14, 0, 0)
    gluCylinder(gluNewQuadric(), 5, 9, 45, 20, 20)
    glPopMatrix()

    
    glPushMatrix()
    glColor3f(0.3, 0.5, 0.2)      
    glTranslatef(0, 0, 70)
    glScalef(1.0, 0.5, 1.8)       
    glutSolidCube(32)
    glPopMatrix()

    
    glPushMatrix()
    glColor3f(0.6, 0.5, 0.6)     
    glTranslatef(0, 0, 95)
    glRotatef(-90, 1, 0, 0)
    gluCylinder(gluNewQuadric(), 9, 4, 75, 20, 20)
    glPopMatrix()

   
    glPushMatrix()
    glColor3f(1.0, 0.5, 0.5)    
    glTranslatef(-22, 12, 95)
    glRotatef(-90, 1, 0, 0)
    gluCylinder(gluNewQuadric(), 7, 3, 38, 20, 20)
    glPopMatrix()

    
    glPushMatrix()
    glColor3f(1.0, 0.5, 0.5)
    glTranslatef(22, 12, 95)
    glRotatef(-90, 1, 0, 0)
    gluCylinder(gluNewQuadric(), 7, 3, 38, 20, 20)
    glPopMatrix()

   
    glPushMatrix()
    glColor3f(0.1, 0.1, 0.1)      
    glTranslatef(0, 0, 125)
    glutSolidSphere(24, 20, 20)
    glPopMatrix()

    glPopMatrix()

def draw_enemies():
    global enemy_scale
    for (ex, ey) in enemy_positions:
        
        glPushMatrix()
        glTranslatef(ex, ey, 0)
        glScalef(enemy_scale, enemy_scale, 1.0)
        glColor3f(1.0, 0.0, 0.0)
        glutSolidSphere(40, 20, 20)
        glPopMatrix()

        glPushMatrix()
        glTranslatef(ex, ey, 40)
        glScalef(enemy_scale, enemy_scale, 1.0)
        glColor3f(0.0, 0.0, 0.0)
        glutSolidSphere(24, 20, 20)
        glPopMatrix()

def draw_bullets():
    for b in bullets:
        glPushMatrix()
        glTranslatef(b["x"], b["y"], 95)
        glColor3f(1.0, 0.0, 0.0)
        glutSolidCube(bullet_size)
        glPopMatrix()

def draw_grid_and_walls():
    total_size = 13 * tile_size
    wall_height = 100

    for i in range(13):
        for j in range(13):
            if (i + j) % 2 == 0:
                glColor3f(1.0, 1.0, 1.0)
            else:
                glColor3f(0.6, 0.4, 0.8)
            x = j * tile_size - offset
            y = i * tile_size - offset
            glBegin(GL_QUADS)
            glVertex3f(x, y, 0.0)
            glVertex3f(x + tile_size, y, 0.0)
            glVertex3f(x + tile_size, y + tile_size, 0.0)
            glVertex3f(x, y + tile_size, 0.0)
            glEnd()

    left = -offset
    right = -offset + total_size
    bottom = -offset
    top = -offset + total_size

    glColor3f(0.3, 1.0, 1.0)
    glBegin(GL_QUADS)
    glVertex3f(left, bottom, 0.0)
    glVertex3f(right, bottom, 0.0)
    glVertex3f(right, bottom, wall_height)
    glVertex3f(left, bottom, wall_height)
    glEnd()

    glColor3f(0.0, 0.0, 1.0)
    glBegin(GL_QUADS)
    glVertex3f(right, bottom, 0.0)
    glVertex3f(right, top, 0.0)
    glVertex3f(right, top, wall_height)
    glVertex3f(right, bottom, wall_height)
    glEnd()
    
    glColor3f(1.0, 1.0, 1.0)
    glBegin(GL_QUADS)
    glVertex3f(right, top, 0.0)
    glVertex3f(left, top, 0.0)
    glVertex3f(left, top, wall_height)
    glVertex3f(right, top, wall_height)
    glEnd()
    
    glColor3f(0.0, 1.0, 0.0)
    glBegin(GL_QUADS)
    glVertex3f(left, top, 0.0)
    glVertex3f(left, bottom, 0.0)
    glVertex3f(left, bottom, wall_height)
    glVertex3f(left, top, wall_height)
    glEnd()


def move_enemies():
    
    global enemy_positions, player_life, game_over, game_over_reason

    
    if game_over:
        return

    
    bounds_minimum = -offset
    bounds_maximum = -offset + 13 * tile_size
    temporary_new_positions = []

    
    for current_index, current_coords in enumerate(enemy_positions):
        current_enemy_x, current_enemy_y = current_coords[0], current_coords[1]

       
        vector_to_player_x = player_x - current_enemy_x
        vector_to_player_y = player_y - current_enemy_y
        dist_to_player = math.hypot(vector_to_player_x, vector_to_player_y)

       
        if dist_to_player > enemy_min_distance:
           
            proportional_step = enemy_speed / dist_to_player

            current_enemy_x += vector_to_player_x * proportional_step
            current_enemy_y += vector_to_player_y * proportional_step

        for neighbor_index, neighbor_coords in enumerate(enemy_positions):
            if current_index == neighbor_index:
                continue

            neighbor_x, neighbor_y = neighbor_coords[0], neighbor_coords[1]

            
            repulsion_vector_x = current_enemy_x - neighbor_x
            repulsion_vector_y = current_enemy_y - neighbor_y
            
           
            separation_distance = math.hypot(repulsion_vector_x, repulsion_vector_y)
            
           
            if 0.0 < separation_distance < enemy_min_distance:
                
                
                force_magnitude = (enemy_min_distance - separation_distance) / 2.0
                
                
                unit_repulsion_x = repulsion_vector_x / separation_distance
                unit_repulsion_y = repulsion_vector_y / separation_distance

                
                current_enemy_x += unit_repulsion_x * force_magnitude
                current_enemy_y += unit_repulsion_y * force_magnitude

       
        
        padding_val = 30
        
       
        current_enemy_x = max(bounds_minimum + padding_val, min(current_enemy_x, bounds_maximum - padding_val))
        
        
        current_enemy_y = max(bounds_minimum + padding_val, min(current_enemy_y, bounds_maximum - padding_val))

        
        final_proximity_to_player = math.hypot(current_enemy_x - player_x, current_enemy_y - player_y)
        
        if not game_over and final_proximity_to_player < 100:
            
            
            player_life = max(0, player_life - 1)
            
            
            current_enemy_x, current_enemy_y = get_random_spawn(min_distance=150)
            
           
            if player_life <= 0:
                set_game_over("life")

       
        temporary_new_positions.append([current_enemy_x, current_enemy_y])

   
    enemy_positions = temporary_new_positions

def set_game_over(reason):
    global game_over, game_over_reason
    game_over = True
    game_over_reason = reason

def update_enemy_scale():
    """Smoothly oscillates the enemy's scale between 1.0 and 1.5."""
    global enemy_scale, scale_growing
    if game_over:
        return

    step = 0.01

    
    if scale_growing:
        enemy_scale += step
        if enemy_scale > 1.5:
            enemy_scale = 1.5
            scale_growing = False
    else:
        enemy_scale -= step
        if enemy_scale < 1.0:
            enemy_scale = 1.0
            scale_growing = True


def fire_bullet():
   
    global bullets
    
    
    if game_over:
        return

    
    angle_in_radians = math.radians(player_angle)
    direction_vector_x = -1 * math.sin(angle_in_radians)
    direction_vector_y = math.cos(angle_in_radians)
    
   
    dir_vector = (direction_vector_x, direction_vector_y)  

    muzzle_offset = 60

    bx = player_x + dir_vector[0] * muzzle_offset
    
    by = player_y + dir_vector[1] * muzzle_offset

    safety_padding = 20
    
    
    if not within_grid(bx, by, pad=safety_padding):
       
        bx = player_x
        by = player_y

    bullets.append({
        
        "x": bx,
        "y": by,
       
        "dx": dir_vector[0] * bullet_speed,
        "dy": dir_vector[1] * bullet_speed,
        "dist": 0.0
    })

def update_bullets_and_collisions():
    global bullets, enemy_positions, score, bullets_missed, cheat_bullet_ready

    if game_over:
        return

    bullets_remaining = []

    for bullet in bullets:
        
        bullet["x"] += bullet["dx"]
        bullet["y"] += bullet["dy"]
        bullet["dist"] += math.hypot(bullet["dx"], bullet["dy"])

       
        if not within_grid(bullet["x"], bullet["y"], pad=0) or bullet["dist"] > bullet_max_distance:
            bullets_missed += 1
            cheat_bullet_ready = True
            if bullets_missed >= 10:
                set_game_over("miss")
            continue

        
        collided = False
        for idx, (ex, ey) in enumerate(enemy_positions):
            if math.hypot(bullet["x"] - ex, bullet["y"] - ey) <= 45:
                score += 1
               
                enemy_positions[idx] = get_random_spawn(min_distance=150)
                cheat_bullet_ready = True
                collided = True
                break

        if not collided:
            bullets_remaining.append(bullet)

    bullets = bullets_remaining


cheat_mode = False
auto_cam_follow = False
cheat_rotation_speed = 5
cheat_bullet_ready = True
aim_tolerance_deg = 2.0



def keyboardListener(key, x, y):
    global player_vel_x, player_vel_y, player_angle
    global cheat_mode, auto_cam_follow

    if game_over:
        if key in (b'G', b'g'):  
            reset_game()
        return

    angle_rad = math.radians(player_angle)

    if key == b'i':  
        player_vel_x += math.sin(-angle_rad) * acceleration
        player_vel_y += math.cos(angle_rad) * acceleration
    elif key == b'k': 
        player_vel_x -= math.sin(-angle_rad) * acceleration
        player_vel_y -= math.cos(angle_rad) * acceleration
    elif key == b'l': 
        player_angle -= 15
    elif key == b'j':  
        player_angle += 15
    elif key in (b'G', b'g'):  
        reset_game()
    elif key in (b'H', b'h'):  
        cheat_mode = not cheat_mode
    elif key in (b'B', b'b'): 
        auto_cam_follow = not auto_cam_follow

def cheat_mode_behavior():
    global player_angle, cheat_bullet_ready

    if not enemy_positions or not cheat_bullet_ready:
        player_angle = (player_angle + 5) % 360
        return

    
    player_angle = (player_angle + 5) % 360

    def enemy_score(e):
        dx, dy = e[0] - player_x, e[1] - player_y
        dist = math.hypot(dx, dy)
        angle_to_enemy = math.degrees(math.atan2(-dx, dy)) % 360
        diff = abs(player_angle - angle_to_enemy)
        if diff > 180:
            diff = 360 - diff
        return dist if diff < 5 else float('inf') 

    target_enemy = min(enemy_positions, key=enemy_score)
    if enemy_score(target_enemy) != float('inf'):
        fire_bullet()
        cheat_bullet_ready = False


def specialKeyListener(key, x, y):
    global camera_pos
    cx, cy, cz = camera_pos
    if key == GLUT_KEY_UP:
        cz += 10
    if key == GLUT_KEY_DOWN:
        cz -= 10
    if key == GLUT_KEY_LEFT:
        cx -= 10
    if key == GLUT_KEY_RIGHT:
        cx += 10
    camera_pos = (cx, cy, cz)


def mouseListener(button, state, x, y):
    global first_person 
    if button == GLUT_LEFT_BUTTON and state == GLUT_DOWN:
        fire_bullet()
    elif button == GLUT_RIGHT_BUTTON and state == GLUT_DOWN:
        first_person = not first_person


game_state = {}

def reset_game():
    global player_x, player_y, player_vel_x, player_vel_y, player_angle, player_life, score, bullets_missed, bullets, game_over, game_over_reason, enemy_scale, scale_growing, first_person, camera_pos, cheat_mode, auto_cam_follow, cheat_bullet_ready

    
    player_x = 0
    player_y = 0
    player_vel_x = 0
    player_vel_y = 0
    player_angle = 0
    player_life = 5

    score = 0
    bullets_missed = 0
    bullets = []
    game_over = False
    game_over_reason = ""

    enemy_scale = 1.0
    scale_growing = True

    first_person = False
    camera_pos = (0, 500, 500)
    cheat_mode = False
    auto_cam_follow = False
    cheat_bullet_ready = True

    create_enemies()


def setupCamera():
    
    global first_person, camera_pos, player_angle, player_x, player_y
    
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluPerspective(fovY, 1.25, 0.1, 2000)
    
    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()

    if first_person:
        rad = math.radians(player_angle)
        gluLookAt(
            player_x, player_y, 175,                                
            player_x + math.sin(-rad) * 100,                        
            player_y + math.cos(rad) * 100,                          
            175,                                                     
            0, 0, 1                                                 
        )
    elif cheat_mode and auto_cam_follow:
        gluLookAt(40, 20, 160, -20, -20, 150, 0, 0, 1)
    else:
        gluLookAt(*camera_pos, 0, 0, 0, 0, 0, 1)


def idle():
    global player_x, player_y, player_vel_x, player_vel_y

   
    if game_over:
        player_vel_x = 0
        player_vel_y = 0
    else:
       
        player_x += player_vel_x
        player_y += player_vel_y
        player_vel_x *= friction
        player_vel_y *= friction

        if cheat_mode:
            cheat_mode_behavior()

   
    min_bound = -offset + 20
    max_bound = -offset + 13 * tile_size - 10

   
    player_x = max(min_bound, min(player_x, max_bound))
    if player_x == min_bound or player_x == max_bound:
        player_vel_x = 0

    
    player_y = max(min_bound, min(player_y, max_bound))
    if player_y == min_bound or player_y == max_bound:
        player_vel_y = 0

   
    move_enemies()
    update_enemy_scale()
    update_bullets_and_collisions()

    glutPostRedisplay()


def showScreen():
   
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
   
    glEnable(GL_DEPTH_TEST) 
   
    glLoadIdentity()
    
    glViewport(0, 0, 1000, 800)
    
    setupCamera()
    
    draw_grid_and_walls()

    draw_enemies()
    draw_player()
    draw_bullets()

    glDisable(GL_DEPTH_TEST)

   
    if not game_over:
        
        life_message = f"Player Life Remaining: {player_life}"
        draw_text(15, 770, life_message)
        
        score_message = f"Game Score: {score}"
        draw_text(15, 740, score_message)
       
        missed_message = f"Bullets Missed: {bullets_missed} / 10"
        draw_text(15, 710, missed_message)
        
    else:
       
        draw_text(15, 770, "GAME OVER")
        
      
        if game_over_reason == "life":
            termination_reason = "You ran out of lives!"
        else:
            termination_reason = "You missed 10 bullets!"
            
        
        draw_text(15, 740, termination_reason)
        
       
        draw_text(15, 710, "Press 'G' to Restart")

   
    glutSwapBuffers()

def main():
    glutInit()
  
    glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB | GLUT_DEPTH) 
    glutInitWindowSize(1000, 800)
    glutInitWindowPosition(0, 0)
    glutCreateWindow(b"Bullet Frenzy 3D")
    glClearColor(0.0, 0.0, 0.0, 1.0)
    
   
    glEnable(GL_LIGHTING)
    glEnable(GL_LIGHT0)
    glEnable(GL_COLOR_MATERIAL)
    
    glutDisplayFunc(showScreen)
    glutKeyboardFunc(keyboardListener)
    glutSpecialFunc(specialKeyListener)
    glutMouseFunc(mouseListener)
    glutIdleFunc(idle)
   
    glutMainLoop()

if __name__ == "__main__":
    main()