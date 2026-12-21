# -*- coding: utf-8 -*-
"""VAT categories and their rate (21/12/2026), read by lot7.py for the VAT calculator (menu + table), in fr/en/ar.
Source: Code général des impôts 2026 (DGI), articles 89 (taxable), 91 (exempt, no deduction), 92 (exempt, deduction), 99 (20% / 10%).
Codes: n = 20% standard | r = 10% with deduction | s = 10% without deduction | d = exempt with deduction | x = exempt without | h = outside VAT.
Goods and services that no article lists as reduced or exempt are at the 20% standard rate (art. 99-A).
Not included on purpose: the sale of sand (the press disagrees on whether the 2027 Finance Law kept its exemption) and the exemptions
reserved for one named foundation, agency or project."""
RATE = {'n': 20, 'r': 10, 's': 10, 'd': 0, 'x': 0, 'h': 0}
A, B1, B2 = '99-A', '99-B-1°', '99-B-2°'

# (theme fr, en, ar), [(code, article, fr, en, ar), ...]
CATS = [
    (('Alimentation', 'Food', 'المواد الغذائية'), [
        ('x', '91-I-A-1°', 'Pain, farine, semoule, couscous', 'Bread, flour, semolina, couscous', 'الخبز والدقيق والسميد والكسكس'),
        ('x', '91-I-A-1°', 'Pâtes courtes non cuites et non farcies', 'Short pasta, uncooked and unfilled', 'العجائن القصيرة غير المطبوخة وغير المحشوة'),
        ('r', B1, 'Autres pâtes alimentaires', 'Other pasta', 'العجائن الغذائية الأخرى'),
        ('x', '91-I-A-2°', 'Lait et crème frais, beurre', 'Fresh milk and cream, butter', 'الحليب والقشدة الطريان والزبدة'),
        ('x', '91-I-A-9°', 'Lait en poudre', 'Powdered milk', 'الحليب المجفف'),
        ('n', A, 'Yaourt, fromage et autres produits laitiers', 'Yoghurt, cheese and other dairy products', 'الياغورت والجبن ومشتقات الحليب الأخرى'),
        ('x', '91-I-A-6°', 'Viande fraîche ou congelée', 'Fresh or frozen meat', 'اللحوم الطرية أو المجمدة'),
        ('x', '91-I-A-5°', 'Poisson frais ou congelé', 'Fresh or frozen fish', 'السمك الطري أو المجمد'),
        ('x', '91-I-A-8°', 'Conserves de sardines', 'Canned sardines', 'مصبرات السردين'),
        ('r', B1, 'Huile alimentaire (sauf huile de palme)', 'Cooking oil (except palm oil)', 'زيوت المائدة (ما عدا زيت النخيل)'),
        ('x', '91-I-A-7°', 'Huile d’olive artisanale', 'Olive oil from traditional mills', 'زيت الزيتون التقليدي'),
        ('r', B1, 'Sucre raffiné', 'Refined sugar', 'السكر المصفى'),
        ('x', '91-I-A-3°', 'Sucre brut', 'Raw sugar', 'السكر الخام'),
        ('r', B1, 'Riz usiné', 'Milled rice', 'الأرز المصنع'),
        ('r', B1, 'Sel de cuisine', 'Table salt', 'ملح الطعام'),
        ('x', '91-I-A-4°', 'Dattes conditionnées produites au Maroc', 'Packaged dates grown in Morocco', 'التمور الملففة المنتجة في المغرب'),
        ('n', A, 'Thé et café (en paquet)', 'Tea and coffee (packaged)', 'الشاي والقهوة (معلبان)'),
        ('n', A, 'Eau en bouteille, jus, sodas', 'Bottled water, juice, soft drinks', 'الماء المعبأ والعصائر والمشروبات الغازية'),
        ('n', A, 'Biscuits, chocolat, confiserie', 'Biscuits, chocolate, sweets', 'البسكويت والشوكولاتة والحلويات'),
    ]),
    (('Restaurants, hôtels et culture', 'Restaurants, hotels and culture', 'المطاعم والفنادق والثقافة'), [
        ('r', B1, 'Restaurant et café (sur place)', 'Restaurants and cafés (eating in)', 'المطاعم والمقاهي (الاستهلاك في عين المكان)'),
        ('r', B1, 'Hôtel et hébergement touristique', 'Hotels and tourist accommodation', 'الفنادق والإيواء السياحي'),
        ('r', B1, 'Billets de cinéma, théâtre, musée', 'Cinema, theatre and museum tickets', 'تذاكر السينما والمسرح والمتاحف'),
        ('r', B1, 'Œuvres et objets d’art', 'Works of art', 'التحف والأعمال الفنية'),
        ('x', '91-I-E-1°', 'Livres et journaux', 'Books and newspapers', 'الكتب والجرائد'),
    ]),
    (('Énergie et eau', 'Energy and water', 'الطاقة والماء'), [
        ('n', A, 'Électricité', 'Electricity', 'الكهرباء'),
        ('r', B1, 'Électricité vendue par un producteur d’énergie renouvelable', 'Electricity sold by a renewable-energy producer', 'الكهرباء التي يبيعها منتجو الطاقات المتجددة'),
        ('d', '92-I-55°', 'Eau du robinet à la maison, assainissement', 'Household tap water and sewerage', 'الماء الشروب المنزلي والتطهير السائل'),
        ('r', B1, 'Eau du réseau et assainissement hors usage domestique', 'Mains water and sewerage, non-household use', 'ماء الشبكة والتطهير لغير الاستعمال المنزلي'),
        ('r', B1, 'Gaz butane et propane', 'Butane and propane gas', 'غاز البوتان والبروبان'),
        ('r', B1, 'Essence et gasoil', 'Petrol and diesel', 'البنزين والغازوال'),
        ('r', B1, 'Panneaux photovoltaïques, chauffe-eau solaires', 'Solar panels and solar water heaters', 'الألواح الشمسية وسخانات الماء الشمسية'),
        ('r', B1, 'Bois de feu, charbon de bois', 'Firewood and charcoal', 'حطب التدفئة والفحم الخشبي'),
    ]),
    (('Transport et véhicules', 'Transport and vehicles', 'النقل والسيارات'), [
        ('r', B1, 'Transport urbain (bus, tramway)', 'City transport (bus, tram)', 'النقل الحضري (الحافلة والترامواي)'),
        ('r', B1, 'Transport routier de voyageurs ou de marchandises', 'Road transport of passengers or goods', 'النقل الطرقي للمسافرين أو البضائع'),
        ('n', A, 'Train', 'Train', 'القطار'),
        ('d', '92-I-35°', 'Transport international', 'International transport', 'النقل الدولي'),
        ('r', B1, 'Voiture « économique » (au sens du CGI)', '“Economy car” (as defined by the tax code)', 'السيارة «الاقتصادية» (حسب المدونة العامة للضرائب)'),
        ('n', A, 'Autres voitures neuves, pièces, réparation', 'Other new cars, parts, repairs', 'السيارات الجديدة الأخرى وقطع الغيار والإصلاح'),
    ]),
    (('Santé et école', 'Health and school', 'الصحة والمدرسة'), [
        ('d', '92-I-19°', 'Médicaments', 'Medicines', 'الأدوية'),
        ('x', '91-VI-1°', 'Médecin, clinique, laboratoire d’analyses', 'Doctors, clinics, medical laboratories', 'الأطباء والمصحات ومختبرات التحاليل'),
        ('n', A, 'Cosmétiques et produits de beauté', 'Cosmetics and beauty products', 'مستحضرات التجميل'),
        ('x', '91-I-E-4°', 'Fournitures scolaires', 'School supplies', 'اللوازم المدرسية'),
        ('x', '91-V-4°', 'Cantine, transport et loisirs scolaires (école privée)', 'School meals, transport and activities (private school)', 'الإطعام والنقل والترفيه المدرسي (التعليم الخصوصي)'),
    ]),
    (('Logement et travaux', 'Housing and building work', 'السكن والأشغال'), [
        ('n', A, 'Travaux, construction, rénovation', 'Building work and renovation', 'أشغال البناء والترميم'),
        ('n', A, 'Logement neuf vendu par un promoteur', 'New home sold by a developer', 'سكن جديد يبيعه منعش عقاري'),
        ('d', '92-I-28°', 'Logement social (50 à 80 m², 250 000 DH HT maximum)', 'Social housing (50 to 80 m², MAD 250,000 before tax at most)', 'السكن الاجتماعي (من 50 إلى 80 م²، 250.000 درهم دون ضريبة كحد أقصى)'),
        ('n', A, 'Location meublée ou local professionnel équipé', 'Furnished rental or equipped business premises', 'كراء مفروش أو محل مهني مجهز'),
        ('h', '89', 'Logement loué vide', 'Home rented unfurnished', 'سكن مكترى فارغ'),
    ]),
    (('Banque et assurance', 'Banking and insurance', 'البنك والتأمين'), [
        ('r', B1, 'Intérêts de crédit et commissions bancaires', 'Loan interest and bank fees', 'فوائد القروض والعمولات البنكية'),
        ('r', B1, 'Financement participatif (Mourabaha, Salam, Istisna’a)', 'Participatory finance (Murabaha, Salam, Istisna’a)', 'التمويل التشاركي (المرابحة والسلم والاستصناع)'),
        ('r', B1, 'Sociétés de bourse, actions et parts d’OPCVM', 'Stockbrokers, mutual fund shares and units', 'شركات البورصة وأسهم وحصص هيئات التوظيف الجماعي'),
        ('x', '91-I-D-3°', 'Assurance (soumise à sa propre taxe)', 'Insurance (has its own tax)', 'التأمين (يخضع لضريبة خاصة به)'),
        ('s', B2, 'Commissions des courtiers d’assurance', 'Insurance brokers’ commissions', 'عمولات وسطاء التأمين'),
        ('x', '91-VII', 'Microcrédit', 'Microcredit', 'القروض الصغرى'),
    ]),
    (('Services et achats courants', 'Services and everyday purchases', 'الخدمات والمشتريات اليومية'), [
        ('n', A, 'Comptable, avocat, notaire, architecte, conseil', 'Accountant, lawyer, notary, architect, consulting', 'المحاسب والمحامي والموثق والمهندس والاستشارة'),
        ('n', A, 'Informatique, publicité, marketing', 'IT, advertising, marketing', 'المعلوميات والإشهار والتسويق'),
        ('n', A, 'Téléphone et internet', 'Phone and internet', 'الهاتف والإنترنت'),
        ('n', A, 'Vêtements, meubles, électroménager, électronique', 'Clothes, furniture, appliances, electronics', 'الملابس والأثاث والأجهزة المنزلية والإلكترونية'),
        ('x', '91-I-A-10°', 'Savon de ménage (en morceaux ou en pain)', 'Household soap (bars or blocks)', 'صابون التنظيف المنزلي (قطع أو ألواح)'),
        ('x', '91-I-C-4°', 'Tapis artisanal marocain', 'Handmade Moroccan rugs', 'الزربية المغربية التقليدية'),
        ('x', '91-I-D-1°', 'Bijoux en métaux précieux fabriqués au Maroc', 'Precious-metal jewellery made in Morocco', 'الحلي من المعادن النفيسة المصنوعة في المغرب'),
        ('x', '91-II-2°', 'Hammam, douche publique, four traditionnel', 'Hammam, public showers, traditional oven', 'الحمام والرشاشات العمومية والفران التقليدي'),
        ('x', '91-II-3°', 'Petit fabricant ou prestataire, hors professions libérales (500 000 DH par an maximum)', 'Small maker or service provider, not the liberal professions (MAD 500,000 a year at most)', 'صانع أو مقدم خدمات صغير، ما عدا المهن الحرة (500.000 درهم في السنة كحد أقصى)'),
        ('h', '', 'Auto-entrepreneur', 'Self-employed auto-entrepreneur', 'المقاول الذاتي'),
    ]),
    (('Agriculture, pêche, industrie et export', 'Farming, fishing, industry and export', 'الفلاحة والصيد والصناعة والتصدير'), [
        ('h', '87', 'Récolte vendue par l’agriculteur', 'Crops sold by the farmer', 'المحصول الذي يبيعه الفلاح'),
        ('d', '92-I-3° / 4°', 'Engrais et matières fertilisantes', 'Fertilisers', 'الأسمدة والمواد المخصبة'),
        ('d', '92-I-5°', 'Tracteur, irrigation, produits phytosanitaires (usage agricole)', 'Tractors, irrigation, crop protection (farm use)', 'الجرار والسقي ومواد وقاية النباتات (استعمال فلاحي)'),
        ('r', B1, 'Autre matériel agricole de la liste de l’article 99', 'Other farm equipment listed in article 99', 'معدات فلاحية أخرى واردة في لائحة المادة 99'),
        ('x', '91-I-C-6°', 'Pompe à eau solaire (usage agricole)', 'Solar water pump (farm use)', 'مضخة ماء بالطاقة الشمسية (استعمال فلاحي)'),
        ('r', B1, 'Aliments pour bétail et volaille', 'Feed for livestock and poultry', 'أعلاف الماشية والدواجن'),
        ('r', B1, 'Engins et filets de pêche professionnelle', 'Professional fishing gear and nets', 'معدات وشباك الصيد المهني'),
        ('r', B1, 'Bois en grumes, liège naturel', 'Raw timber, natural cork', 'الخشب الخام والفلين الطبيعي'),
        ('x', '91-I-C-5°', 'Métaux et matières de récupération', 'Scrap metal and recovered materials', 'المعادن والمواد المسترجعة'),
        ('d', '92-I-6°', 'Biens d’investissement (36 premiers mois d’activité)', 'Capital goods (first 36 months of business)', 'سلع الاستثمار (36 شهرًا الأولى من النشاط)'),
        ('d', '92-I-1°', 'Exportation de biens ou de services', 'Export of goods or services', 'تصدير السلع أو الخدمات'),
    ]),
]

TXT = {
    'fr': {'cat': 'Produit ou service', 'manual': 'Choisis une catégorie (ou un taux plus bas)', 'zero': 'Exonéré ou hors TVA (0 %)', 'exo': 'Exonéré', 'out': 'Hors TVA', 'pct': '{r} %',
           'h': 'Toutes les catégories et leur taux de TVA', 'p': 'Tape un mot pour trouver ton produit. Tout ce qui n’est ni exonéré ni au taux réduit est à 20 %.', 'find': 'Chercher (riz, hôtel, médicament…)',
           'none': 'Aucune catégorie trouvée. Un produit absent des listes du Code des impôts est au taux normal de 20 %.', 'head': ['Produit ou service', 'TVA', 'Article du CGI'],
           'note': 'Liste établie à partir du Code général des impôts 2026. Les exonérations réservées à une fondation, une agence ou un projet précis n’y sont pas. Certains avantages demandent des conditions ou une formalité : en cas de doute, vérifie auprès de la DGI ou de ton comptable.',
           'price': 'Prix sans TVA', 'vat0': 'TVA',
           'reg': {'n': 'Taux normal de 20 %.', 'r': 'Taux réduit de 10 %, avec droit à déduction.', 's': 'Taux réduit de 10 %, sans droit à déduction : le vendeur ne récupère pas la TVA de ses achats.',
                   'd': 'Exonéré avec droit à déduction : pas de TVA sur la facture, et le vendeur peut récupérer la TVA de ses achats.', 'x': 'Exonéré sans droit à déduction : pas de TVA sur la facture, et le vendeur ne récupère pas la TVA de ses achats.',
                   'h': 'Hors du champ de la TVA : pas de TVA à facturer.'}, 'art': 'CGI, article {a}.'},
    'en': {'cat': 'Product or service', 'manual': 'Pick a category (or a rate below)', 'zero': 'Exempt or outside VAT (0%)', 'exo': 'Exempt', 'out': 'No VAT', 'pct': '{r}%',
           'h': 'Every category and its VAT rate', 'p': 'Type a word to find your product. Anything that is neither exempt nor at the reduced rate is at 20%.', 'find': 'Search (rice, hotel, medicine…)',
           'none': 'No category found. A product missing from the tax code lists is at the 20% standard rate.', 'head': ['Product or service', 'VAT', 'Tax code article'],
           'note': 'List drawn from the 2026 tax code (CGI). Exemptions reserved for one named foundation, agency or project are left out. Some benefits need conditions or paperwork: if unsure, check with the DGI or your accountant.',
           'price': 'Price without VAT', 'vat0': 'VAT',
           'reg': {'n': '20% standard rate.', 'r': '10% reduced rate, with the right to deduct.', 's': '10% reduced rate, without the right to deduct: the seller cannot recover VAT on purchases.',
                   'd': 'Exempt with the right to deduct: no VAT on the invoice, and the seller can recover VAT on purchases.', 'x': 'Exempt without the right to deduct: no VAT on the invoice, and the seller cannot recover VAT on purchases.',
                   'h': 'Outside the scope of VAT: no VAT to charge.'}, 'art': 'Tax code (CGI), article {a}.'},
    'ar': {'cat': 'المنتج أو الخدمة', 'manual': 'اختر فئة (أو سعرًا أسفله)', 'zero': 'معفى أو خارج الضريبة (0٪)', 'exo': 'معفى', 'out': 'خارج الضريبة', 'pct': '{r}٪',
           'h': 'كل الفئات وسعر الضريبة المطبق عليها', 'p': 'اكتب كلمة لتجد منتجك. كل ما ليس معفى ولا خاضعًا للسعر المخفض يخضع لسعر 20٪.', 'find': 'ابحث (الأرز، فندق، دواء…)',
           'none': 'لم نجد أي فئة. المنتج غير الوارد في لوائح المدونة العامة للضرائب يخضع للسعر العادي 20٪.', 'head': ['المنتج أو الخدمة', 'الضريبة', 'مادة المدونة'],
           'note': 'لائحة مستخرجة من المدونة العامة للضرائب 2026. لا تشمل الإعفاءات المخصصة لمؤسسة أو وكالة أو مشروع بعينه. بعض الامتيازات تتطلب شروطًا أو إجراءات: عند الشك، تحقق لدى المديرية العامة للضرائب أو محاسبك.',
           'price': 'الثمن دون ضريبة', 'vat0': 'الضريبة',
           'reg': {'n': 'السعر العادي 20٪.', 'r': 'السعر المخفض 10٪ مع الحق في الخصم.', 's': 'السعر المخفض 10٪ دون الحق في الخصم: لا يسترجع البائع الضريبة على مشترياته.',
                   'd': 'معفى مع الحق في الخصم: لا ضريبة في الفاتورة، ويمكن للبائع استرجاع الضريبة على مشترياته.', 'x': 'معفى دون الحق في الخصم: لا ضريبة في الفاتورة، ولا يسترجع البائع الضريبة على مشترياته.',
                   'h': 'خارج نطاق الضريبة على القيمة المضافة: لا ضريبة تُفوتر.'}, 'art': 'المدونة العامة للضرائب، المادة {a}.'},
}
IDX = {'fr': 0, 'en': 1, 'ar': 2}
