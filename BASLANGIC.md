# Maze robot test CLI · A, B ve C

Python 3.10 veya üstü ile repo kökünden çalıştırın. Windows’ta ilk kurulum için:
~~~powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r cli/requirements.txt
~~~

Hazır sanal ortamınız varsa aşağıdaki komutlarla devam edin:
~~~powershell
.\.venv\Scripts\python.exe -m unittest discover -s cli -v
.\.venv\Scripts\python.exe cli/main.py --mode sim --team B --duration 5
~~~

Takımı --team A, --team B veya --team C ile seçin. Varsayılan C’dir. Simülasyon sentetik veri üretir. Örnek biçimler examples/ içindedir. Gerçek robot için kendi port ve baud değerlerinizi kullanın:
~~~powershell
.\.venv\Scripts\python.exe cli/main.py --list-ports
.\.venv\Scripts\python.exe cli/main.py --mode serial --team B --port COM10 --baud 9600
~~~

| Takım | Mesafeler dışındaki bilgiler |
|---|---|
| A | Üç mesafe (cm) |
| B | Yaw (derece), sol ve sağ enkoder (sayım) |
| C | Robot zamanı (ms) ve hareket durumu. 400 özel değeri yankı alınamadığını belirtir. |

Her oturum logs/ altında yeni bir CSV oluşturur. Kabul edilen satırlarda ham metin ve takım saklanır. Geçersiz mesafe satırı reddedilir. B’nin Yaw veya Ticks alanı eksik ya da bozuksa ilgili sütunlar boş kalır, mesafeler korunur ve warning sütununa açıklama yazılır. source=sim simülasyonu, source=serial gerçek seri port girişini belirtir. Komut gönderme bir sonraki geliştirme aşamasıdır.
