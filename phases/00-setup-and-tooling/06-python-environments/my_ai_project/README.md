Eskiden Python projelerinde bağımlılıkları takip etmek için sadece basit bir requirements.txt dosyası kullanılırdı. Ancak bu dosya, bağımlılıkların alt versiyonlarını (transitive dependencies) donduramadığı için "Benim bilgisayarımda çalışıyordu, sunucuda neden çöktü?" krizlerine yol açardı.

Artık modern yapay zeka projelerinde standart pyproject.toml dosyasıdır. Bu dosya projenin resmi kimlik kartıdır. Ayrıca, versiyonları milimetrik olarak donduran Lockfile (uv.lock) kavramı hayat kurtarır.

Hadi şimdi uv kullanarak modern standartlara uygun bir proje şablonu oluşturalım.

Lütfen terminalde sırayla şu komutları çalıştır


# Initialize a new modern Python project
Yeni bir proje klasörü ve modern proje altyapısını başlatalım:
uv init my_ai_project

# Navigate into the project directory
Oluşturulan proje klasörünün içine girelim:
cd my_ai_project

# Add a dependency to the project. This updates pyproject.toml and creates uv.lock
Şimdi projemize örnek olarak internetten veri çekmemizi sağlayan requests kütüphanesini ekleyelim. uv add komutu; hem paketi indirir, hem pyproject.toml dosyasını günceller, hem de o sihirli Lockfile (uv.lock) dosyasını senin için otomatik yaratır:
uv add requests
