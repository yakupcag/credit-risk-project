import pandas as pd
from pathlib import Path
import joblib
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from xgboost import XGBRegressor


# 1. Veri setini oku
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "turkiye_2026_bankacilik_verisi.csv"
MODEL_DIR = BASE_DIR / "model"

MODEL_DIR.mkdir(exist_ok=True)

df = pd.read_csv(DATA_PATH)

# 2. Kullanılacak özellikler
features = [
    "Yas",
    "Meslek",
    "Gelir_Tipi",
    "Kredi_Karti_Limiti_TL",
    "Limit_Kullanim_Orani",
    "Aylik_Odeme_Yuzdesi",
    "Gecikme_Gun_Sayisi"
]

target = "Musteri_Skoru"

# 3. X ve y ayır
X = df[features].copy()
y = df[target]

# 4. Kategorik verileri encode et
le_meslek = LabelEncoder()
le_gelir = LabelEncoder()

X["Meslek"] = le_meslek.fit_transform(X["Meslek"])
X["Gelir_Tipi"] = le_gelir.fit_transform(X["Gelir_Tipi"])

# 5. Eğitim-test ayır
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# 6. Model oluştur
model = XGBRegressor(
    n_estimators=100,
    learning_rate=0.1,
    max_depth=5,
    random_state=42
)

# 7. Modeli eğit
model.fit(X_train, y_train)

# 8. Tahmin yap
y_pred = model.predict(X_test)

# 9. Performans metrikleri
r2 = r2_score(y_test, y_pred)
mae = mean_absolute_error(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)

print(f"R2 Skoru: %{r2 * 100:.2f}")
print(f"MAE: {mae:.2f}")
print(f"MSE: {mse:.2f}")

# 10. Model ve yardımcı dosyaları kaydet
joblib.dump(model, MODEL_DIR / "bin_finans_model.pkl")
joblib.dump(le_meslek, MODEL_DIR / "encoder_meslek.pkl")
joblib.dump(le_gelir, MODEL_DIR / "encoder_gelir.pkl")
joblib.dump(features, MODEL_DIR / "features.pkl")

# 11. Özellik önemlerini görselleştir
feat_importances = pd.Series(model.feature_importances_, index=X.columns)
feat_importances.nlargest(17).plot(kind='barh')
plt.title("Skoru Belirleyen En Önemli Faktörler")
plt.show()

print("Model, encoderlar ve feature listesi başarıyla kaydedildi!")