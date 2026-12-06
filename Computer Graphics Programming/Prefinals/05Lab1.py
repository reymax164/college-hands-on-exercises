import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *

pygame.init()

display = (800, 600)
pygame.display.set_mode(display, DOUBLEBUF|OPENGL)

pygame.display.set_caption("05 Lab 1 - John Maxine P. Reyes")

gluPerspective(45, (display[0]/display[1]), 0.1, 50.0)
glTranslatef(0,0,-5)
glScalef(0.75, 0.75, 0.75)

def draw_cube():
    glBegin(GL_TRIANGLES)

    # left face
    glVertex3f(-1, 1, 1)
    glVertex3f(-1, 1, -1)
    glVertex3f(-1, -1, -1)

    glVertex3f(-1, 1, 1)
    glVertex3f(-1, -1, 1)
    glVertex3f(-1, -1, -1)

    # right face
    glVertex3f(1, 1, 1)
    glVertex3f(1, 1, -1)  
    glVertex3f(1, -1, 1)  

    glVertex3f(1, 1, -1)  
    glVertex3f(1, -1, -1)  
    glVertex3f(1, -1, 1)  

    # top
    glVertex3f(1, 1, -1)
    glVertex3f(-1, 1, -1)  
    glVertex3f(1, 1, 1)  

    glVertex3f(1, 1, 1)  
    glVertex3f(-1, 1, 1)  
    glVertex3f(-1, 1, -1)

    # bottom face
    glVertex3f(1, -1, -1)
    glVertex3f(-1, -1, 1)  
    glVertex3f(-1, -1, -1)  

    glVertex3f(1, -1, -1)  
    glVertex3f(1, -1, 1)  
    glVertex3f(-1, -1, 1)  

    # front face
    glVertex3f(1, 1, 1)
    glVertex3f(-1, 1, 1)  
    glVertex3f(-1, -1, 1)  

    glVertex3f(1, 1, 1)  
    glVertex3f(1, -1, 1)  
    glVertex3f(-1, -1, 1)  

    # back face
    glVertex3f(1, 1, -1)
    glVertex3f(1, -1, -1)  
    glVertex3f(-1, -1, -1)  

    glVertex3f(1, 1, -1)  
    glVertex3f(-1, 1, -1)  
    glVertex3f(-1, -1, -1)
    glEnd()

def draw_object():
    glDisable(GL_DEPTH_TEST)

    glPushMatrix()
    glScalef(1.0, 1.0, 1.0)
    glColor3fv((0.0, 0.3, 0.15))
    draw_cube()
    glPopMatrix()

    glPushMatrix()
    glScalef(0.8, 0.8, 0.8)
    glColor3fv((0.0, 0.45, 0.22))
    draw_cube()
    glPopMatrix()

    glPushMatrix()
    glScalef(0.6, 0.6, 0.6)
    glColor3fv((0.0, 0.65, 0.3))
    draw_cube()
    glPopMatrix()

    glPushMatrix()
    glScalef(0.4, 0.4, 0.4)
    glColor3fv((0.15, 0.75, 0.25))
    draw_cube()
    glPopMatrix()

    glEnable(GL_DEPTH_TEST)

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

    draw_object()

    pygame.display.flip()
    pygame.time.wait(15)