# Market Manager AI

Streamlit, SQLite ve Ollama ile çalışan yerel market yönetimi prototipi.

## Özellikler

- Ürün ekleme ve stok görüntüleme
- Satış kaydı ve otomatik stok düşümü
- Düşük stok listesi ve satış geçmişi
- Ollama ile stok ve satış verileri hakkında Türkçe soru sorma

İlk açılışta örnek ürünler oluşturulur. AI asistanı kayıtları değiştirmez.

## Windows kurulumu

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
ollama pull qwen2.5:3b
ollama serve
```

Ollama zaten çalışıyorsa tekrar başlatmayın. Başka bir terminalde

```powershell
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Model ve Ollama adresi arayüzden değiştirilebilir. AI sorusu gönderildiğinde ürünler ve son 20 satış yapılandırılan adrese iletilir. Yalnızca güvendiğiniz adresleri kullanın.

## Test

```powershell
.\.venv\Scripts\python.exe -m unittest discover -v
```
