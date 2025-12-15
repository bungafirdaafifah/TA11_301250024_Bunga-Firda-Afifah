from datetime import datetime

waktu = datetime.now().strftime("%H:%M")

file = open("log.txt", "a")
file.write(f"[{waktu}] Program dijalankan\n")
file.close()

print("Log aktivitas telah ditambahkan.")