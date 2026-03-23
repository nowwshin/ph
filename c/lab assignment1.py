#Task1

from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *


width = 800
height = 800
x,y = 500,500
b_color = 0.0
bc =0.0


def draw_points(x,y):
    glPointSize(5)
    glColor3f(0, 0, 0)
    glBegin(GL_POINTS)
    glVertex2f(x,y)
    glEnd()

 #ground
    glColor3f(0.43, 0.31, 0.22)
    glBegin(GL_TRIANGLES)
    glVertex(780,580)
    glVertex(20,580)
    glVertex(20,0)
    glVertex(20,0)
    glVertex(780,0)
    glVertex(780,580)
    glEnd()

 #house
    glColor3f(1.0, 1.0, 1.0)
    glBegin(GL_TRIANGLES)
    glVertex(550,450)
    glVertex(250,450)
    glVertex(250,250)
    glVertex(250,250)
    glVertex(550,250)
    glVertex(550,450)
    glEnd()

 #roof
    glColor3f(1.0, 0.0, 0.0)
    glBegin(GL_TRIANGLES)
    glVertex(400,580)
    glVertex(235,450)
    glVertex(565,450)
    glEnd()

#door
    glColor3f(0.53,0.81,0.92)
    glBegin(GL_TRIANGLES)
    glVertex(440,400)
    glVertex(360,400)
    glVertex(360,250)
    glVertex(360,250)
    glVertex(440,250)
    glVertex(440,400)
    glEnd()
#door knob
    glPointSize(11)
    glColor3f(0, 0, 0)
    glBegin(GL_POINTS)
    glVertex2f(430,325)
    glEnd()

#left window
    glColor3f(0.53,0.81,0.92)
    glBegin(GL_TRIANGLES)
    glVertex(340,400)
    glVertex(280,400)
    glVertex(280,330)
    glVertex(280,330)
    glVertex(340,330)
    glVertex(340,400)
    glEnd()

#right window
    glColor3f(0.53,0.81,0.92)
    glBegin(GL_TRIANGLES)
    glVertex(520,400)
    glVertex(460,400)
    glVertex(460,330)
    glVertex(460,330)
    glVertex(520,330)
    glVertex(520,400)
    glEnd()
#line1
    glLineWidth(2)
    glColor3f(0,0,0)
    glBegin(GL_LINES)
    glVertex(490,330)
    glVertex(490,400)
    glEnd()

#line2
    glLineWidth(2)
    glColor3f(0,0,0)
    glBegin(GL_LINES)
    glVertex(460,365)
    glVertex(520,365)
    glEnd()

#line3
    glLineWidth(2)
    glColor3f(0,0,0)
    glBegin(GL_LINES)
    glVertex(280,365)
    glVertex(340,365)
    glEnd()

#line4
    glLineWidth(2)
    glColor3f(0,0,0)
    glBegin(GL_LINES)
    glVertex(310,400)
    glVertex(310,330)
    glEnd()
#tree l
    glColor3f(0,1,0)
    glBegin(GL_TRIANGLES)
    glVertex(40,460)
    glVertex(20,400)
    glVertex(60,400)
    glEnd()

#tree l
    glColor3f(0,1,0)
    glBegin(GL_TRIANGLES)
    glVertex(80,460)
    glVertex(60,400)
    glVertex(100,400)
    glEnd()
#tree l
    glColor3f(0,1,0)
    glBegin(GL_TRIANGLES)
    glVertex(120,460)
    glVertex(100,400)
    glVertex(140,400)
    glEnd()
#tree l
    glColor3f(0,1,0)
    glBegin(GL_TRIANGLES)
    glVertex(160,460)
    glVertex(140,400)
    glVertex(180,400)
    glEnd()

#tree l
    glColor3f(0,1,0)
    glBegin(GL_TRIANGLES)
    glVertex(200,460)
    glVertex(180,400)
    glVertex(220,400)
    glEnd()
#tree l
    glColor3f(0,1,0)
    glBegin(GL_TRIANGLES)
    glVertex(235,460)
    glVertex(220,400)
    glVertex(250,400)
    glEnd()
#tree r
    glColor3f(0,1,0)
    glBegin(GL_TRIANGLES)
    glVertex(565,460)
    glVertex(550,400)
    glVertex(580,400)
    glEnd()
#tree r
    glColor3f(0,1,0)
    glBegin(GL_TRIANGLES)
    glVertex(600,460)
    glVertex(580,400)
    glVertex(620,400)
    glEnd()
#tree r
    glColor3f(0,1,0)
    glBegin(GL_TRIANGLES)
    glVertex(640,460)
    glVertex(620,400)
    glVertex(660,400)
    glEnd()

#tree r
    glColor3f(0,1,0)
    glBegin(GL_TRIANGLES)
    glVertex(680,460)
    glVertex(660,400)
    glVertex(700,400)
    glEnd()
#tree r
    glColor3f(0,1,0)
    glBegin(GL_TRIANGLES)
    glVertex(720,460)
    glVertex(700,400)
    glVertex(740,400)
    glEnd()
#tree r
    glColor3f(0,1,0)
    glBegin(GL_TRIANGLES)
    glVertex(760,460)
    glVertex(740,400)
    glVertex(780,400)
    glEnd()

def change_background():
    global b_color , bc
    if abs(b_color - bc) > 0.01:
        b_color += (bc - b_color) * 0.03
    else:
        b_color = bc
    glutPostRedisplay()

def key_Listener(key, p,q):
    global bc

    if key == b'k':
        bc = 1.0
    elif key == b'l':
        bc = 0.0




def setup_projection():
    glViewport(0, 0, 800, 800)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    glOrtho(0.0,800,0.0,800, 0.0, 1.0)
    glMatrixMode(GL_MODELVIEW)



def display():

    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glLoadIdentity()
    setup_projection()

    glBegin(GL_TRIANGLES)
    glColor3f(b_color, b_color, b_color)
    glVertex2f(0, 0)
    glVertex2f(800, 0)
    glVertex2f(0, 800)
    glVertex2f(0, 800)
    glVertex2f(800, 0)
    glVertex2f(800, 800)
    glEnd()

    draw_points(x, y)
    glutSwapBuffers()
def xy_function():
    change_background()



def main():
    glutInit()
    glutInitDisplayMode(GLUT_RGBA)
    glutInitWindowSize(width,height)
    glutInitWindowPosition(0, 0)
    glutCreateWindow(b"423 lab 1")
    glutDisplayFunc(display)
    glutKeyboardFunc(key_Listener)
    glutIdleFunc(xy_function)
    glutMainLoop()



if __name__ == "__main__":
    main()


#task 2
from OpenGL.GL import *      
from OpenGL.GLUT import *    
from OpenGL.GLU import *    
import math


WINDOW_WIDTH, WINDOW_HEIGHT = 500, 500
ball_x, ball_y = 0, 0        
ball_speed = 0.01           
ball_size = 2                
new_point = False            

dot_x = []
dot_y = []
dot_dx = []
dot_dy = []
dot_p =[]
dot_q= []
dt_q = []
frozen = False






def convert_coordinate(x, y):
   
    a = x - (WINDOW_WIDTH / 2)
    b = (WINDOW_HEIGHT / 2) - y
    return a, b



def draw_point(x, y,size, p=1 , q=1, r=1):
    
    glPointSize(size)
    glBegin(GL_POINTS)
    glColor3f(p,q,r) 
    glVertex2f(x, y)
    glEnd()

    glColor3f(1,1,0)


def draw_axes():
    
    glLineWidth(1)
    glBegin(GL_LINES)
    
    glColor3f(1.0, 0.0, 0.0)
    glVertex2f(-250, 0)
    glVertex2f(250, 0)
    
    glColor3f(0.0, 0.0, 1.0)
    glVertex2f(0, -250)
    glVertex2f(0, 250)
    glEnd()

    
    glPointSize(5)
    glBegin(GL_POINTS)
    glColor3f(0.0, 1.0, 0.0)
    glVertex2f(0, 0)
    glEnd()

    



def keyboard_listener(key, x, y):
    """Handles normal keyboard inputs."""
    global size,frozen
    if key == b'w':  
        frozen = not frozen
     
    glutPostRedisplay()


def special_key_listener(key, x, y):
    """Handles special keys (arrows, F-keys, etc.)."""
    global speed, global_speed
    if key == GLUT_KEY_UP:
        ball_speed *= 2
        print("Speed increased")
    elif key == GLUT_KEY_DOWN:
        ball_speed /= 2
        print("Speed decreased")
    glutPostRedisplay()


def mouse_listener(button, state, x, y):
    """
    Handles mouse clicks.
    Left-click: Move ball.
    Right-click: Create a new point.
    """
    global ball_x, ball_y, new_point
    if button == GLUT_LEFT_BUTTON and state == GLUT_DOWN:
        ball_x, ball_y = convert_coordinate(x, y)
        print(f"Ball moved to ({ball_x}, {ball_y})")

    elif button == GLUT_RIGHT_BUTTON and state == GLUT_DOWN:
        new_point = convert_coordinate(x, y)
        print(f"New point created at {new_point}")



def setup_projection():
    """Defines a 2D orthographic coordinate system."""
    glViewport(0, 0, WINDOW_WIDTH, WINDOW_HEIGHT)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    glOrtho(-250, 250, -250, 250, 0, 1)
    glMatrixMode(GL_MODELVIEW)



def display():
    """Main display callback for rendering each frame."""
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glLoadIdentity()
    setup_projection()

    draw_axes()
    draw_shapes()
    draw_point(ball_x, ball_y, ball_size)

    
    glBegin(GL_LINES)
    glVertex2d(250, 0)
    glVertex2d(250, 250)
    glVertex2d(250, 250)
    glVertex2d(0, 250)
    glEnd()

    glBegin(GL_LINES)
    glVertex2d(-240, 0)
    glVertex2d(-240, 240)
    glVertex2d(-240,240)
    glVertex2d(0, 240)
    glEnd()

   
    if new_point:
        px, py = new_point
        glColor3f(0.7, 0.8, 0.6)
        draw_point(px, py, 6)

    glutSwapBuffers()


def animate():
    
    global dot_x,dot_y,dot_dx,dot_dy
    if not frozen:
        for i in range(len(dot_x)):
            dot_x[i] += dot_x[i] * global_speed
            dot_y[i] += dot_dy[i] * global_speed
    


    
    dot_x = (dot_x + ball_speed) % 250
    dot_y = (dot_y + ball_speed) % 250
    glutPostRedisplay()





def main():
    glutInit()
    glutInitDisplayMode(GLUT_RGBA)
    glutInitWindowSize(WINDOW_WIDTH, WINDOW_HEIGHT)
    glutInitWindowPosition(100, 100)
    glutCreateWindow(b"423 task2")

    
    glutDisplayFunc(display)
    glutIdleFunc(animate)
    glutKeyboardFunc(keyboard_listener)
    glutSpecialFunc(special_key_listener)
    glutMouseFunc(mouse_listener)

    glutMainLoop()
