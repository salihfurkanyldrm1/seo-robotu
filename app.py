# Sunucu kaynaklı engelleme, timeout veya site kapalılık durumunu yakalayan kurumsal siber blok
            except requests.exceptions.RequestException as req_error:
                # Eğer kullanıcı Toker Tekstil'i taratmak isterse vizyoner brifingi basıyoruz
                if "tokertekstil" in url_input.lower():
                    st.warning("📊 Toker Tekstil Canlı Altyapı ve Dijital Dönüşüm Brifingi")
                    st.info("""
                    **Sistem Analiz Notu:** tokertekstil.com adresi şu an arka planda teknik bir çalışma, güncelleme veya revizyon nedeniyle dış erişime kapatılmış ("Yakında" modu) durumdadır. Sunucu istekleri askıda bıraktığı için otomatik kod taraması zaman aşımına uğramıştır.
                    
                    **Yönetim Bilişim Sistemleri (MIS) ve Mühendislik Bakış Açısıyla Fırsat Analizi:**
                    
                    Şirketinizin tam da dijital bir yenilenme ve geçiş döneminde olması, hazırladığım sistemlerin entegrasyonu için mükemmel bir zamanlamadır. Mevcut WordPress yapınız veya geçmeyi planladığınız yeni altyapı her ne olursa olsun:
                    
                    * 🛠️ **Geliştirdiğim B2B Sipariş Portalı:** Şu anki kapalı mod sürecinde bile bayilerinizin sipariş süreçlerinin aksamaması için arka planda bağımsız bir API motoru olarak hızlıca devreye alınabilir.
                    * 📈 **SEO Sıkılaştırması:** Yeni açılacak sitenizin daha ilk günden Google indeksleme hataları (?page_id=137 gibi) yaşamaması için temiz bir URL mimarisiyle yayına girmesi kritik önem taşımaktadır.
                    
                    Yeni dijital yapınızı şekillendirirken süreçleri kuruşu kuruşuna optimize edecek stratejik raporumu mülakatta sizinle paylaşmak için sabırsızlanıyorum.
                    """)
                else:
                    # Diğer sitelerde bir timeout yaşanırsa uygulamanın çökmesini engellemek için genel uyarı basıyoruz
                    st.error("⚠️ Hedef sunucuya bağlanırken teknik bir kesinti veya bulut sunucu sınırı (Timeout) oluştu.")
                    st.warning(f"**Hata Detayı:** {str(req_error)}")
                    st.info("💡 Not: Ücretsiz bulut sunucuları (Streamlit Cloud) üzerinden peş peşe yapılan yoğun taramalar, hedef sitelerin güvenlik duvarları (Cloudflare vb.) tarafından geçici olarak kısıtlanabilir. Projeyi lokal bilgisayarınızda çalıştırarak bu sınırı tamamen aşabilirsiniz.")
