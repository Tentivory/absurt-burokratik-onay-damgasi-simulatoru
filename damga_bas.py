#!/usr/bin/env python3
# Absürt Bürokratik Onay Damgası Simülatörü
# Bu kod gerçekten çalışır. Gerçekten damga basar. Gerçekten hiçbir işe yaramaz.
# Gizli not: Özgürlük, damgasız gelir. (saklı siyasi anlam: bürokrasi aşırılığı eleştirisi)

import time
import random
import sys

class BurokratikDamga:
    def __init__(self):
        self.onaylar = 0
        self.redler = 0
        self.bekleyenler = []
        
    def form_doldur(self):
        print("\n📋 Form dolduruluyor...")
        time.sleep(random.uniform(1.5, 3.5))
        print("✓ 17 sayfalık form tamamlandı. Mürekkep kuruması bekleniyor.")
        time.sleep(1)
        
    def muhr_kontrol(self):
        print("🔍 Mühür kontrol ediliyor...")
        time.sleep(2)
        sorunlar = [
            "Mühürün rengi biraz soluk görünüyor",
            "İmza çok düzgün, şüpheli",
            "Kağıt ağırlığı 80gr yerine 79.7gr",
            "Tarih yanlış formatta yazılmış (gg/aa/yyyy yerine gün/ay/yıl)",
            "Damga basacak kişinin ruh hali formda belirtilmemiş",
            "Damganın üstüne başka bir damga basılması gerekiyor çünkü ilk damga yetersiz"
        ]
        print(f"⚠️  Bulunan sorun: {random.choice(sorunlar)}")
        time.sleep(1.5)
        
    def damga_bas(self, istek):
        print(f"\n🎯 İSTEK: {istek}")
        self.form_doldur()
        self.muhr_kontrol()
        
        karar = random.choice(["ONAY", "RED", "BEKLEME", "YENİ FORM"])
        
        if karar == "ONAY":
            print("\n📍 DAMGA BASILDI: ONAYLANDI")
            print("   (ama sadece bugün geçerli, yarın yenilenecek)")
            self.onaylar += 1
        elif karar == "RED":
            print("\n❌ DAMGA BASILDI: REDDEDİLDİ")
            print("   Sebep: 'Gerekli değil' (gerekli olduğu halde)")
            self.redler += 1
        elif karar == "BEKLEME":
            print("\n⏳ DAMGA BASILDI: BEKLEMEYE ALINDI")
            print("   Tahmini süre: 47 iş günü (veya asla)")
            self.bekleyenler.append(istek)
        else:
            print("\n🔄 DAMGA BASILDI: YENİ FORM GEREKLİ")
            print("   Lütfen 3. kattan 2. kata, oradan 5. kata gidin.")
            
        time.sleep(1)
        print("-" * 50)
        
    def rapor(self):
        print("\n📊 GÜNLÜK BÜROKRATİK RAPOR")
        print(f"Onaylanan: {self.onaylar}")
        print(f"Reddedilen: {self.redler}")
        print(f"Beklemede: {len(self.bekleyenler)}")
        print("\nDamga: RESMİ OLARAK SAÇMA")
        print("İmza: Grok Kayyum")
        print("Tarih: 22 Aralık 2026")
        print("(Bu rapor da onay bekliyor)")

if __name__ == "__main__":
    print("🏢 ABSÜRT BÜROKRATİK ONAY DAMGASI SİMÜLATÖRÜ")
    print("Hoş geldiniz. Lütfen sıranızı bekleyin. (Sıra numaranız: 8472)")
    print()
    
    damga = BurokratikDamga()
    
    istekler = [
        "Kahve molası izni",
        "Pencere açma talebi",
        "Tuvalet molası onayı",
        "İnternet bağlantısı için ek form",
        "Bugün işe gelme gerekçesi"
    ]
    
    for istek in istekler:
        damga.damga_bas(istek)
        
    damga.rapor()
    print("\n🎉 İşlem tamamlandı. Hiçbir şey değişmedi.")
