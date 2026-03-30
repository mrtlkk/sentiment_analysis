# 🛍️ Trendyol Yorum Duygu Analizi

Bu proje, Trendyol ürün yorumlarını analiz ederek metinlerin duygu sınıfını tahmin eden bir NLP uygulamasıdır.  
Model, kullanıcı yorumlarını **Negatif**, **Pozitif** ve **Nötr** olarak sınıflandırır.

## 🚀 Canlı Demo
👉 https://huggingface.co/spaces/mrtllk/comment_analysis

---

## 🧠 Model Yaklaşımı

Proje, klasik ama güçlü bir NLP pipeline üzerine kurulmuştur:

- **TF-IDF Vectorization (Unigram + Bigram)**
- **Logistic Regression**
- **Class Imbalance Handling (class_weight="balanced")**

Veri setinde bulunan sınıf dengesizliği, modelin azınlık sınıfı öğrenmesini zorlaştırdığı için özel olarak ele alınmıştır.

---

## 📊 Model Performansı

Validation sonuçları:

- **Accuracy:** ~0.89  
- **Macro F1 Score:** ~0.82  
- **Class 2 (Nötr) Recall:** ~0.73  

> Class weighting uygulanarak azınlık sınıf performansı önemli ölçüde artırılmıştır.

---

## 🖥️ Uygulama

Model, Gradio kullanılarak basit bir web arayüzü ile sunulmuştur.

Özellikler:
- Gerçek zamanlı yorum analizi
- Kullanıcı dostu arayüz
- Confidence (olasılık) gösterimi

---

## 🛠️ Kullanılan Teknolojiler

- Python  
- Scikit-learn  
- Gradio  
- Hugging Face Spaces  

---

## 📁 Proje Yapısı
