# 🏦 BinFinans - Yapay Zeka Destekli Kredi Risk Analiz Sistemi

## 📌 Proje Hakkında

BinFinans, müşterilerin finansal verilerini analiz ederek kredi risk skorunu tahmin eden yapay zeka destekli bir finans teknolojisi (FinTech) projesidir.

Sistem, kullanıcı tarafından girilen finansal bilgileri makine öğrenmesi modeli ile değerlendirerek kredi skorunu, risk grubunu ve kredi onay ihtimalini hesaplamaktadır.

Proje; ASP.NET Core, FastAPI, XGBoost ve Ubuntu Server teknolojileri kullanılarak geliştirilmiştir.

---

# 🚀 Kullanılan Teknolojiler

## Backend

* ASP.NET Core Web API (.NET 6)
* REST API
* HttpClient

## Yapay Zeka Servisi

* Python
* FastAPI
* Pandas
* Scikit-Learn
* XGBoost
* Joblib

## Frontend

* HTML5
* CSS3
* Bootstrap 5
* JavaScript (Vanilla JS)

## Sunucu

* Ubuntu Server
* Nginx
* tmux

---

# 🏗 Sistem Mimarisi

```text
Kullanıcı
    │
    ▼
Frontend (HTML/CSS/JS)
    │
    ▼
ASP.NET Core API
    │
    ▼
FastAPI ML Service
    │
    ▼
XGBoost Modeli
    │
    ▼
Kredi Risk Tahmini
```

---

# 📊 Kullanılan Özellikler

Model aşağıdaki finansal değişkenleri kullanmaktadır:

| Özellik               | Açıklama                         |
| --------------------- | -------------------------------- |
| Yas                   | Müşteri yaşı                     |
| Meslek                | Meslek grubu                     |
| Gelir_Tipi            | Gelir kaynağı                    |
| Kredi_Karti_Limiti_TL | Toplam kredi kartı limiti        |
| Limit_Kullanim_Orani  | Kullanılan limit oranı           |
| Aylik_Odeme_Yuzdesi   | Borç ödeme yüzdesi               |
| Gecikme_Gun_Sayisi    | Son 1 yıldaki gecikme gün sayısı |

---

# 🤖 Makine Öğrenmesi Modeli

Projede XGBoost Regressor algoritması kullanılmıştır.

## Eğitim Süreci

1. Veri seti okunur.
2. Kategorik değişkenler encode edilir.
3. Eğitim ve test verileri ayrılır.
4. XGBoost modeli eğitilir.
5. Model performansı ölçülür.
6. Model .pkl formatında kaydedilir.

## Kullanılan Performans Metrikleri

* R² Score
* MAE (Mean Absolute Error)
* MSE (Mean Squared Error)

---

# 📁 Proje Yapısı

```text
credit-risk-project
│
├── backend
│   └── BinFinans.Api
│
├── frontend
│   └── index.html
│
├── ml-service
│   ├── ml_api.py
│   └── ml_xgboost.py
│
├── model
│   ├── bin_finans_model.pkl
│   ├── encoder_meslek.pkl
│   ├── encoder_gelir.pkl
│   └── features.pkl
│
└── data
    └── turkiye_2026_bankacilik_verisi.csv

```

---

# ⚙️ Kurulum

## 1. Repository Klonla

```bash
git clone https://github.com/yakupcag/credit-risk-project.git
cd credit-risk-project
```

---

## 2. ML Servisini Çalıştır

```bash
cd ml-service

python -m venv venv

source venv/bin/activate

pip install -r requirements.txt

uvicorn ml_api:app --host 0.0.0.0 --port 8000
```

---

## 3. ASP.NET API Çalıştır

```bash
cd backend/BinFinans.Api/BinFinans.Api

dotnet restore

dotnet run --urls=http://0.0.0.0:7167
```

---

## 4. Frontend

Frontend dosyaları Nginx üzerinden yayınlanmaktadır.

```bash
sudo cp -r frontend/* /var/www/html/
sudo systemctl restart nginx
```

---

# 🌐 API Endpointleri

## Kredi Tahmini

```http
POST /api/Prediction
```

Örnek İstek:

```json
{
  "yas": 30,
  "meslek": "Beyaz_Yaka_Uzman",
  "gelir_Tipi": "Maasli",
  "kredi_Karti_Limiti_TL": 75000,
  "limit_Kullanim_Orani": 35,
  "aylik_Odeme_Yuzdesi": 95,
  "gecikme_Gun_Sayisi": 2
}
```

Örnek Cevap:

```json
{
  "credit_score": 87.45,
  "risk_group": "Düşük Risk",
  "approval_probability": "Yüksek"
}
```

---

# 🔒 Veri Doğrulama

Sistem aşağıdaki kuralları uygular:

* Yaş: 18 - 100
* Kart Limiti: 0 - 1.000.000 TL
* Limit Kullanım Oranı: 0 - 100
* Borç Ödeme Disiplini: 0 - 100
* Gecikme Gün Sayısı: 0 - 365

Hem Frontend hem Backend tarafında doğrulama yapılmaktadır.


# 👨‍💻 Geliştiriciler

Yakup Cağ

Bilgisayar Mühendisliği Bitirme Projesi

2026
