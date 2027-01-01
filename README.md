# KZ_SCRATCHER

**KZ_SCRATCHER**, yapay zekâ destekli bir Scratch 3 oyun oluşturma projesidir. Kullanıcının yazdığı oyun fikrini analiz ederek oyun planı oluşturmayı, karakterleri hazırlamayı ve sonucu Scratch `.sb3` proje dosyasına dönüştürmeyi amaçlar.

Proje, yerel yapay zekâ modeli olarak **Ollama** kullanır. Böylece yapay zekâ işlemleri için harici API anahtarı gerekmez.

## ✨ Özellikler

- Yerel yapay zekâ desteği (Ollama).
- Doğal dille oyun fikri oluşturma.
- Oyun karakterlerini ve sahnelerini planlama.
- Karakterler için kostüm ve görsel oluşturma.
- Wikimedia Commons üzerinden uygun lisanslı görsel arama.
- Scratch bloklarını programatik olarak oluşturma.
- Oluşturulan projeleri doğrulama.
- Scratch 3 `.sb3` formatında çıktı alma.
- Tkinter tabanlı masaüstü arayüzü.

## 🖥️ Gereksinimler

- Windows 10 veya Windows 11
- Python 3.12 veya üzeri
- Ollama
- İnternet bağlantısı (Wikimedia Commons görsel araması için)

## 📦 Kurulum

### 1. Projeyi indir

GitHub üzerinden projeyi ZIP olarak indirebilir veya Git ile klonlayabilirsin:

```bash
git clone https://github.com/thebest-sc/KZ_SCRATCHER.git
```

Ardından proje klasörüne gir:

```bash
cd KZ_SCRATCHER
```

### 2. Gerekli Python paketlerini yükle

```bash
python -m pip install -r requirements.txt
```

### 3. Ollama'yı kur

Ollama'nın resmî web sitesinden indir:

https://ollama.com/

Ardından terminali açıp modeli indir:

```bash
ollama pull qwen2.5:3b
```

### 4. Uygulamayı başlat

```bash
python main.py
```

## 🎮 Nasıl Kullanılır?

1. KZ_SCRATCHER uygulamasını başlat.
2. Oyun oluşturma alanına istediğin oyunu tarif et.
3. Örneğin:

```text
Deltarune tarzında bir RPG oyunu oluştur.
Oyunda bir ana karakter, düşmanlar ve bir boss bulunsun.
Diyalog sistemi ve farklı sahneler olsun.
```

4. Yapay zekânın oyun fikrini analiz etmesini bekle.
5. Oyun planının oluşturulmasını bekle.
6. Proje oluşturma ve doğrulama işlemlerinin tamamlanmasını bekle.
7. Oluşturulan `.sb3` dosyasını Scratch 3 üzerinden aç.

## 📁 Proje Yapısı

```text
KZ_SCRATCHER/
│
├── main.py
├── config.py
├── requirements.txt
├── README.md
│
├── core/
│   ├── ai_brain.py
│   ├── planner.py
│   └── task_manager.py
│
├── game/
│   ├── game_spec.py
│   └── game_planner.py
│
├── sprites/
│   ├── costume_manager.py
│   ├── sprite_manager.py
│   └── sprite_library.py
│
├── asset_search/
│   ├── __init__.py
│   └── search_engine.py
│
├── assets/
│   └── asset_manager.py
│
├── blocks/
│   ├── block_builder.py
│   └── block_validator.py
│
├── project/
│   ├── sb3_writer.py
│   ├── project_builder.py
│   └── project_validator.py
│
├── interface/
│   └── window.py
│
├── testing/
│   └── project_tester.py
│
├── tests/
│   └── test_project.py
│
├── data/
└── output/
```

## 🧪 Test Etme

Projenin temel kontrollerini çalıştırmak için:

```bash
python main.py --check
```

Testleri çalıştırmak için:

```bash
python main.py --test
```

Python dosyalarının sözdizimini kontrol etmek için:

```bash
python -m compileall .
```

## 📂 Çıktılar

Oluşturulan Scratch projeleri `output/` klasörüne kaydedilir.

Scratch proje dosyaları `.sb3` uzantısına sahiptir.

Bu dosyaları Scratch 3 editöründe açabilirsin:

https://scratch.mit.edu/projects/editor/

## 🧠 Yapay Zekâ

KZ_SCRATCHER, Ollama üzerinden yerel olarak çalışan `qwen2.5:3b` modelini kullanacak şekilde yapılandırılmıştır.

Model ayarları `config.py` dosyasından değiştirilebilir.

Varsayılan Ollama adresi:

```text
http://localhost:11434/api/chat
```

Varsayılan model:

```text
qwen2.5:3b
```

## ⚠️ Bilinen Sınırlamalar

- Oluşturulan oyunların karmaşıklığı kullanılan yapay zekâ modeline bağlıdır.
- Her Scratch özelliğinin henüz desteklenmesi garanti değildir.
- Proje doğrulama testlerinden geçse bile Scratch editöründe tüm davranışların doğru çalışması garanti değildir.
- Görsel araması Wikimedia Commons ile sınırlıdır.
- Harici görsellerin lisans ve kullanım koşulları ayrıca kontrol edilmelidir.

## 📜 Lisans

Bu proje henüz bir açık kaynak lisansı altında yayımlanmamıştır.

---

**KZ_SCRATCHER**  
*Turn your ideas into Scratch games.*
