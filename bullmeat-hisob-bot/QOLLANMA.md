# Bull Meat hisob boti: foydalanish tartibi

Botlar ikkita:
- **Filial boti:** xodimlar uchun, hisobot kiritiladi.
- **Rahbar boti:** siz va hisobchi uchun, hamma hisobotlar shu yerga keladi.

Quyidagi tartib yangi versiya uchun (sana tanlash va "umumiy savdo" bor versiya).

---

## A. XODIMLAR UCHUN
Bu bo'limni nusxalab, xodimlarga Telegram'da yuborsangiz bo'ladi.

**Bir marta qilinadi: ulanish**
1. Filial botini oching va **/start** bosing.
2. Rahbar bergan **filial parolini** yozing.
3. "✅ Siz ... filialiga ulandingiz" chiqadi. Boshqa parol so'ralmaydi.

**Har kuni, kun oxirida (23:30 gacha)**
1. **📝 Kunlik hisobot** tugmasini bosing.
2. Bot o'tkazib yuborilgan kunni so'rasa, ro'yxatdan sanani tanlang. Bugungi hisobot uchun **📅 Bugun** ni tanlang.
3. Bot 4 ta savol beradi:
   - **1/4 Umumiy savdo:** naqd, terminal va Click **hammasi birga** necha pul.
   - **2/4 Shundan terminal:** kartadan tushgani. Bo'lmasa **0**.
   - **3/4 Shundan Click / online:** bo'lmasa **0**.
   - **4/4 Xarajat:** bo'lmasa **0**. Xarajat bo'lsa, bot nimaga ketganini so'raydi (masalan: gaz, paket, ish haqi).
4. Bot hammasini ko'rsatadi. Tekshirib, **✅ Tasdiqlash** ni bosing.

**Summani qanday yozish mumkin:** `2500000`, `2 500 000`, `2,5 mln`, `800 ming`. Hammasi to'g'ri.

**Misol:** bugun jami 5 mln savdo bo'ldi. Shundan 1,5 mln terminal, 500 ming Click, 200 ming paketga ketdi.
→ 1/4: `5 mln` · 2/4: `1,5 mln` · 3/4: `500 ming` · 4/4: `200 ming` · izoh: `paket`

**Qoidalar:**
- ❗ **Kuniga BITTA hisobot.** Bir kunga ikki marta kiritsangiz, ikkalasi qo'shilib ketadi.
- **Tasdiqlashdan oldin xato qilsangiz:** **❌ Bekor qilish** ni bosing va qaytadan boshlang.
- **Tasdiqlagandan keyin xato topsangiz:** o'zingiz qayta kiritmang. Rahbarga ayting, u xato hisobotni bekor qiladi, keyin o'sha kunni qaytadan kiritasiz.
- **Bir kun o'tkazib yuborilgan bo'lsa:** ertasi kuni **📝 Kunlik hisobot** bosganda bot o'sha sanani o'zi taklif qiladi. Oxirgi 10 kun ichidagisini kiritish mumkin.
- **📊 Mening hisobim:** filialning jami savdosini, qo'ldagi naqd pulni va topshirilmagan kunlarni ko'rsatadi.

---

## B. RAHBAR UCHUN

**Bir marta: ulanish.** Rahbar botida **/start** bosing va rahbar parolini yozing. Hisobchi ham shu yo'l bilan ulanadi.

**Hisobot kelganda**
Har bir hisobot darhol xabar bo'lib keladi. Hisobot kechikib kiritilgan bo'lsa, "⚠️ Kechikib kiritildi: 15.12" deb yoziladi. Hisobot xato bo'lsa, xabar ostidagi **↩️ Bu hisobotni bekor qilish** ni bosing va xodimga qayta kiritishni ayting.

**Tugmalar**

| Tugma | Nima uchun |
|---|---|
| 📅 **Bugun** | Bugungi savdo. Kim hisobot bermagani va oldingi kunlardan kim qarzdorligi |
| 📊 **Umumiy hisob** | Har bir filial va hammasining jami (oxirgi "Qayta boshlash"dan beri) |
| 🏪 **Filiallar** | Bitta filialni batafsil ko'rish. 📋 Yozuvlar (xatosini bekor qilish), 👥 Xodimlar (ishdan ketganni o'chirish) |
| 💵 **Pul oldim** | Filialdan naqd pul olganingizda summani yozasiz. Filial qoldig'idan ayiriladi |
| 🔄 **Qayta boshlash** | Davrni yopish (masalan, oy oxirida). Yakuniy hisobot keladi va hisob 0 dan boshlanadi. Eski yozuvlar bazada saqlanib qoladi |

**Qanday hisoblanadi**
- **Umumiy savdo:** xodim kiritgan son.
- **Shundan naqd** = umumiy − terminal − Click.
- **Filialdagi naqd qoldiq** = naqd − xarajat − siz olgan pul. Terminal va Click bankka tushadi, shuning uchun qoldiqqa kirmaydi.

**Kunlik tartib (tavsiya)**
1. **23:30:** bot hisobot bermagan filiallarga eslatma yuboradi, sizga esa ularning ro'yxati keladi.
2. **Ertalab:** **📅 Bugun** ni bosing. "Oldingi kunlardan topshirilmaganlar" bo'lsa, o'sha filialga qo'ng'iroq qiling.
3. **Pul olganingizda:** o'sha zahoti **💵 Pul oldim** ga kiriting, aks holda qoldiq noto'g'ri chiqadi.
4. **Oy oxirida:** **🔄 Qayta boshlash**.

**Xodim ishdan ketsa:** 🏪 Filiallar → filial → 👥 Xodimlar → 🗑. Kerak bo'lsa, filial parolini ham o'zgartiring.
**Muhim:** server papkasidagi `data/hisob.db` faylining nusxasini haftada bir marta oling. Hamma hisobot shu faylda saqlanadi.
