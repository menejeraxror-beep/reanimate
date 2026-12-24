# Bull Meat hisob boti

Ikkita Telegram bot:
- **Filial boti**: barcha filiallar uchun **bitta bot**. Xodim filialining parolini bir marta yozadi va bot uni shu filialga bog'lab qo'yadi. Keyin har kuni hisobot kiritadi:
  - naqd savdo;
  - terminal;
  - Click / online;
  - xarajat.
- **Rahbar boti**: hamma filialdan kelgan hisobotlar shu yerga xabar bo'lib keladi.

## Nima qiladi

**Filial boti (xodim uchun)**
- Birinchi marta: `/start` → filial parolini yozadi → bot xodimni shu filialga bog'laydi. Parol boshqa so'ralmaydi.
- 📝 **Kunlik hisobot**: bot 4 ta savol beradi (naqd, terminal, Click, xarajat). Xarajat bo'lsa, nimaga ketganini so'raydi. Oxirida hammasini ko'rsatib, tasdiqlatadi.
- 📊 **Mening hisobim**: filialning shu davrdagi jami savdosi va qo'lidagi naqd pul.
- Summani istalgan ko'rinishda yozish mumkin: `2500000`, `2 500 000`, `2.500.000`, `2,5 mln`, `800 ming`.
- Hisobot kechki **23:30** gacha topshiriladi. Shu vaqtgacha hisobot bermagan filialga eslatma boradi, rahbarga esa ularning ro'yxati keladi. Vaqt `eslatma_soati` da o'zgartiriladi.

**Rahbar boti (siz uchun)**
- Har bir hisobot kelgan zahoti sizga xabar bo'lib tushadi. Xabarda filialning shu davrdagi jami hisobi ham bo'ladi.
- 📊 **Umumiy hisob**: har bir filial alohida, pastida barcha filiallarning jami summasi.
- 🏪 **Filiallar**: filialni tanlab batafsil ko'rasiz, oxirgi yozuvlarni ochasiz, xato yozuvni bekor qilasiz.
  - 👥 **Xodimlar**: filialga ulangan xodimlar ro'yxati. Ishdan ketgan xodimni 🗑 bilan o'chirasiz. U qayta kirmoqchi bo'lsa, parol yana so'raladi.
- 💵 **Pul oldim**: filialni tanlab, olgan summangizni yozasiz. Summa filialning naqd qoldig'idan ayiriladi va filialga xabar boradi.
- 📅 **Bugun**: faqat bugungi savdo va hisobot bermagan filiallar.
- 🔄 **Qayta boshlash**: siz bosmaguningizcha har kungi savdo oldingisiga qo'shilib boradi. Bossangiz:
  1. Yopilgan davrning yakuniy hisoboti keladi.
  2. Hisob 0 dan boshlanadi.

  Buni barcha filiallar uchun birdaniga yoki bitta filial uchun qilish mumkin. Eski yozuvlar o'chmaydi, bazada qoladi.

**Hisoblash qoidasi**
- Jami savdo = naqd + terminal + Click.
- **Filialdagi naqd qoldiq = naqd savdo − xarajat − siz olgan pul.** Terminal va Click pullari bankka tushadi, shuning uchun ular qoldiqqa kirmaydi.

## O'rnatish

### 1. Ikkita bot yaratish (@BotFather)
1. Telegramda **@BotFather** ni oching va `/newbot` yozing.
2. Bot nomini yozing, masalan `Bull Meat Rahbar`.
3. Username yozing, oxiri `bot` bilan tugashi shart, masalan `BullMeatRahbarBot`. Band bo'lsa, boshqasini o'ylang.
4. BotFather **token** beradi (`1234567890:AA...` ko'rinishida). Uni saqlab qo'ying.
5. Xuddi shunday ikkinchi botni yarating: `Bull Meat Filial`, masalan `BullMeatFilialBot`.

Tokenlarni hech kimga bermang va chatga yozmang. Token kimda bo'lsa, bot o'shaning qo'lida bo'ladi. Token tarqalib ketsa, BotFather'da `/revoke` bilan yangisini oling.

### 2. `config.json` faylini to'ldirish
Arxivda tayyor `config.json` bor: 15 ta filial, har biriga alohida parol qo'yilgan. Ro'yxat `bullmeat-parollar.md` faylida. Sizga qoladigani:
- `owner_bot_token`: rahbar botining tokeni.
- `filial_bot_token`: filial botining tokeni.
- `branches` ichida `"1-filial"`, `"2-filial"` ... ni haqiqiy nomlarga almashtirish. Filial kam bo'lsa, ortiqcha qatorlarni o'chiring.

Boshqa maydonlar:
- `owner_pin`: rahbar botiga kirish paroli. Faqat siz va hisobchi uchun.
- `pin`: shu filial xodimlari kiradigan parol. Har bir filialniki har xil bo'lishi shart.
- `eslatma_soati`: eslatma vaqti, hozir `"23:30"`.

Yangi filial qo'shish uchun `branches` ga yangi qator qo'shing va botni qayta ishga tushiring. Parolni o'zgartirsangiz, eski ulangan xodimlar ulangan holicha qoladi. Ularni chiqarish kerak bo'lsa, 👥 Xodimlar orqali o'chiring.

### 3. Serverda ishga tushirish
Bot kechayu kunduz ishlashi kerak, shuning uchun uni serverga qo'yish kerak. Bunga oyiga 3–6 $ turadigan arzon VPS yetadi. Kompyuter ham bo'ladi, lekin u doim yoqiq turishi kerak.

**Docker bilan:**
```bash
mkdir data && cp config.json data/
docker build -t bullmeat-hisob .
docker run -d --name hisob --restart always -v $PWD/data:/app/data bullmeat-hisob
```

**Dockersiz** (Python 3.11 yoki undan yangi):
```bash
pip install -r requirements.txt
python -m hisob config.json
```

Ma'lumotlar `data/hisob.db` faylida saqlanadi. **Shu faylning nusxasini muntazam olib turing.**

### 4. Ulanish
1. **Rahbar:** rahbar botida `/start` bosing va `owner_pin` ni yozing. Rahbar bir nechta odam bo'lishi mumkin, masalan siz va hisobchi. Har biri parol bilan kiradi.
2. **Xodimlar:** har bir xodim filial botida `/start` bosadi va o'z filialining parolini yozadi. Shunda sizga "Yangi xodim ulandi" degan xabar keladi.
3. Parol 5 marta xato yozilsa, bot so'rashni to'xtatadi va `/start` dan qayta boshlash kerak bo'ladi.

## Testlar
```bash
pip install pytest pytest-asyncio
python -m pytest
```
