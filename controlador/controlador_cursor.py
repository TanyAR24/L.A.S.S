import pygame

class ControladorCursor:
    def __init__(self, cursor):
        self.cursor = cursor
    
    def manejar_evento(self):
        self.cursor.seguir_cursor()