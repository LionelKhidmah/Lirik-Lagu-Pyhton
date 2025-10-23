import time 

def animate_line(text, delay=0.04):
    for c in text:
        print(c, end='', flush=True)
        time.sleep(delay)
    print()

lyrics = [
    ("Aku mau cari jalan tengah", 0.0),
    ("Buat kamu apa yang nggak bisa", 0.3),
    ("Ajak kamu ke angkasa", 0.3),
    ("Go to the moon kita berdansa", 0.3),
    ("Aku wish you the best", 0.3),
    ("Kamu yang the best", 0.3),
    ("Kata mamaku", 0.3),
    ("Masih muda banyak waktu", 0.3),
]

start_time = time.time()
for line, lyrics_time in lyrics:
    while time.time() - start_time < lyrics_time:
        time.sleep(0.1)
    animate_line(line, delay= 0.04)

    