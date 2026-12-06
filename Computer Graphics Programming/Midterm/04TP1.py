import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *

pygame.init()

display = (800, 600)
pygame.display.set_mode(display, DOUBLEBUF|OPENGL)

pygame.display.set_caption("04 TP 1")

gluPerspective(45, (display[0]/display[1]), 0.1, 50.0)
glTranslatef(0,0,-5)
glScalef(0.5, 0.5, 0.5)

vertices = (
    (0, 2, 0),   # 0
    (1, 0, 1),   # 1
    (1, 0, -1),  # 2
    (-1, 0, 1),  # 3
    (-1, 0, -1), # 4
    (0, -2, 0)   # 5
)

triangles = (
    (0, 1, 3), # top-front
    (0, 2, 4), # top-back
    (0, 3, 4), # top-left
    (0, 1, 2), # top-right

    (1, 3, 5), # bottom-front
    (2, 4, 5), # bottom-back
    (3, 4, 5), # bottom-left
    (1, 2, 5), # bottom-right
)

colors = (
    (0.82, 0.86, 0.90),
    (0.70, 0.88, 0.98),
    (0.48, 0.82, 0.96),
    (0.32, 0.68, 0.92),
    (0.32, 0.68, 0.92),
    (0.48, 0.82, 0.96),
    (0.70, 0.88, 0.98),
    (0.82, 0.86, 0.90),
)

def draw_diamond(num=0):

    glEnable(GL_DEPTH_TEST)
    glBegin(GL_TRIANGLES)

    for triangle in triangles:
        for vertex in triangle:
            glColor3fv(colors[num])
            glVertex3fv(vertices[vertex])
        num += 1
    glEnd()

rotate_toggle = False
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            quit()

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_1:
                glScalef(0.75, 0.75, 0.75)

            if event.key == pygame.K_2:
                glScalef(1.25, 1.25, 1.25)

            if event.key == pygame.K_w:
                glTranslatef(0, 1, 0)

            if event.key == pygame.K_a:
                glTranslatef(-1, 0, 0)

            if event.key == pygame.K_s:
                glTranslatef(0, -1, 0)

            if event.key == pygame.K_d:
                glTranslatef(1, 0, 0)

            if event.key == pygame.K_x:
                glRotatef(10, 1, 0, 0)

            if event.key == pygame.K_y:
                glRotatef(10, 0, 1, 0)

            if event.key == pygame.K_z:
                glRotatef(10, 0, 0, 1)

            if event.key == pygame.K_SPACE:
                if rotate_toggle:
                    rotate_toggle = False
                else:
                    rotate_toggle = True

    if rotate_toggle:
        glRotatef(-8, 0, 1, 0)

    glClear(GL_COLOR_BUFFER_BIT|GL_DEPTH_BUFFER_BIT)

    draw_diamond()

    pygame.display.flip()
    pygame.time.wait(15)