# Claude Academy: Use cases (o'zbekcha)

Manba: https://academy.claude.com/use-cases (Anthropic, ingliz tilida). Bu tarjima shaxsiy o'rganish uchun.

**Mahsulot belgilari:**
- **chat**: oddiy Claude suhbati.
- **cowork**: Claude Desktop ilovasida papka va connectorlar bilan ishlash.
- **chrome**: Claude in Chrome brauzer kengaytmasi.
- **tag**: Claude Slack ichida.
- **excel / powerpoint**: Microsoft 365 ichidagi Claude.

---

## 1-QISM. To'liq tarjimalar

### 1. Brend qoidalarini skillga joylash
*Package your brand guidelines in a skill* · boshlang'ich · chat · 1 video
https://academy.claude.com/use-cases/package-your-brand-guidelines-in-a-skill

Brend qoidalaringizni skillga joylang. Shunda taqdimot, jadval yoki hujjatlar avtomatik ravishda sizning uslubingizda chiqadi.

#### 1. Vazifani tasvirlang
Skill yordamida bilimni, masalan butun brend uslubingizni, bir joyga yig'ib qo'yasiz va Claude uni har bir suhbatda o'zi qo'llaydi. Rang palitrangizni yuklang, shriftlarni belgilang va qaysi element qachon ishlatilishini yozing. Shundan keyin Claude brend qoidalaringizni istalgan suhbatda avtomatik qo'llaydi: choraklik hisobotda ham, mijoz uchun taqdimotda ham, ichki jadvalda ham.

Bunday skill bir necha daqiqada yasaladi. Avval brendingizning shriftlari, ranglari va boshqa uslub qarorlarini sanab chiqing. Keyin Claude'dan shu ma'lumotni qayta ishlatiladigan skillga aylantirishni so'rang. Skill sizga brendga mos natija kerak bo'lganda ishga tushadi.

**Prompt (namuna):**
> Kompaniyamizning brend uslubini Claude'da yaratadigan har qanday taqdimot, hujjat yoki jadvalga qo'llaydigan skill yaratmoqchiman. Mana nimalarni kiritish kerak:
>
> **Rang palitrasi:**
> - To'q: #141413 (asosiy matn, to'q fonlar)
> - Och: #faf9f5 (och fonlar, to'q fondagi matn)
> - O'rta kulrang: #b0aea5 (ikkinchi darajali elementlar)
> - Och kulrang: #e8e6dc (yengil fonlar)
> - To'q sariq: #d97757 (muhim elementlar uchun asosiy aksent)
> - Ko'k: #6a9bcc (ikkinchi aksent)
> - Yashil: #788c5d (uchinchi aksent)
>
> **Tipografiya:**
> - Sarlavhalar (24pt va kattaroq): Poppins, qalin (bold)
> - Asosiy matn: Lora, oddiy (regular)
> - Zaxira: Poppins bo'lmasa sarlavhaga Arial, Lora bo'lmasa matnga Georgia
>
> **Qo'llash qoidalari:**
> - Barcha slayd sarlavhalari va hujjat sarlavhalariga Poppins
> - Asosiy matn va paragraflarga Lora
> - Shakllar, diagrammalar va vizual elementlarga aksent ranglar (to'q sariq, ko'k, yashil)
> - Vizual qiziqarli bo'lishi uchun aksent ranglarni navbatma-navbat ishlatish
> - Och fonda asosiy matn uchun to'q rang
> - To'q fonda matn uchun och rang
>
> Brendga mos taqdimot kerak bo'lganda ishlatadigan, to'g'ri tuzilgan to'liq skill yarat. Unga qachon ishlatilishi va uslub qanday qo'llanishi aniq yozilgan SKILL.md faylini qo'sh.

#### 2. Claude'ga kontekst bering
Mavjud brend qo'llanmalari, uslub jadvallari yoki dizayn hujjatlarini yuklang. Claude ularni skill ichida namuna sifatida ishlatadi. Sozlamalarda fayl yaratish yoqilgan bo'lishi kerak, shunda Claude skill paketini to'g'ri tuzilma, kod va hujjatlar bilan to'liq yasay oladi. Team va Enterprise tariflarida bu sozlamani tashkilot egasi (Owner) boshqaradi.

**Kerakli kontekst:** Google Drive integratsiyasini yoqing. Shunda Claude brend fayllaringizni o'qib, skillni yanada boyitadi.

#### 3. Claude nima yaratadi
Claude to'liq ishlaydigan skill paketini yaratadi. Unda quyidagilar bo'ladi:
- skill qachon qo'llanishi haqida aniq ko'rsatma;
- hex kodlari bilan brend ranglari;
- zaxira shriftlari bilan tipografiya qoidalari;
- amalga oshirish tafsilotlari.

Brend uslubini so'raganingizda skill o'zi ishga tushadi.

Claude'ning javobi (qisqartirilgan):
> Brend qoidalaringizni Claude'da yaratadigan har bir taqdimot, hujjat va jadvalga avtomatik qo'llaydigan to'liq skill yaratdim: **brand-guidelines.skill**
>
> **Skill tarkibi:**
> - **SKILL.md**: to'liq brend spetsifikatsiyalari bilan asosiy skill hujjati.
> - **color-typography-specs.md**: Python kod misollari bilan batafsil texnik spetsifikatsiya.
> - **usage-examples.md**: skill qanday ishlashini ko'rsatuvchi amaliy misollar.
> - **brand_utils.py**: oson qo'llash uchun Python yordamchi moduli.
>
> **Qachon ishga tushadi:** yangi taqdimot, hujjat yoki jadval yaratganda; mavjud .pptx, .docx yoki .xlsx fayllarni tahrirlaganda; istalgan biznes hujjati so'ralganda.
>
> Brend qoidalarini eslatishingiz shart emas, hammasi o'zi ishlaydi. Shunchaki kerakli narsani so'rang: "Q4 natijalari haqida 10 slaydli taqdimot yarat", "Loyiha taklifi hujjatini yoz", "Byudjet kuzatish jadvalini yasa". Brend qoidalari o'zi qo'llanadi:
> - to'g'ri shrift va o'lchamlar;
> - brend palitrasi;
> - to'g'ri kontrast;
> - professional bo'shliqlar;
> - aksent ranglar navbat bilan.
>
> **Asosiy xususiyatlari:**
> - aniq buyruqsiz o'zi ishga tushadi;
> - taqdimot, hujjat va jadvallarni qamraydi;
> - zaxira shriftlar bor;
> - kontrast WCAG AA standartiga mos;
> - barcha natijalarda yagona vizual uslub.
>
> **Keyingi qadamlar:**
> 1. brand-guidelines.skill faylini Claude'ga yuklang.
> 2. Hujjatlarni odatdagidek so'rang.
> 3. Brend qoidalari o'zi qo'llanadi.

#### 4. Davomiy promptlar
**Skillni sinang.** Yangi kontent yarating va rang yoki shriftni aytmasdan brend o'zi qo'llanishini kuzating. Vizual uslub qarorlarini Claude o'zi qiladi, siz esa faqat mazmunga e'tibor berasiz.
> Daromad o'sishi, yangi mijozlar va bozor kengayishi haqida choraklik biznes taqdimoti yarat. Brend qoidalarimizni ishlat.

**Skillni yangilang.** Brendingiz o'zgargani sari skillga yangi qoidalar qo'shing. Claude'ga nima kerakligini ayting, u skillni o'zi tahrirlaydi.
> Brend skillimni yangila. Barcha sarlavha slaydlari to'q fon va och matn bilan bo'lsin, kontent slaydlari esa och qolsin. Sarlavha shrifti 24pt emas, 28pt bo'lsin. Yangi mahsulot ranglarini ham qo'sh: premium funksiyalar uchun binafsha #8B7AB8, analitika kontenti uchun firuza #4A9B9B. Bular shu mavzulardagi diagrammalarda ishlatilsin.

**Skilllarni birlashtiring.** Skilllar bir-biriga tayanib birga ishlay oladi. Masalan, brend skillingiz mahsulot tadqiqoti yoki yozish standartlari skilllari bilan birga ishlab, ham chiroyli, ham talablaringizga mos natija beradi.
> Yangi mahsulotimiz chiqishi uchun pitch-deck yarat. Formatlash uchun brand-guidelines skillimni, kerakli ma'lumotni topish uchun product-research skillini ishlat.

#### 5. Maslahatlar va muammolarni hal qilish
**Progressive disclosure (bosqichma-bosqich yuklash) qanday ishlaydi.** Claude vazifani ko'rganda avval skilllarning metama'lumotlarini, ya'ni boshidagi tavsifni ko'rib chiqadi. Faqat skill mos kelsa, to'liq ko'rsatmalarni yuklaydi. Qo'shimcha fayllar esa faqat haqiqatan kerak bo'lganda o'qiladi. Shuning uchun Claude'ning kontekstini to'ldirib yubormasdan ko'p skillga ega bo'lishingiz mumkin.

**Aniq natija uchun skriptlar qo'shing.** Ko'rsatmalarni Claude har safar biroz boshqacha tushunishi mumkin, skriptlar esa har safar bir xil ishlaydi.
- Agar skillda "to'q sariq aksent #d97757 ni qo'lla" deb yozilgan bo'lsa, uni qanday qo'llashni Claude o'zi hal qiladi.
- Agar skillda aniq RGB qiymatlari va qo'llash mantiqi yozilgan `scripts/apply_brand_colors.py` bo'lsa, natija har safar bir xil chiqadi.

Skriptni barqarorlik moslashuvchanlikdan muhimroq bo'lgan joyda ishlating: rang qo'llash, fayl o'zgartirish, ma'lumot formatlash. Ko'rsatmalarni esa qaror qabul qilish, ijodiy tanlov va vaziyatga qarab o'zgaradigan xatti-harakat uchun qoldiring. (Vera skilli shunday tuzilgan: animatsiya va renderni skript qiladi, uslub tanlovi esa SKILL.md'da yozilgan.)

**Skill yaratish haqida.** Claude'dan skill yaratishni so'raganingizda, u ichkarida skill-creator skillidan foydalanadi. Bu skill jarayoningizni to'g'ri SKILL.md formatiga solishni, fayllarni tartiblashni va hammasini ZIP faylga joylashni o'rgatadi. Siz jarayonni suhbatda tasvirlaysiz, masalan "bu yerda ro'yxat, u yerda matn bo'lsin". Uni to'g'ri tuzilmaga aylantirishni skill-creator o'zi bajaradi.

#### 6. O'zingiz sinab ko'ring
Skillni bir marta yarating, Claude o'sha bilimni o'zi qo'llaydi. Ko'p tushuntiradigan narsangizdan boshlang, masalan brend ranglari yoki yoqtirgan hisobot formatingiz. Kerak bo'lgan paytda skill qanday ishga tushishini ko'rasiz. *(Prompt yuqoridagi bilan bir xil.)*

---

### 2. Brendni skillga aylantirish
*Encode the brand as a skill* · boshlang'ich · cowork
https://academy.claude.com/use-cases/brand-guidelines-skill

Tashkilotdagi har bir Claude natijasi brendga mos bo'lib qoladi.

**Videoda nima ko'rsatiladi:** foydalanuvchi Claude'ga ishchi papkani ko'rsatadi. Papkada uch narsa bor:
- brend qo'llanmasi;
- ovoz va ohang hujjati;
- dizayn tokenlari fayli.

Undan tashqari dizayn va hujjat vositalari ham ulangan. Foydalanuvchi Claude'dan rang tokenlari, tipografiya, bo'shliqlar va ovoz qoidalarini nazorat qiladigan umumiy skill yasashni so'raydi. Skill brendga mos kelmaydigan so'rovlarni sababini aytib rad etishi kerak.

Claude manbalarni o'qiydi va hujjatlar bir-biriga zid bo'lsa, qaysi biri ustun ekanini so'raydi. Keyin skillni yozib, uni namunaviy so'rovda sinab ko'rsatadi: qoida buzilgan joyni tuzatadi va qaysi qoida buzilganini keltiradi. Oxirida foydalanuvchi skillni butun ish maydoni (workspace) bilan bo'lishadi. Shundan keyin har bir jamoa qo'lda tekshiruvsiz bir xil uslubda ishlaydi.

#### Sozlash
**Vositalarni ulang.** Claude to'g'ridan-to'g'ri tizimlaringiz bilan ishlaganda kuchliroq bo'ladi, ruxsat va kirishni esa o'zingiz boshqarasiz. Claude ishlatishi kerak bo'lgan har bir vosita uchun connector qo'shing:
- dizayn kutubxonasidan o'zgaruvchilar, matn uslublari va komponentlarni o'qish;
- brend qo'llanmasi va ovoz hujjatini jamoa ularni saqlaydigan joydan olish;
- dizayn tokenlari paketini o'qish, shunda skill haqiqatda ishlatilayotgan narsa bilan bir xil bo'lib turadi.

Hech narsa sozlamasdan sinab ko'rmoqchimisiz? Fayllarni sudrab tashlang yoki Claude Desktop ilovasida Claude'ga papkaga kirish huquqini bering, keyin promptdan boshlang.

**Ishchi papka.** Ishlatadigan fayllaringizni kompyuteringizdagi bitta papkaga to'plang: brend qo'llanmasi PDF, ovoz va ohang hujjati, tokenlar JSON. Keyin Claude Desktop ilovasida Claude'ga shu papkaga ruxsat bering. Claude shu papkadan o'qiydi va skillni ham shu yerga yozadi. Brend tizimini siz yuritsangiz, shu papkadan loyiha (project) yarating, shunda qo'llanmadagi o'zgarishlar avtomatik yetib boradi.
`Brand / System-Source`

#### Prompt
> Shu papkadagi brend hujjatlarini /on-brand nomli umumiy skillga aylantir. Skill o'zi yaratadigan har qanday kontent yoki interfeysda rang tokenlarimiz, tipografiya, bo'shliqlar va ovoz qoidalarimizga rioya qilsin. Brendga mos kelmaydigan narsalarni esa qisqa sabab bilan rad etsin.

**Nega bu ishlaydi:**
- **Hujjatlaringizni ko'rsating.** Papka belgisi va "shu papkadagi" degan so'z Claude'ga brend haqidagi umumiy bilimini emas, aynan sizning qo'llanmangizni asos qilib olishini bildiradi.
- **Natijaga nom bering.** "Brend qo'llanmasi" emas, "/on-brand nomli umumiy skill" deb so'rasangiz, bir martalik javob o'rniga qayta ishlatiladigan buyruq olasiz.
- **Nimalarni qamrashini sanang.** "Rang tokenlari, tipografiya, bo'shliqlar va ovoz" deb aniq aytsangiz, Claude brend nima ekanini taxmin qilmay, hujjatlarning aynan shu bo'limlarini birinchi o'qiydi.
- **Xato holatini belgilang.** "Brendga mos kelmaydigan narsalarni qisqa sabab bilan rad etsin" degan gap skillni maslahatchi emas, nazoratchi qiladi. Sabab esa rad javobini olgan odamga nima noto'g'ri ekanini o'rgatadi.

**Yaxshiroq natija olish uchun:**
- **Namuna qo'shing.** Yoqqan namunani papkaga tashlang, Claude uning tuzilishi va ovoziga moslashadi.
- **Ishonchsiz joylarni belgilashni so'rang.** "Ishonching komil bo'lmagan joylarni belgila" deb qo'shing. Shunda tekshirganda avval qayerga qarash kerakligini bilasiz.

#### Claude'ni o'zingizga ishlating
Birinchi /on-brand bu faqat qoralama. Claude bergan skill sizning brend tekshiruvingizdan o'tsa, uni mustahkamlashni so'rang. Unga quyidagilarni qo'shing:
- istisnolar ro'yxati;
- sub-brendlar variantlari;
- qulaylik (accessibility) bo'yicha minimal talablar;
- hech qachon ko'rishni istamagan iboralar.

Bir necha daqiqalik suhbatdan keyin skill tizimingizni doim nazorat qilib turadi.
> /on-brand skillini mening izohlarim bo'yicha tahrirla.

Maslahat: skillni tahrirlashni Claude'ga topshiring.

#### Takrorlanadigan qiling
**Artifact sifatida bo'lishing.** Qo'llanmalar o'zgaradi, skill ham o'zgarishi kerak. Claude'dan brendga moslik bo'yicha qisqacha xulosani artifact qilib chiqarishni so'rang. Shunda hamma /on-brand bugun nimani nazorat qilayotganini aniq ko'radi. Skill o'zgarganda yana so'rang, xulosa eng yangi qoidalarni ko'rsatadi.
> /on-brand nimani nazorat qilishi haqida bir sahifalik xulosani butun kompaniya uchun artifact qilib chiqar.

**Har bir o'zgarishda qayta sinxronlang.** Brend rivojlanadi, skill ham tiket ochmasdan unga ergashishi kerak. Claude'dan rejalashtirilgan vazifa (scheduled task) qilishni so'rang yoki yon paneldagi Scheduled bo'limini oching. Shunda Claude har hafta manba papka va kutubxonadan /on-brand yangilanishini tayyorlaydi.
> Har dushanba soat 9:00 da ishlaydigan vazifa sozla: Brand / System-Source papkasini va Figma kutubxonasini qayta o'qib, /on-brand ni qayta yasasin. Keyin skill endi nimani boshqacha nazorat qilayotgani haqida qisqa o'zgarishlar ro'yxatini bersin.

Kompyuteringizdagi papka rejalashtirilgan vazifada ishlatilishi uchun kompyuter yoqiq va uyg'oq turishi, Claude Desktop ilovasi esa ochiq bo'lishi kerak.

#### Jamoa bilan bo'lishing
/on-brand skillingiz endi tokenlaringiz, shrift o'lchamlaringiz, ovoz qoidalaringiz va rad etish ro'yxatingizni o'zida saqlaydi. Uni butun ish maydoni bilan bo'lishing. Shunda marketing, mahsulot, savdo va qo'llab-quvvatlash jamoalari bir xil tizimdan foydalanadi. Dizayn jamoasi esa ish tugagandan keyin "brend politsiyasi" bo'lishni to'xtatadi.

**Skillni bo'lishish:** skilllaringiz ichida /on-brand ni oching va administrator ruxsat bergan bo'lsa, **Publish to org** ni tanlang. Har bir jamoa qoidalaringiz ichida joylangan skillni oladi va uni qaytadan yasashga hojat qolmaydi.

#### Dizayn tizimi jamoasi uchun nima o'zgaradi
Ish maydonida Claude yaratgan hamma narsa sukut bo'yicha brend qoidalariga mos chiqadi. Endi tekshiruv har bir qoralamada rang, shrift va ovozni tuzatish uchun emas, faqat munozarali qarorlar uchun kerak bo'ladi. Siz buni asosiy brend uchun qildingiz. Xuddi shu usul sub-brendlar, tadbir uslublari va accessibility talablariga ham to'g'ri keladi: ularning har biri jamoangiz bir xil ishlatadigan alohida skillga aylanadi.

---

### 3. Brendga mos kontent yaratish
*Create on-brand content* · boshlang'ich · cowork
https://academy.claude.com/use-cases/on-brand-content

Blog, landing sahifa, email va reklama matnlari sizning ovozingizda.

**Videoda nima ko'rsatiladi:** foydalanuvchi marketing kampaniyasi uchun kerakli qismlarni sanaydi:
- blog maqola;
- landing sahifa matni;
- email ketma-ketligi;
- reklama matni.

So'ng Claude'ga kampaniya topshirig'i (brief), brend qo'llanmasi, oldin yaxshi ishlagan materiallar va tasdiqlangan xabarlarni ko'rsatadi. Claude ularni o'qib, butun to'plamni brend ovozida yozadi. Tasdiqlangan jumlalarni so'zma-so'z ishlatadi, brief yetarli bo'lmagan joylarni esa o'ylab topmasdan belgilab qo'yadi. Oxirida shu ish papkaga yangi brief tushganda avtomatik ishlaydigan qilib rejalashtiriladi.

#### Sozlash
**Plaginni sinang.** Marketing plaginida /draft-content buyrug'i bor: u brend ovozingizda bittadan material yozadi. Plaginda kontent tayyorlash uchun boshqa skilllar ham bor. Agar plaginlarni administrator boshqarsa va u hali mavjud bo'lmasa, bu qadamni o'tkazib yuboring. Pastdagi prompt plaginsiz ham ishlaydi.

**Vositalarni ulang.** Claude ishlatishi kerak bo'lgan har bir vosita uchun connector qo'shing. Sinab ko'rish uchun fayllarni sudrab tashlash yoki Claude Desktop'da papkaga ruxsat berish ham yetadi.

**Ishchi papka.** Kampaniya briefi, brend qo'llanmasi va eng yaxshi natija bergan 2–3 ta eski materialni bitta papkaga to'plang. Claude Desktop'da shu papkaga ruxsat bering. Claude har bir materialni shu papkaga alohida fayl qilib yozadi. Ko'p kampaniya uchun kontent qilsangiz, asosiy Content papkasidan loyiha yarating. Shunda brend qo'llanmasi va ovoz qoidalari doim biriktirilgan bo'ladi.
`Content / Spring-Launch`

#### Prompt
> Shu kampaniya uchun kontent to'plamini yoz: blog maqola, landing sahifa matni, 3 ta emaildan iborat ketma-ketlik va 3 xil uzunlikdagi reklama matni. Ovozimiz va tasdiqlangan xabarlarimizga aniq rioya qil. Brief yetarli bo'lmagan joylarni belgilab qo'y, men to'ldiraman.

**Nega bu ishlaydi:**
- **Hamma qismni bitta promptda so'rang.** Shunda har bir material bitta briefdan olinadi va xabar izchil bo'lib qoladi.
- **Qoidalarni o'zgarmas deb ayting.** "Ovoz va tasdiqlangan xabarlarga aniq rioya qil" degan gap brend qo'llanmasini ilhom manbai emas, qat'iy cheklov qiladi. Shunda tekshiruv ohangni qayta yozishga emas, moslikka qaratiladi.
- **Yetishmayotgan narsani belgilashni so'rang.** "Brief yetarli bo'lmagan joylarni belgila" degan gap yetishmayotgan ma'lumotni aniq ro'yxatga aylantiradi. Aks holda Claude o'ylab topgan matnni keyin qidirib yurishingizga to'g'ri keladi.
- **Namunalarni ishchi papkaga qo'ying.** Brief, qo'llanma va eng yaxshi namunalar ishchi papkada tursa, har bir material haqiqiy manbalaringiz asosida yoziladi va ularning yoniga saqlanadi.

**Yaxshiroq natija uchun:**
- **Namuna qo'shing.** Yoqqan namunani papkaga tashlang.
- **Variant so'rang.** "Har xil yondashuvda 3 ta versiya yoz" deb qo'shing va eng yaxshisini tanlang.

#### Claude'ni o'zingizga ishlating
Claude'ga shu vazifa bo'yicha o'z qoidalaringizni ayting, masalan CTA (harakatga chaqiruv) kutubxonangiz va standart materiallar ro'yxatingiz. Keyin qilingan ishni o'zingizning skillingiz sifatida saqlang.
> Shu vazifada qilganlarimizni /brand-content-set nomli skillga aylantir.

Skillni ko'rib chiqing va Claude saqlamagan bo'lsa, saqlang.

#### Takrorlanadigan qiling
/brand-content-set ni har ish kuni soat 9:00 da ishlaydigan qilib rejalashtiring. U Content papkasida yangi brief bor-yo'qligini tekshiradi va har biri uchun to'liq to'plam yozadi.
> Har ish kuni soat 9:00 da ishlaydigan vazifa sozla: Content papkasida yangi brief bormi tekshirib, har biriga /brand-content-set ni ishlatsin va to'liq to'plamni kampaniyaning ichki papkasiga yozsin.

Buning uchun kompyuter yoqiq va Claude Desktop ochiq bo'lishi kerak.

#### Jamoa bilan bo'lishing
Skillingiz endi ovoz qoidalari, CTA kutubxonasi va standart materiallar ro'yxatini o'zida saqlaydi. Uni bo'lishing, shunda har bir yozuvchi va kampaniya egasi bir xil brend asosidan ishlaydi. Tekshiruv esa ohang haqida emas, g'oya haqida bo'ladi.

**Bo'lishish:** skilllaringizda /brand-content-set yonidagi **...** menyusini oching, **Share** ni tanlab, hamkasblaringizni belgilang. Butun tashkilot uchun **Publish to org** ni bosing (administrator ruxsat bergan bo'lsa).

**Natija:** har bir brief uchun brendga mos to'liq kontent to'plami tayyor bo'ladi. Ish noldan emas, tekshiruvdan boshlanadi.

---

### 4. Kontentni kanallarga moslab qayta ishlash
*Repurpose content across channels* · boshlang'ich · cowork
https://academy.claude.com/use-cases/repurpose-content

Bitta vebinardan blog maqola, LinkedIn thread va qisqa ijtimoiy tarmoq postlari, hammasi sizning ovozingizda.

**Videoda nima ko'rsatiladi:** foydalanuvchi formatlarni sanaydi va Claude'dan materialni kun tartibini takrorlash bilan emas, nutqning eng kuchli fikri bilan boshlashni so'raydi. Claude quyidagilarni o'qiydi:
- transkript;
- slaydlar;
- tinglovchilar savollari;
- brend ovozi qo'llanmasi;
- so'nggi postlar.

Keyin foydalanuvchidan qaysi fikr bilan boshlashni so'raydi va qoralamalarni umumiy papkaga yozadi. Bitta iqtibos e'londan oldin tasdiqlanishi kerakligini ham belgilaydi. Oxirida shu vazifani keyingi vebinarlardan keyin avtomatik ishlaydigan qilish ko'rsatiladi.

#### Sozlash
**Plagin.** Marketing plaginida kontent va kampaniya ishlari uchun skilllar bor. Vazifani tasvirlasangiz, mosi o'zi ishga tushadi. Plagin bo'lmasa, bu qadamni o'tkazing.

**Vositalarni ulang:**
- blog platformasi: yangi qoralama jonli ovoz va tuzilishingizga mos bo'lishi uchun e'lon qilingan postlarni o'qiydi;
- Google Docs/Drive: uzun qoralamalarni tekshirish uchun Docs'ga yozadi, brend materiallarini Drive'dan oladi;
- kontent kalendari: g'oyalar rejalashtirilgan postlarni takrorlamasligi uchun kalendarni o'qiydi.

**Ishchi papka.** Transkript, slaydlar, tinglovchilar savollari va brend ovozi qo'llanmasini bitta papkaga to'plang. Har vebinardan keyin qilsangiz, asosiy Webinars papkasidan loyiha yarating. Shunda ko'rsatmalar, xotira va rejalashtirilgan ishlar biriktirilgan bo'ladi.
`Webinars / apr-platform-overview`

#### Prompt
> Shu vebinardan blog maqola, LinkedIn thread va 3 ta qisqa ijtimoiy tarmoq postini yoz. HubSpot'dagi so'nggi postlarimiz ovoziga moslashtir. Har bir materialni kun tartibini takrorlash bilan emas, nutqdagi eng kuchli fikr bilan boshla.

**Nega bu ishlaydi:**
- **Har bir formatni nomlang.** "Blog, LinkedIn thread, 3 ta post" deb aytsangiz, skill qaysi kanal uchun yozishni biladi. Bitta fikr blog uchun H2 sarlavhali 1000 so'zlik maqolaga, thread uchun esa ilgak (hook) bilan boshlanadigan 7 qismli ketma-ketlikka aylanadi.
- **Ovoz uchun haqiqiy namunalarni ko'rsating.** Skill umumiy marketing uslubini allaqachon biladi. E'lon qilingan postlaringiz qayerdaligini aytsangiz, Claude ularni connector orqali o'qib, jumla uzunligi va tuzilishini takrorlaydi.
- **Qoralamalar shu papkaga saqlanadi.** Claude transkript va slaydlarni turgan joyidan o'qiydi va har bir qoralamani ularning yoniga alohida fayl qilib yozadi. Siz ularni joyida tekshirib, odatdagi joyingizdan e'lon qilasiz.

**Yaxshiroq natija uchun:** namuna qo'shing; "har xil yondashuvda 3 ta versiya yoz" deb, eng yaxshisini tanlang yoki eng yaxshi jumlalarni aralashtiring.

#### Claude'ni o'zingizga ishlating
Brendingizning so'z sonlari va ovoz namunalari kabi qoidalarni ayting, keyin skill sifatida saqlang.
> Shu vazifada qilganlarimizni /repurpose-webinar nomli skillga aylantir.

#### Takrorlanadigan qiling
Vebinarlar kalendar bo'yicha o'tadi, shuning uchun qoralamalarni vebinardan keyingi ertalabga rejalashtiring.
> Vazifa sozla: har juma soat 9:00 da Webinars papkasidagi eng yangi transkriptga /repurpose-webinar ni ishlatsin va blog, thread va postlar qoralamasini o'sha vebinar papkasiga yozsin. Papkada qoralamalar allaqachon bo'lsa, ishlamasdan menga xabar bersin.

#### Jamoa bilan bo'lishing
/repurpose-webinar skillingiz brendingizning so'z sonlari, tuzilishi va ovoz namunalarini o'zida saqlaydi. Uni bo'lishing, shunda har bir kontent yozuvchi bir xil asosdan boshlaydi va hech kim uy uslubini qaytadan o'ylab topmaydi. Bo'lishish: **...** → **Share** yoki **Publish to org**.

**Natija:** har vebinardan keyin /repurpose-webinar har bir kanal uchun alohida qoralamani sizning ovozingizda o'sha vebinar papkasiga yozadi. Noldan yozish shart emas, faqat tekshirib e'lon qilasiz.

> 💡 **Bull Meat uchun misol:** bitta Reels videoning transkriptidan Instagram post matni, Telegram kanal posti va 3 ta Stories matni.

---

### 5. Kontentni platformalarga moslashtirish
*Adapt content across platforms* · boshlang'ich · chat
https://academy.claude.com/use-cases/adapt-content-across-platforms

Bitta kontentni turli platforma va auditoriyalar uchun bir necha formatga aylantirish.

#### 1. Vazifani tasvirlang
Claude platformalar qanday ishlashini tushunadi:
- ijtimoiy tarmoqda qanday ohang yoqadi;
- email mavzu qatori qanchalik qisqa bo'lishi kerak;
- podkastga qanday suhbat uslubi mos.

Siz asosiy g'oya va strategik fikrni berasiz, Claude esa har bir kanal uchun format va ohangni moslashtirishga yordam beradi. Shunda kontentni har gal noldan boshlamay, turli platformalarga qayta shakllantirasiz.

Claude'dan blog maqolangiz, whitepaper yoki taqdimotingizni ko'p kanalli matnga aylantirishni va hamma natijani bir joyda ko'rsatadigan interaktiv artifact yasashni so'rang. Qo'shimcha namuna fayllar va kontekst bering, shunda matn brendingiz va auditoriyangizga mos chiqadi.

**Prompt:**
> AI asosidagi marketing analitikasi haqidagi shu blog maqolani ko'p kanalli kontentga aylantir:
> - LinkedIn karusel
> - Twitter thread
> - Email ketma-ketligi (5 ta email)
> - Podkast uchun suhbat nuqtalari
> - Infografika rejasi
>
> Hamma kontent brendimga mos, lekin platformaga ham to'g'ri kelsin. Brend ovozimizni tushunish uchun Google Drive'dagi 'Social' papkamdagi eski ishlarni ko'rib chiq.
>
> Avval hammasini bir joyda ko'rishim uchun chiroyli interaktiv artifact yarat. Ilova qilgan skrinshotlardagi dizayn uslubiga moslashtir. Har bir format uchun alohida fayl ham ber.

#### 2. Kontekst bering
Kontentingizga kirish uchun ishlaringiz saqlanadigan vositalarning integratsiya va connectorlarini yoqing.

**Kerakli kontekst:** Google Drive'ni ulang, shunda Claude manba kontent va oldingi ishlaringizni ko'ra oladi. Claude ularni o'rganib, natijani yozish uslubingizga moslaydi.

#### 3. Claude nima yaratadi
Claude har bir platformaga moslangan alohida fayllar va hamma natijani bir joyda ko'rsatadigan artifact yaratadi:
- **LinkedIn karusel** (PowerPoint): professional dizaynli 8 slayd, to'q ko'k va firuza ranglarda, to'g'ri tipografiya ierarxiyasi bilan;
- **Twitter thread**: 10 ta tvit, qiziqishni oshirib boradigan tuzilish, aniq raqamlar va suhbat ohangi;
- **Email ketma-ketligi**: 5 ta email, ishonchni bosqichma-bosqich quradi: muammo → yechim → isbot → amalga oshirish;
- **Podkast nuqtalari**: hikoyalar, raqamlar va qiyin savollarga ko'priklar bilan intervyu rejasi;
- **Infografika rejasi**: aniq ranglar, tipografiya, joylashuv va usullar bilan batafsil vizual spetsifikatsiya;
- **Interaktiv HTML ko'rgazma**: hamma natijani tablar orqali ko'rsatadigan chiroyli sahifa.

#### 4. Davomiy promptlar
**Auditoriyaga moslang.** Claude texnik, professional yoki keng auditoriya uchun uslubni har bir o'zgarishni aytishingizsiz moslaydi.
> Bu karusel matni auditoriyam uchun juda texnik. Mayda tafsilotlarni emas, asosiy xulosalarni xohlaydigan oddiy foydalanuvchilar uchun qayta yoz.

**Brend ovoziga moslang.** Uslubingizni aks ettiruvchi 2–3 ta namuna yuklang. Claude ohang, tuzilish va ibora shakllarini takrorlaydi.
> O'tgan chorakda yaxshi natija bergan 3 ta emailni yuklayapman. Qoralamamni ular bilan solishtir va haqiqiy ovozimizga moslab qayta yoz.

**Platforma strategiyalarini sinang.** Turli yondashuvlarni sinash uchun bir necha variant so'rang.
> Bu thread ko'proq o'ylantiradigan bo'lishi kerak. 3 ta versiya ber: xavfsiz, munozarali va kutilmagan (contrarian).

#### 5. Maslahatlar
- **Doimiy ishlar uchun Projects'dan foydalaning.** "Kontent ishlab chiqarish" degan loyiha yarating. Uning bilimlar bo'limiga (Project Knowledge) brend qo'llanmasi, eski namunalar va platforma bo'yicha eng yaxshi amaliyotlarni qo'ying. Ko'rsatmalarga brend ovozi haqida yozing, masalan "erkin, lekin ekspert; umumiy emas, aniq". Shunda har bir qayta ishlash tezroq va brendga mosroq bo'ladi.
- **Ko'p fayl uchun vaqt bering.** Claude har bir materialni alohida yaratadi, shuning uchun to'liq to'plamga bir necha daqiqa kutasiz.
- **Avval Claude bilan reja tuzing, keyin shaxsiylashtiring.** Tuzilishni Claude'ga yasatib, keyin o'z fikrlaringiz bilan boyiting. Artifact hamma natijani birga ko'rishga va tuzatish kerak joylarni topishga yordam beradi.
- **Artifactni bo'lishing.** Artifact yaratilgach, uni bo'lishib, havolani hamkasblaringizga yuboring. Taklif qilganlaringizda Claude hisobi bo'lishi kerak.

#### 6. O'zingiz sinab ko'ring
Claude bilan kontentni platformalarga strategik moslashni o'rganing: tuzilish, ohang va format har bir kanal uchun o'zgaradi, asosiy xabar va brend ovozi esa bir xil qoladi.

> 💡 **Bull Meat uchun misol prompt:**
> Shu Reels ssenariysini quyidagilarga aylantir: Instagram karusel (7 slayd), Telegram post, 3 ta Stories matni, YouTube Shorts sarlavha va tavsifi. Brend ovozi uchun bullmeat-brand skillini ishlat. Hammasini bitta artifactda ko'rsat.

---

## 2-QISM. Barcha 154 ta use case katalogi (sarlavhalar tarjimasi)

Belgi: ✅ = 1-qismda to'liq tarjima qilingan · ⭐ = sizning ishingizga (kontent, brend, marketing) mos

### Marketing, kontent va brend ⭐
| # | Inglizcha | O'zbekcha | Mahsulot |
|---|---|---|---|
| 1 | Package your brand guidelines in a skill ✅ | Brend qoidalarini skillga joylash | chat |
| 2 | Encode the brand as a skill ✅ | Brendni skillga aylantirish | cowork |
| 3 | Create on-brand content ✅ | Brendga mos kontent yaratish | cowork |
| 4 | Repurpose content across channels ✅ | Kontentni kanallarga moslab qayta ishlash | cowork |
| 5 | Adapt content across platforms ✅ | Kontentni platformalarga moslashtirish | chat |
| 6 | Create brand assets | Brend materiallarini yaratish | chat |
| 7 | Build a campaign brief | Kampaniya topshirig'ini (brief) tuzish | cowork |
| 8 | Analyze campaign performance | Kampaniya natijalarini tahlil qilish | chat |
| 9 | Recap your ad performance | Reklama natijalarini xulosalash | cowork |
| 10 | See what your campaign goal actually requires | Kampaniya maqsadi aslida nimani talab qilishini ko'rish | chat |
| 11 | Build customer personas | Mijoz portretlarini (persona) tuzish | chat |
| 12 | Write in my voice | Mening ovozimda yozish | cowork |
| 13 | Create a company newsletter | Kompaniya axborot byulletenini yaratish | chat |
| 14 | Elevate Claude's design using skills | Skilllar yordamida Claude dizaynini yaxshilash | chat |
| 15 | Audit a folder of visual assets against your guidelines | Vizual materiallar papkasini qo'llanmaga mosligini tekshirish | cowork |
| 16 | Turn inspiration into design plans | Ilhomni dizayn rejasiga aylantirish | chat |
| 17 | Create a custom webpage | Shaxsiy veb-sahifa yaratish | chat |
| 18 | Create digital recipe cards | Raqamli retsept kartochkalari yaratish | chat |
| 19 | Competitive teardown and positioning gaps | Raqobatchilarni tahlil qilish va pozitsiyadagi bo'shliqlar | cowork |
| 20 | Build the competitive comparison doc | Raqobatchilar taqqoslash hujjati | cowork |
| 21 | Build a battle card library | Raqobat kartochkalari kutubxonasi | chat |
| 22 | Size a market using your research | Tadqiqot asosida bozor hajmini baholash | cowork |
| 23 | Pull metrics from analytics dashboards | Analitika panellaridan ko'rsatkichlarni olish | chrome |

### Savdo va mijozlar
| # | Inglizcha | O'zbekcha | Mahsulot |
|---|---|---|---|
| 24 | Account research | Mijoz kompaniyani o'rganish | cowork |
| 25 | Account tracking | Mijozlarni kuzatib borish | cowork |
| 26 | Call prep | Qo'ng'iroqqa tayyorlanish | cowork |
| 27 | Prep call look-ahead | Kelgusi qo'ng'iroqlarni oldindan tayyorlash | cowork |
| 28 | Prepare for sales deals | Savdo bitimlariga tayyorlanish | chat |
| 29 | Create a sales proposal presentation | Savdo taklifi taqdimotini yaratish | chat |
| 30 | Create sales reports | Savdo hisobotlarini yaratish | chat |
| 31 | Pipeline reviews | Savdo voronkasini ko'rib chiqish | cowork |
| 32 | Log sales calls to your CRM | Savdo qo'ng'iroqlarini CRM'ga yozish | chrome |
| 33 | Answer deal and account questions from the CRM | CRM'dan bitim va mijoz savollariga javob | tag |
| 34 | Renewal risk audit | Shartnoma yangilanmaslik xavfini tekshirish | cowork |
| 35 | Compare products across sites | Saytlar bo'ylab mahsulotlarni taqqoslash | chrome |
| 36 | Compare and analyze competing options | Raqobatdosh variantlarni taqqoslash | chat |

### Ish samaradorligi va kundalik ish
| # | Inglizcha | O'zbekcha | Mahsulot |
|---|---|---|---|
| 37 | Explore what Claude can do for you | Claude siz uchun nima qila olishini ko'rish | chat |
| 38 | Build a daily briefing across your tools | Vositalaringiz bo'yicha kundalik qisqa hisobot | cowork |
| 39 | Daily bookends | Kunning boshi va oxiri uchun xulosa | cowork |
| 40 | Quickly prep for your week | Haftaga tez tayyorlanish | chat |
| 41 | Prepare and plan from your calendar | Kalendar asosida tayyorlanish va reja tuzish | chrome |
| 42 | Meeting prep and a weekly recap in your DM with Claude | Slack'da uchrashuvga tayyorgarlik va haftalik xulosa | tag |
| 43 | Create meeting notes and tasks from a call transcript | Qo'ng'iroq transkriptidan uchrashuv qaydlari va vazifalar | tag |
| 44 | Slack and Teams message sweep | Slack va Teams xabarlarini ko'rib chiqish | cowork |
| 45 | Clean up promotional emails | Reklama emaillarini tozalash | chrome |
| 46 | Turn emails into an event tracker | Emaillarni tadbirlar ro'yxatiga aylantirish | chat |
| 47 | Organize files across your desktop | Kompyuterdagi fayllarni mazmuniga qarab tartiblash | cowork |
| 48 | Organize files in Google Drive | Google Drive'dagi fayllarni tartiblash | chrome |
| 49 | Thread to decision doc | Yozishmani qaror hujjatiga aylantirish | cowork |
| 50 | Turn text threads to researched notes | Yozishmalarni tadqiq qilingan qaydlarga aylantirish | chat |
| 51 | Workflow improvement planner | Ish jarayonini yaxshilash rejasi | chat |
| 52 | Generate project status reports | Loyiha holati hisobotlarini yaratish | chat |
| 53 | Post weekly status updates from the team's channels and tracker | Jamoa kanallari va trekerdan haftalik holat postlari | tag |
| 54 | Build an 'Ask the Company' agent | "Kompaniyadan so'ra" agentini yasash | cowork |
| 55 | Process batches of vendors with Claude | Yetkazib beruvchilarni to'plab qayta ishlash | cowork |
| 56 | Create a process flowchart | Jarayon sxemasini chizish | chat |
| 57 | Build interactive diagram tools | Interaktiv diagramma vositalarini yasash | chat |
| 58 | Create interactive PDF forms | Interaktiv PDF formalar yaratish | chat |
| 59 | Create a volunteer management system | Ko'ngillilarni boshqarish tizimi | chat |
| 60 | Develop a program toolkit | Dastur uchun vositalar to'plami | chat |

### Moliya va buxgalteriya
| # | Inglizcha | O'zbekcha | Mahsulot |
|---|---|---|---|
| 61 | Organize your business finances | Biznes moliyasini tartibga solish | chat |
| 62 | Reconcile transactions across your accounts | Hisoblar bo'ylab tranzaksiyalarni solishtirish | cowork |
| 63 | Reconcile and draft the journal entries | Solishtirish va buxgalteriya yozuvlarini tayyorlash | cowork |
| 64 | Contract to ledger extraction | Shartnomadan buxgalteriya kitobiga ma'lumot olish | cowork |
| 65 | Build financial models | Moliyaviy modellar qurish | chat |
| 66 | Update your financial model after earnings | Hisobotdan keyin moliyaviy modelni yangilash | cowork/excel/ppt |
| 67 | Forecast & scenario modeling | Prognoz va ssenariylar modellash | cowork |
| 68 | Stress-test your financial plan across scenarios | Moliyaviy rejani turli ssenariylarda sinash | chat |
| 69 | See budget futures side by side | Byudjet variantlarini yonma-yon ko'rish | chat |
| 70 | Explain a variance | Rejadan og'ishni tushuntirish | cowork |
| 71 | Variance to exec slides | Og'ishlarni rahbariyat slaydlariga aylantirish | cowork |
| 72 | Metrics deep-dive to narrative | Ko'rsatkichlarni chuqur tahlildan hikoyaga aylantirish | cowork |
| 73 | Draft investment memos | Investitsiya memorandumlarini yozish | chat |
| 74 | Draft a credit memo from spreads and statements with Claude for Excel | Excel'da kredit memorandumi tayyorlash | cowork/excel |
| 75 | Validate reserves and draft filing narrative with Claude for Excel | Excel'da zaxiralarni tekshirish va hisobot matni | cowork/excel |
| 76 | Evaluate a company from the science to the balance sheet | Kompaniyani ilmiy asosdan balansgacha baholash | chat |
| 77 | M&A diligence | Birlashish va sotib olishda tekshiruv | cowork |
| 78 | SOX & controls documentation | SOX va ichki nazorat hujjatlari | cowork |
| 79 | Find the cloud cost anomaly | Bulut xarajatlaridagi g'alati holatni topish | cowork |
| 80 | Understand and extend an inherited spreadsheet | Meros qolgan jadvalni tushunish va kengaytirish | chat |
| 81 | Answer the ad-hoc data question | Kutilmagan ma'lumot savoliga javob | cowork |
| 82 | Chart a metric from your data warehouse | Ma'lumotlar omboridan ko'rsatkich diagrammasi | tag |
| 83 | Chart your data before you commit to a reading | Xulosa qilishdan oldin ma'lumotni diagrammada ko'rish | chat |
| 84 | Verify statistics from raw data | Xom ma'lumotdan statistikani tekshirish | chat |
| 85 | Build analysis from browser charts and folder data | Brauzer diagrammalari va papka ma'lumotlaridan tahlil | cowork |
| 86 | Visualize program data | Dastur ma'lumotlarini vizuallashtirish | chat |

### Kadrlar (HR) va boshqaruv
| # | Inglizcha | O'zbekcha | Mahsulot |
|---|---|---|---|
| 87 | Open a new role | Yangi lavozim ochish | cowork |
| 88 | Offer process | Ishga taklif jarayoni | cowork |
| 89 | Interview debrief synthesis | Suhbat natijalarini umumlashtirish | cowork |
| 90 | Create new hire onboarding guides | Yangi xodimlar uchun moslashuv qo'llanmasi | chat |
| 91 | Reconcile headcount | Xodimlar sonini solishtirish | cowork |
| 92 | Draft your reports' performance reviews | Bo'ysunuvchilar faoliyati baholarini yozish | cowork |
| 93 | Performance review administrator | Faoliyatni baholash jarayonini boshqarish | cowork |
| 94 | Engagement survey to action plan | Xodimlar so'rovnomasidan harakat rejasigacha | cowork |
| 95 | Generate an AI policy | Kompaniya uchun AI siyosatini yozish | chat |
| 96 | Plan your career path | Karyera yo'lini rejalashtirish | chat |
| 97 | Practice case interviews with feedback | Keys-intervyularni fikr-mulohaza bilan mashq qilish | chat |

### Yuridik va muvofiqlik
| # | Inglizcha | O'zbekcha | Mahsulot |
|---|---|---|---|
| 98 | Contract redlining | Shartnomaga tuzatishlar kiritish | cowork |
| 99 | Contract redlining and negotiation | Shartnoma tuzatishlari va muzokara | chat |
| 100 | NDA triage at scale | Ko'p NDA'larni tez saralash | cowork |
| 101 | Legal research | Huquqiy tadqiqot | cowork |
| 102 | Outside counsel management | Tashqi yuristlar ishini boshqarish | cowork |
| 103 | Organize your legal workflows using Projects | Projects bilan yuridik ishlarni tartiblash | chat |
| 104 | Track discovery timelines and analyze patterns | Sud hujjatlari muddatlarini kuzatish va tahlil | chat |
| 105 | Regulatory and compliance | Normativ talablar va muvofiqlik | cowork |
| 106 | Prep scattered documents for a compliance audit | Tarqoq hujjatlarni audit uchun tayyorlash | cowork |
| 107 | Vendor risk review | Yetkazib beruvchi xavfini baholash | cowork |
| 108 | Prep the vendor negotiation | Yetkazib beruvchi bilan muzokaraga tayyorlanish | cowork |

### Mahsulot, dizayn va dasturlash
| # | Inglizcha | O'zbekcha | Mahsulot |
|---|---|---|---|
| 109 | PRD from a problem statement | Muammo tavsifidan mahsulot talablari hujjati (PRD) | cowork |
| 110 | Write the design doc or RFC | Dizayn hujjati yoki RFC yozish | cowork |
| 111 | Design spec from scattered threads | Tarqoq yozishmalardan dizayn spetsifikatsiyasi | cowork |
| 112 | Clickable prototype from real components | Haqiqiy komponentlardan bosiladigan prototip | cowork |
| 113 | Competitive teardown and heuristic audit | Raqobatchilar tahlili va evristik audit | cowork |
| 114 | Design system drift review | Dizayn tizimidan og'ishlarni tekshirish | cowork |
| 115 | Pattern consistency audit | Naqshlar izchilligini tekshirish | cowork |
| 116 | Launch readiness sweep | Ishga tushirishga tayyorlikni tekshirish | cowork |
| 117 | Feedback synthesis to prioritized themes | Fikrlarni ustuvor mavzularga aylantirish | cowork |
| 118 | Analyze patterns in user feedback | Foydalanuvchi fikrlaridagi qonuniyatlar | chat |
| 119 | Surface themes from all your feedback channels | Barcha kanallardagi fikrlardan mavzular | cowork |
| 120 | Synthesize user interviews into findings | Foydalanuvchi intervyularidan xulosalar | cowork |
| 121 | Transcript theme extractor | Transkriptdan mavzularni ajratish | cowork |
| 122 | Fix a reported bug with a draft PR | Xabar qilingan xatoni PR qoralamasi bilan tuzatish | tag |
| 123 | Draft the incident postmortem | Nosozlikdan keyingi tahlil hujjati | cowork |
| 124 | Support incident postmortem | Qo'llab-quvvatlashdagi nosozlik tahlili | cowork |
| 125 | On-call handoff brief | Navbatchilikni topshirish xulosasi | cowork |
| 126 | Write the sprint retro and on-call handoff | Sprint retrospektivasi va navbatchilik topshirig'i | cowork |
| 127 | Triage on-call alerts and diagnose incidents | Ogohlantirishlarni saralash va nosozliklarni aniqlash | tag |
| 128 | Triage escalations automatically and alert a person only for a P1 | Murojaatlarni avtomatik saralash, faqat P1 da odamni chaqirish | tag |
| 129 | Answer requests in the IT help channel | IT yordam kanalidagi so'rovlarga javob | tag |
| 130 | Source insights from your tools to build a deck | Vositalardan ma'lumot yig'ib taqdimot yasash | cowork |
| 131 | Turn research into presentations | Tadqiqotni taqdimotga aylantirish | chat |

### Ta'lim va ilm-fan
| # | Inglizcha | O'zbekcha | Mahsulot |
|---|---|---|---|
| 132 | Apply a formula as you learn it | Formulani o'rganayotib qo'llash | chat |
| 133 | Bring your whiteboard lesson to life | Doskadagi darsni jonlantirish | chat |
| 134 | Adapt a standard textbook page to every reading level | Darslik sahifasini har xil o'qish darajasiga moslash | cowork |
| 135 | Create custom course materials | Shaxsiy kurs materiallarini yaratish | chat |
| 136 | Plan your syllabus | O'quv dasturini rejalashtirish | chat |
| 137 | Map your understanding and build lessons from the gaps | Bilimingizni xaritaga solib, bo'shliqlardan dars tuzish | chat/excel |
| 138 | Visualize the mechanism behind an explanation | Tushuntirish ortidagi mexanizmni vizuallashtirish | chat |
| 139 | Debate practice with feedback | Munozarani fikr-mulohaza bilan mashq qilish | chat |
| 140 | Plan your literature review | Adabiyotlar sharhini rejalashtirish | chat |
| 141 | Map your lit review to surface the underlying debate | Adabiyotlar sharhidan asosiy bahsni topish | chat |
| 142 | Genomic data analysis | Genom ma'lumotlarini tahlil qilish | chat |
| 143 | Preclinical study analysis | Klinikagacha tadqiqotlarni tahlil qilish | chat |
| 144 | Turn transit time into research time | Yo'ldagi vaqtni tadqiqotga aylantirish | chat |

### Notijorat tashkilotlar
| # | Inglizcha | O'zbekcha | Mahsulot |
|---|---|---|---|
| 145 | See why donor retention beats acquisition | Nega homiylarni saqlash yangisini topishdan foydaliroq | chat |
| 146 | See your theory of change | O'zgarish nazariyangizni ko'rish | chat |
| 147 | Work through grant options in chat | Grant variantlarini suhbatda ko'rib chiqish | chat |
| 148 | Write an impact report | Ta'sir hisobotini yozish | chat |

### Shaxsiy hayot
| # | Inglizcha | O'zbekcha | Mahsulot |
|---|---|---|---|
| 149 | Build a custom bucket list | Shaxsiy orzular ro'yxatini tuzish | chat |
| 150 | Create a daily travel itinerary | Kunlik sayohat rejasi | chat |
| 151 | Research and compare travel destinations | Sayohat joylarini o'rganish va taqqoslash | chat |
| 152 | Create health and exercise notes | Salomatlik va mashq qaydlari | chat |
| 153 | Design a local foraging guide | Mahalliy o'simliklarni terish qo'llanmasi | chat |
| 154 | Thoughtful gift giving with Claude | Claude bilan o'ylangan sovg'a tanlash | chat |
