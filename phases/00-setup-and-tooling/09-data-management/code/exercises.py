import time
import os
from datasets import load_dataset

print("=== EXERCISE 1: GLUE/MRPC Verisini Yükle ===")
# Load the MRPC config of the GLUE dataset
ds_glue = load_dataset("glue", "mrpc", split="train")

for i in range(5):
    print(f"Satır {i+1}: {ds_glue[i]}")

print("\n=== EXERCISE 2: C4 Verisini 10 Saniye Stream Et ===")
# Devasa C4 verisini diske indirmeden (Streaming) okuyoruz
print("C4 akışına bağlanılıyor... (Birkaç saniye sürebilir)")
ds_c4 = load_dataset("allenai/c4", "en", split="train", streaming=True)

start_time = time.time()
count = 0
for example in ds_c4:
    count += 1
    # Check if 10 seconds have passed
    if time.time() - start_time >= 10.0:
        break
print(f"Tam olarak 10 saniyede {count:,} adet satır işlendi!")

print("\n=== EXERCISE 3: Parquet vs CSV Boyut Kıyaslaması ===")
ds_glue.to_csv("test.csv")
ds_glue.to_parquet("test.parquet")

csv_size = os.path.getsize("test.csv")
parquet_size = os.path.getsize("test.parquet")
print(f"CSV Boyutu:     {csv_size:,} bytes")
print(f"Parquet Boyutu: {parquet_size:,} bytes")
print(f"Tasarruf: Parquet {csv_size / parquet_size:.2f} kat daha küçük!")

# Temizlik
os.remove("test.csv")
os.remove("test.parquet")

print("\n=== EXERCISE 4: 70/15/15 Veri Bölme (Train/Val/Test) ===")
# Önce %30'u koparıp (Val+Test) için ayırıyoruz
split1 = ds_glue.train_test_split(test_size=0.30, seed=42)
train_ds = split1["train"]

# Kalan %30'luk parçayı da tam ortadan ikiye (%50 - %50) bölüyoruz
split2 = split1["test"].train_test_split(test_size=0.50, seed=42)
val_ds = split2["train"]
test_ds = split2["test"]

total = len(train_ds) + len(val_ds) + len(test_ds)
print(f"Toplam Satır: {total}")
print(f"Train (Hedef %70): {len(train_ds)} satır -> Gerçekleşen: %{len(train_ds)/total*100:.1f}")
print(f"Val   (Hedef %15): {len(val_ds)} satır -> Gerçekleşen: %{len(val_ds)/total*100:.1f}")
print(f"Test  (Hedef %15): {len(test_ds)} satır -> Gerçekleşen: %{len(test_ds)/total*100:.1f}")
