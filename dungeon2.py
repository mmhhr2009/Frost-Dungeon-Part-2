from pygame import *

init()
W, H = 700, 500
window = display.set_mode((W, H))
display.set_caption("Frost Dungeon part 2")
clock = time.Clock()

BG = (25, 25, 25)

has_key = False
finish = False
result = None

class GameSprite(sprite.Sprite):
    def __init__(self, img, x, y, w, h):
        super().__init__()
        self.image = transform.scale(image.load(img), (w, h))
        self.rect = self.image.get_rect(topleft=(x, y))

    def reset(self):
        window.blit(self.image, self.rect)

# ================= PLAYER =================
class Player(GameSprite):
    def __init__(self, img, x, y):
        super().__init__(img, x, y, 50, 50)
        self.x_speed = 0
        self.y_speed = 0

    def update(self):
        self.rect.x += self.x_speed
        for w in sprite.spritecollide(self, barriers, False):
            if self.x_speed > 0:
                self.rect.right = w.rect.left
            if self.x_speed < 0:
                self.rect.left = w.rect.right

        self.rect.y += self.y_speed
        for w in sprite.spritecollide(self, barriers, False):
            if self.y_speed > 0:
                self.rect.bottom = w.rect.top
            if self.y_speed < 0:
                self.rect.top = w.rect.bottom
    def fire(self):
        bullets.add(Bullet('Musketball.png',
                           self.rect.right,
                           self.rect.centery,
                           12))

class Enemy(GameSprite):
    side = "left"
    def __init__(self, img, x, y):
        super().__init__(img, x, y, 50, 50)
        self.speed = 3

    def update(self):
        if self.rect.x <= 10:
            self.side = "right"
        if self.rect.x >= W - 50:
            self.side = "left"
        self.rect.x += self.speed if self.side == "right" else -self.speed

class Bullet(GameSprite):
    def __init__(self, img, x, y, speed):
        super().__init__(img, x, y, 12, 6)
        self.speed = speed

    def update(self):
        self.rect.x += self.speed
        if self.rect.x > W:
            self.kill()

barriers = sprite.Group()
bullets = sprite.Group()
devils = sprite.Group()

maze_h = [
    (0, 80, 600, 20),
    (80, 200, 620, 20),
    (80, 300, 520, 20),
    (80, 400, 620, 20)
]

maze_v = [
    (80, 200, 20, 100),
]

for h in maze_h:
    barriers.add(GameSprite('Poker Table Green.png', *h))

for v in maze_v:
    barriers.add(GameSprite('Poker Table Green.png', *v))

raihou = Player('Raihihiho.png', 600, 430)
key_sprite = GameSprite('key.png', 360, 260, 30, 30)
final_sprite = GameSprite('TV Set.png', 20, 20, 60, 60)

devils.add(
    Enemy('Pyro Jack.png', 100, 120),
    Enemy('King Frost.png', 420, 330)
)

overlay = Surface((W, H))
overlay.set_alpha(180)
overlay.fill((0, 0, 0))

run = True
while run:
    clock.tick(60)
    for e in event.get():
        if e.type == QUIT:
            run = False
        elif e.type == KEYDOWN:
            if e.key == K_LEFT: raihou.x_speed = -4
            if e.key == K_RIGHT: raihou.x_speed = 4
            if e.key == K_UP: raihou.y_speed = -4
            if e.key == K_DOWN: raihou.y_speed = 4
            if e.key == K_SPACE and not finish:
                raihou.fire()
        elif e.type == KEYUP:
            if e.key in (K_LEFT, K_RIGHT): raihou.x_speed = 0
            if e.key in (K_UP, K_DOWN): raihou.y_speed = 0

    if not finish:
        raihou.update()
        bullets.update()
        devils.update()

        sprite.groupcollide(devils, bullets, True, True)
        sprite.groupcollide(bullets, barriers, True, False)

        if sprite.collide_rect(raihou, key_sprite):
            has_key = True
            key_sprite.kill()

        if sprite.spritecollide(raihou, devils, False):
            finish = True
            result = "lose"

        if sprite.collide_rect(raihou, final_sprite) and has_key:
            finish = True
            result = "win"

    window.fill(BG)
    barriers.draw(window)
    bullets.draw(window)
    devils.draw(window)
    raihou.reset()
    final_sprite.reset()
    if not has_key:
        key_sprite.reset()

    if finish:
        window.blit(overlay, (0, 0))
        img = image.load('I feel so TRUE!.png' if result == "win" else 'Adachi False.jpg')
        window.blit(transform.scale(img, (400, 300)), (150, 100))

    display.update()

quit()
