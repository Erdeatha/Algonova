# Mengimpor seluruh modul dari pygame
from pygame import *

# Mengimpor fungsi randint untuk membuat angka acak
from random import randint

# =====================================
# INISIALISASI MUSIK DAN SOUND
# =====================================

# Mengaktifkan mixer pygame
mixer.init()

# Memuat musik latar belakang
mixer.music.load('space.ogg')

# Memutar musik secara terus menerus
mixer.music.play()

# Memuat efek suara tembakan
fire_sound = mixer.Sound('fire.ogg')

# =====================================
# FONT DAN TEKS
# =====================================

# Mengaktifkan modul font
font.init()

# Font skor dan miss
font2 = font.Font(None, 36)

# ====== BARU ======
# Font untuk tulisan menang dan kalah
font1 = font.Font(None, 80)

# Membuat tulisan menang
win_text = font1.render(
    'YOU WIN!',
    True,
    (255, 255, 255)
)

# Membuat tulisan kalah
lose_text = font1.render(
    'YOU LOSE!',
    True,
    (180, 0, 0)
)

# =====================================
# FILE GAMBAR
# =====================================

# Gambar background
img_back = "galaxy.jpg"

# Gambar pemain
img_hero = "rocket.png"

# Gambar musuh
img_enemy = "ufo.png"

# ====== BARU ======
# Gambar peluru
img_bullet = "bullet.png"

# =====================================
# VARIABEL GAME
# =====================================

# Jumlah musuh yang berhasil dihancurkan
score = 0

# Jumlah musuh yang lolos
lost = 0

# ====== BARU ======
# Target skor untuk menang
goal = 10

# Maksimal musuh lolos
max_lost = 3

# =====================================
# CLASS INDUK UNTUK SEMUA SPRITE
# =====================================

class GameSprite(sprite.Sprite):

    # Constructor
    def __init__(
        self,
        player_image,
        player_x,
        player_y,
        size_x,
        size_y,
        player_speed
    ):

        sprite.Sprite.__init__(self)

        self.image = transform.scale(
            image.load(player_image),
            (size_x, size_y)
        )

        self.speed = player_speed

        self.rect = self.image.get_rect()

        self.rect.x = player_x
        self.rect.y = player_y

    # Menampilkan sprite ke layar
    def reset(self):
        window.blit(
            self.image,
            (self.rect.x, self.rect.y)
        )

# =====================================
# CLASS PLAYER
# =====================================

class Player(GameSprite):

    # Fungsi menggerakkan player
    def update(self):

        keys = key.get_pressed()

        if keys[K_LEFT] and self.rect.x > 5:
            self.rect.x -= self.speed

        if keys[K_RIGHT] and self.rect.x < win_width - 80:
            self.rect.x += self.speed

    # ====== BARU ======
    # Fungsi menembak
    def fire(self):

        bullet = Bullet(
            img_bullet,
            self.rect.centerx,
            self.rect.top,
            15,
            20,
            -15
        )

        bullets.add(bullet)

# =====================================
# CLASS MUSUH
# =====================================

class Enemy(GameSprite):

    def update(self):

        self.rect.y += self.speed

        global lost

        if self.rect.y > win_height:

            self.rect.x = randint(
                80,
                win_width - 80
            )

            self.rect.y = 0

            lost = lost + 1

# =====================================
# ====== BARU ======
# CLASS PELURU
# =====================================

class Bullet(GameSprite):

    def update(self):

        # Bergerak ke atas
        self.rect.y += self.speed

        # Jika keluar layar
        if self.rect.y < 0:

            # Hapus peluru
            self.kill()

# =====================================
# MEMBUAT JENDELA GAME
# =====================================

win_width = 700
win_height = 500

display.set_caption("Shooter")

window = display.set_mode(
    (win_width, win_height)
)

background = transform.scale(
    image.load(img_back),
    (win_width, win_height)
)

# =====================================
# MEMBUAT PLAYER
# =====================================

ship = Player(
    img_hero,
    5,
    win_height - 100,
    80,
    100,
    10
)

# =====================================
# MEMBUAT MUSUH
# =====================================

monsters = sprite.Group()

for i in range(1, 6):

    monster = Enemy(
        img_enemy,
        randint(80, win_width - 80),
        -40,
        80,
        50,
        randint(1, 5)
    )

    monsters.add(monster)

# =====================================
# ====== BARU ======
# GROUP PELURU
# =====================================

bullets = sprite.Group()

# =====================================
# STATUS GAME
# =====================================

finish = False
run = True

# =====================================
# GAME LOOP
# =====================================

while run:

    # Mengecek semua event
    for e in event.get():

        if e.type == QUIT:
            run = False

        # ====== BARU ======
        # Jika tombol spasi ditekan
        elif e.type == KEYDOWN:

            if e.key == K_SPACE:

                fire_sound.play()

                ship.fire()

    if not finish:

        # Menampilkan background
        window.blit(background, (0, 0))

        # Update player
        ship.update()

        # Update musuh
        monsters.update()

        # ====== BARU ======
        # Update peluru
        bullets.update()

        # Menampilkan player
        ship.reset()

        # Menampilkan musuh
        monsters.draw(window)

        # ====== BARU ======
        # Menampilkan peluru
        bullets.draw(window)

        # =====================================
        # ====== BARU ======
        # CEK TABRAKAN PELURU DAN MUSUH
        # =====================================

        collides = sprite.groupcollide(
            monsters,
            bullets,
            True,
            True
        )

        for c in collides:

            score = score + 1

            monster = Enemy(
                img_enemy,
                randint(80, win_width - 80),
                -40,
                80,
                50,
                randint(1, 5)
            )

            monsters.add(monster)

        # =====================================
        # ====== BARU ======
        # KONDISI KALAH
        # =====================================

        if (
            sprite.spritecollide(
                ship,
                monsters,
                False
            )
            or
            lost >= max_lost
        ):

            finish = True

            window.blit(
                lose_text,
                (200, 200)
            )

        # =====================================
        # ====== BARU ======
        # KONDISI MENANG
        # =====================================

        if score >= goal:

            finish = True

            window.blit(
                win_text,
                (200, 200)
            )

        # =====================================
        # MENAMPILKAN SKOR
        # =====================================

        text = font2.render(
            "Score: " + str(score),
            True,
            (255, 255, 255)
        )

        window.blit(text, (10, 20))

        # =====================================
        # MENAMPILKAN MISS
        # =====================================

        text_lose = font2.render(
            "Missed: " + str(lost),
            True,
            (255, 255, 255)
        )

        window.blit(
            text_lose,
            (10, 50)
        )

        display.update()

    # =====================================
    # ====== BARU ======
    # RESTART GAME
    # =====================================

    else:

        finish = False

        score = 0

        lost = 0

        # Hapus semua peluru
        for b in bullets:
            b.kill()

        # Hapus semua musuh
        for m in monsters:
            m.kill()

        # Tunggu 3 detik
        time.delay(3000)

        # Membuat musuh baru
        for i in range(1, 6):

            monster = Enemy(
                img_enemy,
                randint(80, win_width - 80),
                -40,
                80,
                50,
                randint(1, 5)
            )

            monsters.add(monster)

    # Delay game
    time.delay(50)