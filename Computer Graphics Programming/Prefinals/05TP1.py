import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *

pygame.init()

display = (800, 600)
pygame.display.set_mode(display, DOUBLEBUF | OPENGL)
pygame.display.set_caption("05 PT 1 - John Maxine P. Reyes")

gluPerspective(45, (display[0] / display[1]), 0.1, 50.0)
glTranslatef(0.0, 0.0, -12.0)
glScalef(0.5, 0.5, 0.5)

def draw_cube(r, g, b):
    glBegin(GL_QUADS)

    glColor3f(r, g, b)
    glVertex3f(-0.5, -0.5, -0.5)
    glVertex3f(0.5, -0.5, -0.5)
    glVertex3f(0.5, 0.5, -0.5)
    glVertex3f(-0.5, 0.5, -0.5)

    glColor3f(r, g, b)
    glVertex3f(-0.5, -0.5, 0.5)
    glVertex3f(0.5, -0.5, 0.5)
    glVertex3f(0.5, 0.5, 0.5)
    glVertex3f(-0.5, 0.5, 0.5)

    glColor3f(r, g, b)
    glVertex3f(-0.5, 0.5, -0.5)
    glVertex3f(0.5, 0.5, -0.5)
    glVertex3f(0.5, 0.5, 0.5)
    glVertex3f(-0.5, 0.5, 0.5)

    glColor3f(r, g, b)
    glVertex3f(-0.5, -0.5, -0.5)
    glVertex3f(0.5, -0.5, -0.5)
    glVertex3f(0.5, -0.5, 0.5)
    glVertex3f(-0.5, -0.5, 0.5)

    glColor3f(r, g, b)
    glVertex3f(-0.5, -0.5, -0.5)
    glVertex3f(-0.5, 0.5, -0.5)
    glVertex3f(-0.5, 0.5, 0.5)
    glVertex3f(-0.5, -0.5, 0.5)

    glColor3f(r, g, b)
    glVertex3f(0.5, -0.5, -0.5)
    glVertex3f(0.5, 0.5, -0.5)
    glVertex3f(0.5, 0.5, 0.5)
    glVertex3f(0.5, -0.5, 0.5)

    glEnd()


def draw_five_cubes():
    glEnable(GL_DEPTH_TEST)

    glPushMatrix()
    glTranslatef(0.0, 0.0, 0.0)
    draw_cube(0.72, 0.07, 0.20)
    glPopMatrix()

    glPushMatrix()
    glTranslatef(1.0, 0.0, 0.0)
    draw_cube(1.0, 0.35, 0.0)
    glPopMatrix()

    glPushMatrix()
    glTranslatef(2.0, 0.0, 0.0)
    draw_cube(1.0, 0.84, 0.0)
    glPopMatrix()

    glPushMatrix()
    glTranslatef(3.0, 0.0, 0.0)
    draw_cube(0.0, 0.62, 0.38)
    glPopMatrix()

    glPushMatrix()
    glTranslatef(4.0, 0.0, 0.0)
    draw_cube(0.0, 0.32, 0.73)
    glPopMatrix()


rotate_toggle = False
rot_axis = [1.0, 0.0, 0.0]

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            quit()

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_w:
                glTranslatef(0.0, 1.0, 0.0)
            if event.key == pygame.K_s:
                glTranslatef(0.0, -1.0, 0.0)
            if event.key == pygame.K_a:
                glTranslatef(-1.0, 0.0, 0.0)
            if event.key == pygame.K_d:
                glTranslatef(1.0, 0.0, 0.0)

            if event.key in (pygame.K_EQUALS, pygame.K_PLUS, pygame.K_KP_PLUS):
                glScalef(1.25, 1.25, 1.25)
            if event.key in (pygame.K_MINUS, pygame.K_KP_MINUS):
                glScalef(0.75, 0.75, 0.75)

            if event.key == pygame.K_SPACE:
                rotate_toggle = not rotate_toggle

            if event.key == pygame.K_x:
                if rot_axis == [1.0, 0.0, 0.0]:
                    rot_axis = [-1.0, 0.0, 0.0]
                else:
                    rot_axis = [1.0, 0.0, 0.0]

            if event.key == pygame.K_y:
                if rot_axis == [0.0, 1.0, 0.0]:
                    rot_axis = [0.0, -1.0, 0.0]
                else:
                    rot_axis = [0.0, 1.0, 0.0]

            if event.key == pygame.K_z:
                if rot_axis == [0.0, 0.0, 1.0]:
                    rot_axis = [0.0, 0.0, -1.0]
                else:
                    rot_axis = [0.0, 0.0, 1.0]

    if rotate_toggle:
        glRotatef(2.0, rot_axis[0], rot_axis[1], rot_axis[2])

    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

    draw_five_cubes()

    pygame.display.flip()
    pygame.time.wait(15)