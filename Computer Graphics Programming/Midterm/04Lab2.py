import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *

pygame.init()

display = (800, 600)
pygame.display.set_mode(display, DOUBLEBUF|OPENGL)

pygame.display.set_caption("04 Lab 1 - John Maxine P. Reyes")

gluPerspective(45, (display[0]/display[1]), 0.1, 50.0)
glTranslatef(0,0,-5)
glScalef(0.5, 0.5, 0.5)

vertices = (
    (1, 1, 1), # 0 (right, top, front)
    (1, 1, -1), # 1 (right, top, back)
    (1, -1, -1), # 2 (right, bottom, back)
    (1, -1, 1), # 3 (right, bottom, front)
    (-1, 1, 1), # 4 (left, top, front)
    (-1, 1, -1), # 5 (left, top, back)
    (-1, -1, 1), # 6 (left, bottom, front)
    (-1, -1, -1), # 7 (left, bottom, back)
)

triangles = (
    (0, 1, 3), # right face, top-left
    (1, 2, 3), # right face, bottom-right

    (1, 5, 0), # top face, top-left
    (0, 4, 5), # top face, bottom-left

    (4, 5, 7), # left face, top-left
    (4, 6, 7), # left face, bottom-right

    (2, 6, 7), # bottom face, bottom-right
    (2, 3, 6), # bottom face, top-left

    (0, 4, 6), # front face, top-left
    (0, 3, 6), # front face, bottom-right

    (1, 2, 7), # back face, top-left
    (1, 5, 7)  # back face, bottom-right
)

colors = (
    (0.9, 0.9, 0.9),    # White
    (1.0, 0.84, 0.0),   # Yellow
    (0.72, 0.07, 0.20), # Red
    (1.0, 0.35, 0.0),   # Orange
    (0.0, 0.62, 0.38),  # Green
    (0.0, 0.32, 0.73)   # Blue
)

def draw_cube():
    glEnable(GL_DEPTH_TEST)
    glBegin(GL_TRIANGLES)

    for i in range(len(triangles)):
        glColor3fv(colors[i // 2])
        for vertex in triangles[i]:
            glVertex3fv(vertices[vertex])
    glEnd()

x, y = 1, 1
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            quit()

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_w:
                glTranslatef(0, 1, 0)
                x, y = 0, 1

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_a:
                glTranslatef(-1, 0, 0)
                x, y = 1, 0

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_s:
                glTranslatef(0, -1, 0)
                x, y = 0, 1

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_d:
                glTranslatef(1, 0, 0)
                x, y = 1, 0


    glRotatef(1, x, y, 0)
    glClear(GL_COLOR_BUFFER_BIT|GL_DEPTH_BUFFER_BIT)

    draw_cube()

    pygame.display.flip()
    pygame.time.wait(15)