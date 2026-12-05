import pygame
from pygame.locals import Rect

class GameObject():
    def __init__(self, image: str, coordinates: tuple, visibility=True):
        self.image = pygame.image.load(image)
        self.coordinates = coordinates
        self.visible = visibility

    def get_coordinates(self):
            return (self.coordinates)

class Monster():
    def __init__(self, image: str, coordinates: tuple, low_coord: tuple, high_coord: tuple, x_speed: float, y_speed: float) -> None:
        self.image = pygame.image.load(image)
        self.x = coordinates[0]
        self.y = coordinates[1]
        self.low = low_coord
        self.high = high_coord
        self.x_speed = x_speed
        self.y_speed = y_speed

    def get_coordinates(self):
        return (self.x, self.y)

class Hunter():
    def __init__(self, image: str, coordinates: tuple, speed: int) -> None:
        self.image = pygame.image.load(image)
        self.x = coordinates[0]
        self.y = coordinates[1]
        self.speed = speed
    
    def get_coordinates(self):
        return (self.x, self.y)
    
class EscapeFromMadness():
    def __init__(self) -> None:
        pygame.init()

        self.window_width = 720
        self.window_height = 640

        self.clock = pygame.time.Clock()

        self.window = pygame.display.set_mode((self.window_width, self.window_height))
        
        self.new_game()
        self.main()
    
    def new_game(self):
        self.window_mode = "intro"
        pygame.display.set_caption("Escape From Madness")

        self.dead = False
        self.game_on = True

        self.robot = pygame.image.load("robot.png")
        self.robotx, self.roboty = (0, 0)
        self.robot_directions = {"left": False, "right": False, "up": False, "down": False}

        self.door = GameObject("door.png", (0, 0), False)
        self.coins = GameObject("coin.png", (0, 0), True)

        level1 = {"robot": (100, 320), "monsters": [Monster("monster.png", (200, 320), (200, 220), (200, 420), 0, 1)], "coins": [(200, 500)], "door": (360, 320)}
        
        level2 = {"robot": (360, 320), "monsters": 
                  [Monster("monster.png", (100, 320), (100, 220), (100, 420), 0, 2), Monster("monster.png", (450, 130), (350, 30), (550, 230), -1, -1)], 
                  "coins": [(50, 300), (600, 50)], "door": (500, 320)}
        
        level3 = {"robot": (500, 320), "monsters": 
                  [Monster("monster.png", (200, 320), (200, 50), (200, 590), 0, 3), Monster("monster.png", (450, 200), (350, 100), (550, 300), -1, 1)], 
                  "coins": [(150, 50), (670, 600), (50, 600)], "door": (200, 320)}

        level4 = {"robot": (200, 320), "monsters": 
                  [Monster("monster.png", (500, 50), (500, 0), (500, 100), 0, -1), Monster("monster.png", (600, 200), (550, 200), (650, 200), 1, 0), 
                   Hunter("monster.png", (600, 400), 1)],
                  "coins": [(50, 600), (150, 270)], "door": (600, 0)}

        level5 = {"robot": (600, 0), "monsters": 
                    [Monster("monster.png", (135, 260), (10, 10), (260, 510), 1, 2), Monster("monster.png", (500, 200), (400, 200), (600, 200), 1, 0), 
                    Hunter("monster.png", (600, 400), 1)],
                    "coins": [(50, 600), (510, 270), (50, 600), (500, 10)], "door": (500, 250)}
        
        self.levels = [level1, level2, level3, level4, level5]
        self.current_level = 0

    def write_text(self, font_size: int, text: str, color: tuple, coordinates: tuple):
        font = pygame.font.SysFont("Arial", font_size)
        message = font.render(text, True, color)
        self.window.blit(message, coordinates)

    def draw_intro(self):
        self.window.fill((36, 0, 0))                 # makes the text smoother for some reason

        pygame.draw.rect(self.window, (255, 255, 255), pygame.Rect(310, 350, 100, 50), width=5)

        self.write_text(32, "Escape From Madness", (255, 255, 255), (230, 150))
        self.write_text(20, "Collect all the points before moving on to the next Level. Beware the Ghosts!!", (255, 255, 255), (90, 250))
        self.write_text(40, "PLAY", (255, 255, 255), (320, 350))

        pygame.display.flip()

    def check_intro(self):
        for event in pygame.event.get():
            if event.type == pygame.MOUSEBUTTONDOWN and pygame.Rect(310, 350, 100, 50).collidepoint(pygame.mouse.get_pos()):
                self.new_level()

            if event.type == pygame.QUIT:
                exit()

    def intro(self):
        while True:
            self.check_intro()
            if self.window_mode == "intro":
                self.draw_intro()
            else:
                return

    def new_level(self):
        self.window_mode = "level"
        self.score = 0
        self.current_level += 1
        self.window.fill((36, 0, 0))
        pygame.display.flip()

    def prepare_level(self):
        self.this_level = self.levels[self.current_level - 1]
        self.robotx, self.roboty = self.this_level["robot"]
        self.door.coordinates = self.this_level["door"]
        self.door.visible = False

        self.monsters = []
        for monster in self.this_level["monsters"]:
            self.monsters.append(monster)

        self.coins.visible = True
        self.coins.coordinates = self.this_level["coins"][0]
    
    def check_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                exit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT or event.key == pygame.K_a:
                    self.robot_directions["left"] = True 
                
                if event.key == pygame.K_RIGHT or event.key == pygame.K_d:
                    self.robot_directions["right"] = True
                
                if event.key == pygame.K_UP or event.key == pygame.K_w:
                    self.robot_directions["up"] = True

                if event.key == pygame.K_DOWN or event.key == pygame.K_s:
                    self.robot_directions["down"] = True

            if event.type == pygame.KEYUP:
                if event.key == pygame.K_LEFT or event.key == pygame.K_a:
                    self.robot_directions["left"] = False
                if event.key == pygame.K_RIGHT or event.key == pygame.K_d:
                    self.robot_directions["right"] = False

                if event.key == pygame.K_UP or event.key == pygame.K_w:
                    self.robot_directions["up"] = False

                if event.key == pygame.K_DOWN or event.key == pygame.K_s:
                    self.robot_directions["down"] = False

    def check_hitbox(self, game_object: "GameObject"):
        object_hitbox = Rect(game_object.get_coordinates()[0], game_object.get_coordinates()[1], game_object.image.get_width(), game_object.image.get_height())
        robot_hitbox = Rect(self.robotx, self.roboty, self.robot.get_width(), self.robot.get_height())
        return pygame.Rect.colliderect(robot_hitbox, object_hitbox)
    
    def move_monster(self, monster: "Monster"):
        if monster.x_speed > 0:
            if monster.x < monster.high[0]:
                monster.x += monster.x_speed
            else:
                monster.x_speed *= -1

        elif monster.x_speed < 0:
            if monster.x > monster.low[0]:
                monster.x += monster.x_speed
            else:
                monster.x_speed *= -1

        if monster.y_speed > 0:
            if monster.y < monster.high[1]:
                monster.y += monster.y_speed
            else:
                monster.y_speed *= -1

        elif monster.y_speed < 0:
            if monster.y > monster.low[1]:
                monster.y += monster.y_speed
            else:
                monster.y_speed *= -1

        self.window.blit(monster.image, (monster.x, monster.y))
    
    def haunt(self, hunter: "Hunter"):
        if hunter.x > self.robotx:
            hunter.x -= hunter.speed
        
        elif hunter.x < self.robotx:
            hunter.x += hunter.speed

        if hunter.y > self.roboty:
            hunter.y -= hunter.speed

        elif hunter.y < self.roboty:
            hunter.y += hunter.speed

        self.window.blit(hunter.image, (hunter.x, hunter.y))

    def move_robot(self):
        if self.robot_directions["left"] and self.robotx > 0:
            self.robotx -= 3
        
        if self.robot_directions["right"] and self.robotx < self.window_width - self.robot.get_width():
            self.robotx += 3

        if self.robot_directions["up"] and self.roboty > 0:
            self.roboty -= 3
        
        if self.robot_directions["down"] and self.roboty < self.window_height - self.robot.get_height():
            self.roboty += 3
        
        self.window.blit(self.robot, (self.robotx, self.roboty))

    def play_level(self):
        self.window.fill((36, 0, 0))
        if self.check_hitbox(self.coins) and self.coins.visible:
            self.score += 1
            if self.score == len(self.this_level["coins"]):
                self.door.visible = True
                self.coins.visible = False
            else:
                self.coins.coordinates = self.this_level["coins"][self.score]

        if self.check_hitbox(self.door) and self.door.visible:
            self.new_level()

        for monster in self.monsters:
            if self.check_hitbox(monster):
                self.dead = True

        self.move_robot()
        
        self.window.blit(self.robot, (self.robotx, self.roboty))
        for monster in self.monsters:
            if type(monster) is Monster:
                self.move_monster(monster)
            elif type(monster) is Hunter:
                self.haunt(monster)

        if self.coins.visible:
            self.window.blit(self.coins.image, self.coins.coordinates)

        if self.door.visible:
            self.window.blit(self.door.image, self.door.coordinates)

        self.write_text(32, f"Score: {self.score}", (255, 255, 255), (600, 20))
        pygame.display.flip()

    def level(self):
        for i in range(1, len(self.levels) + 1):
            if self.current_level <= len(self.levels):
                self.prepare_level()
            while i == self.current_level and not self.dead:
                self.check_events()
                self.play_level()
                self.clock.tick(60)
    
    def death_screen(self):
        self.window.fill((36, 0, 0))
        self.write_text(60, "YOU ARE DEAD", (255, 0, 0), (180, 270))
        self.write_text(30, "Play again", (255, 255, 255), (200, 400))
        self.write_text(30, "Exit", (255, 255, 255), (480, 400))

        pygame.draw.rect(self.window, (255, 255, 255), pygame.Rect(190, 400, 135, 40), width=3)
        pygame.draw.rect(self.window, (255, 255, 255), pygame.Rect(470, 400, 62, 40), width=3)
        pygame.display.flip()

    def check_end(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT or event.type == pygame.MOUSEBUTTONDOWN and pygame.Rect(470, 400, 62, 40).collidepoint(pygame.mouse.get_pos()):
                exit()
            
            if event.type == pygame.MOUSEBUTTONDOWN and pygame.Rect(190, 400, 135, 40).collidepoint(pygame.mouse.get_pos()):
                self.new_game()
            
    def death(self):
        self.game_on = False
        while not self.game_on:
            self.death_screen()
            self.check_end()

    def win_screen(self):
        self.window.fill((36, 0, 0))
        self.write_text(60, "YOU WON!", (255, 255, 255), (230, 200))
        self.write_text(30, "Play again", (255, 255, 255), (200, 400))
        self.write_text(30, "Exit", (255, 255, 255), (480, 400))

        pygame.draw.rect(self.window, (255, 255, 255), pygame.Rect(190, 400, 135, 40), width=3)
        pygame.draw.rect(self.window, (255, 255, 255), pygame.Rect(470, 400, 62, 40), width=3)
        pygame.display.flip()

    def win(self):
        self.game_on = False
        while not self.game_on:
            self.check_end()
            self.win_screen()
        
    def main(self):
        while self.game_on:
            self.intro()
            self.level()
            if self.dead:
                self.death()
            else:
                self.win()

if __name__ == "__main__":
    EscapeFromMadness()
    