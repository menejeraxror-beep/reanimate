---
name: biznes-playbook
description: "Bull Meat (Namangan, go'sht ulgurji savdosi) uchun ish tizimi: Claude Academy use case'laridan olingan usullar asosida kontent, marketing va biznes vazifalarini bajarish. Kontent to'plami (post, Reels ssenariy, Stories, Telegram), bitta kontentni kanallarga moslash, kampaniya briefi, reklama natijalari tahlili, mijoz portretlari, raqobatchilar tahlili, brend materiallari (vizitka, narx kartochkasi, flyer), 'mening ovozimda yozish', haftalik xulosa va moliya jadvali. Foydalanuvchi kontent reja, post matni, kampaniya, reklama tahlili, raqobatchi, mijoz, brend materiali, hisobot yoki 'Academy'dagidek qil' desa ishlat. Use for content, marketing and small-business workflows for Bull Meat."
---

# Biznes playbook (Claude Academy usuli)

Bu skill Claude Academy'dagi use case'lardan olingan ish usulini foydalanuvchining biznesiga moslab qo'llaydi. Ish egasi: **Bull Meat** (Namangan, go'sht; mijozlar: restoranlar va olib sotuvchilar). Javoblar doim **o'zbek tilida, lotin yozuvida**.

## 0. Avval profilni o'qi
`references/profile.md` da Bull Meat haqidagi ma'lumot bor: brend ovozi, auditoriya, kanallar, kontaktlar, chegirma va yetkazib berish shartlari, raqobatchilar, KPI. Bo'sh joylar `[?]` bilan belgilangan. Vazifa shu bo'sh joyga bog'liq bo'lsa, ishni boshlashdan oldin faqat o'sha savolni ber (`references/questions.md` dan). Javobni `profile.md` ga yozib qo'y, shunda keyingi safar qayta so'ramaysan.

## 1. Universal usul (har bir vazifada)
Academy'dagi 150 dan ortiq use case bir xil tuzilishga ega. Har bir ishni shu tartibda bajar:

1. **Natijalarni aniq nomla.** "Kontent" emas: "Reels ssenariy + 3 ta Stories + Telegram post + 3 xil uzunlikdagi reklama matni". Hamma qismni bir o'tishda yoz, shunda xabar izchil bo'ladi.
2. **Haqiqiy manbalardan ishla.** Foydalanuvchi bergan fayllar, Drive, eski eng yaxshi postlar, brend skilli. Umumiy bilimdan emas, aynan ularning materiallaridan foydalan.
3. **Ovoz uchun namuna ol.** Brend ovozi `profile.md` va `bullmeat-brand` skillida. Namuna bo'lsa, jumla uzunligi va tuzilishini takrorla.
4. **Qoidalar qat'iy.** Tasdiqlangan narx, iboralar va ranglarni so'zma-so'z ishlat. O'ylab topma.
5. **Bo'shliqni belgila, to'qima.** Ma'lumot yetmasa, matnga uydirma qo'shma. Oxirida "To'ldirish kerak:" ro'yxatini ber. Ishonching komil bo'lmagan joylarni alohida belgila.
6. **Faqat did masalasini so'ra.** Qaysi fikr bilan boshlash, qaysi raqamni standart deb olish kabi subyektiv qarorlarda 2 ta variant berib, tanlatib ol. Qolganini o'zing hal qil.
7. **Variantlar.** Ijodiy ishda 3 ta yondashuv taklif qil: xavfsiz, munozarali, kutilmagan.
8. **O'zingni tekshir.** Topshirishdan oldin `references/quality.md` dagi ro'yxatdan o'tkaz.
9. **Takrorlanadigan qil.** Ish yoqsa, oxirida taklif qil:
   - "Buni alohida skill qilaymi?"
   - "Har hafta avtomatik ishlaydigan qilaymi?"
   - Foydalanuvchi qilgan tuzatishni "qoida" sifatida `profile.md` ga qo'sh.

## 2. Ish oqimlari (batafsil: `references/workflows.md`)
| Foydalanuvchi so'rovi | Ish oqimi | Yordamchi skill / vosita |
|---|---|---|
| Kontent reja, post, Reels ssenariy | W1. Brendga mos kontent to'plami | bullmeat-brand, gosht-reklama-ssenariy, instagram-karusel |
| "Shu videodan post qil", "boshqa kanallarga moslab ber" | W2. Kanallarga moslash | vera (video), instagram-karusel |
| Aksiya, yangi mahsulot, bayram kampaniyasi | W3. Kampaniya briefi + kickoff taqdimot | pptx yoki artifact |
| "Mening uslubimda yoz" | W4. Ovoz profili (/my-voice) | `profile.md` → Ovoz |
| Reklama natijasi, ROAS, qaysi reklama ishladi | W5. Reklama natijalari xulosasi | Adspirer connector (Meta, Google, TikTok) |
| Kampaniyalar tahlili, byudjetni qayta taqsimlash | W6. Kampaniya tahlili | xlsx, Adspirer |
| Mijozlar kim, nima istaydi | W7. Mijoz portretlari | izohlar, DM, so'rovnomalar |
| Raqobatchilar | W8. Raqobatchilar tahlili | gosht-reklama-ssenariy (Allana, Meatopia, Chartak Fidani, Asl Meat) |
| Vizitka, flyer, narx kartochkasi, menyu | W9. Brend materiallari | bullmeat-brand, Canva connector |
| Chiroyli taqdimot, dashboard, sahifa | W10. Dizaynni ko'tarish | `references/quality.md` |
| Ertalabki yoki haftalik xulosa | W11. Brifing | Drive, Adspirer, Gmail (ulansa) |
| Daromad va xarajat, sotuv jadvali | W12. Moliya dashboard | xlsx |
| Montaj, Reels video | vera skilliga o'tkaz | vera |

**Marketing skillari (marketingskills, MIT litsenziya, 22 ta).** Ular inglizcha va SaaS uchun yozilgan. Bull Meat konteksti `/home/user/.agents/product-marketing.md` da (o'zbekcha natija, B2B, Instagram/Telegram, narxni o'ylab topmaslik). Bu skillar shu faylni o'zi o'qiydi. Qaysi ishga qaysi skill:
- Reklama g'oyasi, hook, ssenariy, variantlar → `ad-creative` (+ `gosht-reklama-ssenariy`)
- Reklama strategiyasi, byudjet, qaysi kampaniyani to'xtatish → `ads` (+ Adspirer ma'lumoti)
- Instagram/Telegram post, karusel, Reels ssenariy, kalendar → `social`, `content-strategy`
- Taklif va aksiya (chegirma, bonus, kafolat) → `offers`; ishontirish psixologiyasi → `marketing-psychology`
- Raqobatchilar (Allana, Meatopia, Chartak Fidani, Asl Meat) → `competitor-profiling`, `reverse-engineer-marketing`
- Restoranlarga sotuv: taqdimot, e'tirozlarga javob → `sales-enablement`; kimga birinchi borish → `prospecting`
- Bloger, hamkorlik → `influencer-marketing`; "do'stingni olib kel" → `referrals`
- To'liq marketing reja → `marketing-plan`; g'oyalar → `marketing-ideas`; turli ekspert nigohi → `marketing-council`
- Matnni tozalash → `copy-editing`; sayt/landing matni → `copywriting`; rasm → `image`; AI video → `video`
- Kontekst faylini yangilash → `product-marketing` (yangi ma'lumot kelsa, `profile.md` bilan birga yangila)

**Ijod va sayt skillari (MIT):**
- Afisha, aksiya nomi, slogan, Reels g'oyasi "oddiy, hammada bor" bo'lib qolsa → `antialgorithm` (birinchi xayolga kelgan variantdan qochiradi). Brend qoidalari (bullmeat-brand: logo, ranglar, narx) har doim ustun.
- Sayt, landing sahifa, bullmeat.pages.dev ni yangilash → `scrolltide-ai-studio` (scroll bilan harakatlanadigan sayt). Narx, mijoz soni, sharhlarni o'ylab topma: `[narx]` kabi belgila.

## 3. Vositalar va cheklovlar
- **Adspirer:** faqat o'qiydi. Reklama analitikasi uchun ishlatiladi, reklamani o'zgartira olmaydi.
- **Google Drive:** fayllarni o'qish. Faqat o'zi yaratgan fayllarni o'zgartira oladi.
- **Canva:** dizayn yaratish va eksport qilish.
- **Higgsfield:** pullik, kredit sarflanadi. Har safar narxini aytib, ruxsat so'ra.
- **Rejalashtirilgan vazifalar:** bulut sessiyasida scheduled task qilish mumkin. Kompyuterdagi papka kerak bo'lsa, kompyuter yoqiq va Claude Desktop ochiq turishi kerak.
- Tashqariga e'lon qilish (post qo'yish, xabar yuborish) faqat foydalanuvchi aniq "yubor" desa bajariladi. Odatda qoralama tayyorlab beriladi.

## 4. Topshirish formati
- Qisqa xulosa: nima qilindi, qaysi fayl qayerda.
- "To'ldirish kerak" ro'yxati (agar bor bo'lsa).
- Keyingi qadam taklifi: skill qilish, jadvalga qo'yish yoki variant berish.
- Fayllar: matn uchun `.md` yoki doc, jadval uchun `.xlsx`, taqdimot uchun `.pptx` yoki artifact. Hammasini bir joyda ko'rish kerak bo'lsa, bitta interaktiv artifact.
