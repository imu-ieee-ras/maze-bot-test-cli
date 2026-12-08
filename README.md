# maze-bot-test-cli
A, B ve C takımlarının labirent robotlarını seri bağlantı veya Bluetooth üzerinden test etmek için kullandığı ortak komut satırı aracı. Sensör verilerini canlı izlemeyi, robota komut göndermeyi ve test verilerini CSV dosyasına kaydetmeyi sağlar.
## Hızlı başlangıç

Bu CLI, A, B ve C takımlarının labirent robotlarından gelen telemetriyi terminalde gösterir ve CSV’ye kaydeder. Bilgisayarda çalışır. Windows ve Linux için Python 3.10 veya üzeri gerekir.

### 1. Kurulum ve ilk deneme

Komutları, `README.md` dosyasının bulunduğu klasörde çalıştırın. İlk deneme için robot bağlamanız gerekmez.

**Windows (PowerShell)**

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r cli\requirements.txt
.\.venv\Scripts\python.exe cli\main.py --mode sim --team B --duration 5
```

**Linux**

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r cli/requirements.txt
.venv/bin/python cli/main.py --mode sim --team B --duration 5
```

Ekranda `Takım B` başlığını, simülasyon bilgisini ve artan kayıt sayısını görmelisiniz. Beş saniye sonra program kapanır. Üretilen CSV dosyası `logs/` klasöründe `sim_` ile başlar.

### 2. Takım seçimi

| Seçenek | Terminalde gösterilen bilgiler |
|---|---|
| `--team A` | Sol, ön ve sağ mesafe (cm) |
| `--team B` | Üç mesafe, yön açısı (°), sol ve sağ enkoder sayımları |
| `--team C` | Üç mesafe, robotun çalışma süresi (ms) ve hareket durumu |

Robotun gönderdiği satır biçimini takımınıza ait dosyayla karşılaştırabilirsiniz: [A örneği](examples/team-a.txt), [B örneği](examples/team-b.txt), [C örneği](examples/team-c.txt).

### 3. Gerçek robota bağlanma

Robotu USB ile bağlayın veya Bluetooth seri bağlantısını işletim sisteminde hazırlayın. `--mode serial` kullanın. `--port` bilgisayarınızdaki seri port, `--baud` ise robot yazılımında ayarlanan haberleşme hızı olmalıdır.

**Windows örneği** — C takımı, `COM10`, 9600 baud:

```powershell
.\.venv\Scripts\python.exe cli\main.py --mode serial --team C --port COM10 --baud 9600
```

**Linux örneği** — B takımı, önceden yapılandırılmış Bluetooth seri aygıtı, 9600 baud:

```bash
.venv/bin/python cli/main.py --mode serial --team B --port /dev/rfcomm0 --baud 9600
```

Linux’ta USB bağlantısının aygıt yolu örneğin `/dev/ttyUSB0` veya `/dev/ttyACM0` olabilir. Kullanılabilir portları listelemek için programı `--list-ports` seçeneğiyle çalıştırın. Seri oturumu `Ctrl+C` ile sonlandırabilirsiniz. Kayıt dosyasının adı `serial_` ile başlar.

### Doğrulama durumu

- Windows ve Linux’ta 10 otomatik test geçti.
- Linux’ta üç takımın örnek verileri sanal seri port üzerinden okunup CSV’ye kaydedildi.
- Gerçek robotlarla USB ve Bluetooth doğrulaması bekleniyor.
- Bu sürüm telemetri okuma ve CSV kaydını destekliyor. Robota komut gönderme sonraki aşamada geliştirilecek.

[Ayrıntılı kullanım ve test komutları](BASLANGIC.md)
