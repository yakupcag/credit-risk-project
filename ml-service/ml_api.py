from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
import pandas as pd
import joblib


app = FastAPI(
    title="BinFinans ML Service",
    description="Cloud tabanlı yapay zeka destekli müşteri kredi risk tahmin servisi",
    version="1.0.0"
)

model = joblib.load("../model/bin_finans_model.pkl")
le_meslek = joblib.load("../model/encoder_meslek.pkl")
le_gelir = joblib.load("../model/encoder_gelir.pkl")
features = joblib.load("../model/features.pkl")

class Musteri(BaseModel):
    yas: int = Field(..., ge=18, le=100)
    meslek: str
    gelir_Tipi: str
    kredi_Karti_Limiti_TL: float = Field(..., ge=0, le=1000000)
    limit_Kullanim_Orani: float = Field(..., ge=0, le=100)
    aylik_Odeme_Yuzdesi: float = Field(..., ge=0, le=100)
    gecikme_Gun_Sayisi: int = Field(..., ge=0, le=365)


def risk_grubu_hesapla(skor: float) -> str:
    if skor >= 80:
        return "Düşük Risk"
    elif skor >= 60:
        return "Orta Risk"
    else:
        return "Yüksek Risk"


def onay_ihtimali_hesapla(skor: float) -> str:
    if skor >= 80:
        return "Yüksek"
    elif skor >= 60:
        return "Orta"
    else:
        return "Düşük"


@app.get("/")
def home():
    return {
        "message": "BinFinans ML Service çalışıyor.",
        "docs": "/docs"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "model": "loaded"
    }


@app.post("/predict")
def predict_score(data: Musteri):
    try:
        input_data = {
            "Yas": data.yas,
            "Meslek": data.meslek,
            "Gelir_Tipi": data.gelir_Tipi,
            "Kredi_Karti_Limiti_TL": data.kredi_Karti_Limiti_TL,
            "Limit_Kullanim_Orani": data.limit_Kullanim_Orani,
            "Aylik_Odeme_Yuzdesi": data.aylik_Odeme_Yuzdesi,
            "Gecikme_Gun_Sayisi": data.gecikme_Gun_Sayisi
        }

        df_input = pd.DataFrame([input_data])

        if df_input["Meslek"].iloc[0] not in le_meslek.classes_:
            raise HTTPException(
                status_code=400,
                detail=f"Geçersiz Meslek değeri. Kabul edilen değerler: {list(le_meslek.classes_)}"
            )

        if df_input["Gelir_Tipi"].iloc[0] not in le_gelir.classes_:
            raise HTTPException(
                status_code=400,
                detail=f"Geçersiz Gelir_Tipi değeri. Kabul edilen değerler: {list(le_gelir.classes_)}"
            )

        df_input["Meslek"] = le_meslek.transform(df_input["Meslek"])
        df_input["Gelir_Tipi"] = le_gelir.transform(df_input["Gelir_Tipi"])

        tahmin = model.predict(df_input)
        skor = round(float(tahmin[0]), 2)

        return {
            "status": "success",
            "credit_score": skor,
            "risk_group": "Düşük Risk" if skor >= 80 else "Orta Risk" if skor >= 60 else "Yüksek Risk",
            "approval_probability": "Yüksek" if skor >= 80 else "Orta" if skor >= 60 else "Düşük"
        }

    except HTTPException:
        raise

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Tahmin sırasında hata oluştu: {str(e)}"
        )