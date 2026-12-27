# -*- coding: utf-8 -*-

LEC6_DATA = {
    "id": "lec6",
    "number": 6,
    "short_label": "SocEng",
    "title": "Social Engineering",
    "instructor": "Dr. Alshaimaa Abo-alian",
    "faculty": "Faculty of Computer & Information Sciences, Ain Shams University",
    "badge": "L6: Psychology, Phishing & Redirection",
    "summary_html": """
    <div class="space-y-6 ar-block">
        <!-- Exam Hotspots Banner -->
        <div class="p-5 rounded-xl bg-gradient-to-l from-amber-950/60 via-slate-900 to-slate-900 border border-amber-500/50">
            <h3 class="text-lg font-bold text-amber-300 mb-2 flex items-center gap-2">
                <span>🎯</span> توقعات الامتحان ونقاط التركيز (<span class="en-inline">Exam Hotspots — L6</span>)
            </h3>
            <ul class="list-disc list-inside space-y-1.5 text-xs sm:text-sm text-slate-200">
                <li><strong>أسئلة السيناريوهات و <span class="en-inline">True/False</span> المتوقعة:</strong> التمييز بين <span class="en-inline text-cyan-300">Phishing</span> (رسائل عامة لملايين) vs <span class="en-inline text-cyan-300">Spear Phishing</span> (مخصصة لشخص بعد بحث) vs <span class="en-inline text-cyan-300">Whaling</span> (كبار المسؤولين والأثرياء CEO/CFO).</li>
                <li><strong>الفرق بين <span class="en-inline">Typosquatting</span> و <span class="en-inline">Pharming</span>:</strong> الأول بيستغل غلطة كتابة المستخدم (<span class="en-inline">amason.com</span>)، التاني بيغير الـ <span class="en-inline">DNS / Hosts file</span> حتى لو المستخدم كتب العنوان صح! والوقاية من الـ Pharming هي <span class="en-inline text-emerald-300">DNSSEC</span>.</li>
                <li><strong><span class="en-inline">Misinformation</span> vs <span class="en-inline">Disinformation</span>:</strong> الأول نشر معلومة غلط بدون نية خداع، التاني متعمد لإحداث ضرر.</li>
                <li><strong><span class="en-inline">Watering Hole</span> vs <span class="en-inline">Pretexting</span> vs <span class="en-inline">Baiting</span>:</strong> الـ <span class="en-inline">Watering Hole</span> بيخترق موقع مشهور عند فئة معينة؛ الـ <span class="en-inline">Pretexting</span> بيألف قصة/دور؛ الـ <span class="en-inline">Baiting</span> بيغريك بعرض مجاني أو USB مرمي.</li>
            </ul>
        </div>

        <!-- Section 1: Definition & 7 Psychological Triggers -->
        <div class="p-5 rounded-xl bg-slate-900/80 border border-slate-800">
            <h3 class="text-xl font-bold text-cyan-400 mb-3 flex items-center gap-2">
                <span>🧠</span> 1. تعريف <span class="en-inline">Social Engineering</span> والمحفزات النفسية الـ 7
            </h3>
            <p class="text-xs sm:text-sm text-slate-300 mb-3">
                الـ <strong class="text-cyan-300 en-inline">Social Engineering</strong> هو التلاعب بالبشر عشان يكشفوا معلومات سرية أو يعملوا تصرف يضعف الأمان. ده أقل هجوم في التكلفة وأعلى عائد لأن البشر هم الحلقة الأضعف (<span class="en-inline">Weakest Link</span>)، والتوعية بتحولهم لـ <strong class="text-emerald-300 en-inline">Human Firewall</strong>.
            </p>
            <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-2.5 text-xs text-slate-300">
                <div class="p-3 bg-slate-800/50 rounded border border-slate-700"><strong class="text-cyan-300 block en-inline">1. Authority</strong>انتحال صفة شخص ذي سلطة (المدير، الـ IT).</div>
                <div class="p-3 bg-slate-800/50 rounded border border-slate-700"><strong class="text-rose-300 block en-inline">2. Intimidation</strong>التخويف والتهديد بعواقب سلبية (إيقاف الحساب).</div>
                <div class="p-3 bg-slate-800/50 rounded border border-slate-700"><strong class="text-amber-300 block en-inline">3. Urgency</strong>المطالبة بتصرف فوري خلال دقائق عشان متفكرش.</div>
                <div class="p-3 bg-slate-800/50 rounded border border-slate-700"><strong class="text-emerald-300 block en-inline">4. Consensus</strong>الإقناع بإن "الكل عمل كده" (<span class="en-inline">Social Proof</span>).</div>
                <div class="p-3 bg-slate-800/50 rounded border border-slate-700"><strong class="text-purple-300 block en-inline">5. Scarcity</strong>الندرة: عرض محدود أو أخر فرصة.</div>
                <div class="p-3 bg-slate-800/50 rounded border border-slate-700"><strong class="text-blue-300 block en-inline">6. Familiarity</strong>التظاهر إنه زميل أو شخص مألوف.</div>
                <div class="p-3 bg-slate-800/50 rounded border border-slate-700 sm:col-span-2"><strong class="text-teal-300 block en-inline">7. Trust</strong>استغلال ثقة الناس في البراندات والمؤسسات المعروفة.</div>
            </div>
            <figure class="concept-fig mt-4 max-w-2xl mx-auto">
                <img src="assets/lec6/l6_ceo_trigger.webp" alt="Authority Trigger Example" loading="lazy" />
                <figcaption><span>🎭 مثال على استغلال السلطة (Authority Trigger: انتحال صفة CEO)</span><span class="font-mono text-cyan-400">🔍 Zoom</span></figcaption>
            </figure>
        </div>

        <!-- Section 2: Phishing & BEC -->
        <div class="p-5 rounded-xl bg-slate-900/80 border border-slate-800">
            <h3 class="text-xl font-bold text-cyan-400 mb-3 flex items-center gap-2">
                <span>🎣</span> 2. أنواع الـ <span class="en-inline">Phishing</span> و <span class="en-inline">Business Email Compromise (BEC)</span>
            </h3>
            <div class="grid grid-cols-1 md:grid-cols-2 gap-4 text-xs text-slate-300">
                <div class="p-3 bg-slate-800/50 rounded border border-slate-700 space-y-1.5">
                    <strong class="text-white block">عائلة الـ <span class="en-inline">Phishing</span>:</strong>
                    <div>• <strong class="text-cyan-300 en-inline">Phishing (Mass):</strong> إيميلات عامة لملايين الناس (تحية عامة مثل <span class="en-inline">Dear Customer</span>، دومين غلط، روابط مختصرة).</div>
                    <div>• <strong class="text-cyan-300 en-inline">Spear Phishing:</strong> هجوم مخصص لفرد معين بعد جمع معلوماته من السوشيال ميديا لزيادة المصداقية.</div>
                    <div>• <strong class="text-cyan-300 en-inline">Whaling:</strong> نوع من الـ <span class="en-inline">Spear Phishing</span> بيستهدف الـ "سمك الكبير" (<span class="en-inline">CEOs, CFOs, Wealthy individuals</span>).</div>
                    <div>• <strong class="text-cyan-300 en-inline">Vishing &amp; Smishing:</strong> <span class="en-inline">Vishing</span> = مكالمات صوتية، <span class="en-inline">Smishing</span> = رسائل SMS.</div>
                </div>
                <div class="p-3 bg-slate-800/50 rounded border border-slate-700 space-y-1.5">
                    <strong class="text-white block"><span class="en-inline">Business Email Compromise (BEC)</span>:</strong>
                    <p>المهاجم بيخترق أو ينتحل إيميل شخصية موثوقة داخل الشركة أو مورد لسرقة أموال أو بيانات:</p>
                    <div>1. <strong class="text-amber-300 en-inline">CEO / Executive Fraud:</strong> ينتحل صفة المدير ويطلب تحويل مالي عاجل من المحاسب.</div>
                    <div>2. <strong class="text-amber-300 en-inline">Bogus Invoice:</strong> ينتحل صفة مورد ويبعت فاتورة مزورة بحساب بنكي جديد.</div>
                    <div>3. <strong class="text-amber-300 en-inline">Attorney Impersonation:</strong> ينتحل محامي في نهاية اليوم لصعوبة التحقق.</div>
                </div>
            </div>
            <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3 mt-4">
                <figure class="concept-fig">
                    <img src="assets/lec6/l6_phishing.webp" alt="Types of Phishing Attacks" loading="lazy" />
                    <figcaption><span>🎣 أنواع الـ Phishing الـ 6</span><span class="font-mono text-cyan-400">🔍</span></figcaption>
                </figure>
                <figure class="concept-fig">
                    <img src="assets/lec6/l6_spear_domain.webp" alt="Spear Phishing Misspelled Domain" loading="lazy" />
                    <figcaption><span>🎯 Spear Phishing + دومين مزور</span><span class="font-mono text-cyan-400">🔍</span></figcaption>
                </figure>
                <figure class="concept-fig">
                    <img src="assets/lec6/l6_whaling.webp" alt="Whaling Attack" loading="lazy" />
                    <figcaption><span>🐋 Whaling (صيد الكبار)</span><span class="font-mono text-cyan-400">🔍</span></figcaption>
                </figure>
                <figure class="concept-fig">
                    <img src="assets/lec6/l6_bec_invoice.webp" alt="BEC Bogus Invoice" loading="lazy" />
                    <figcaption><span>🧾 BEC (فاتورة مزورة)</span><span class="font-mono text-cyan-400">🔍</span></figcaption>
                </figure>
            </div>
        </div>

        <!-- Section 3: Pretexting & Redirection -->
        <div class="p-5 rounded-xl bg-slate-900/80 border border-slate-800">
            <h3 class="text-xl font-bold text-cyan-400 mb-3 flex items-center gap-2">
                <span>🎭</span> 3. الـ <span class="en-inline">Pretexting</span> وطرق إعادة التوجيه (<span class="en-inline">Redirection Tactics</span>)
            </h3>
            <div class="grid grid-cols-1 md:grid-cols-3 gap-3 text-xs text-slate-300">
                <div class="p-3 bg-slate-800/50 rounded border border-slate-700">
                    <strong class="text-cyan-300 block mb-1"><span class="en-inline">Pretexting</span></strong>
                    تأليف سيناريو وقصة مقنعة ودور (فني IT، موظف بنك، مراجع) لانتزاع بيانات أو تنفيذ إجراء.
                </div>
                <div class="p-3 bg-slate-800/50 rounded border border-slate-700">
                    <strong class="text-amber-300 block mb-1"><span class="en-inline">Typosquatting</span></strong>
                    تسجيل دومينات بها أخطاء إملائية شائعة (زي <span class="en-inline">amason.com</span> أو <span class="en-inline">gogle.com</span>) لاصطياد اللي بيكتب URL غلط.
                </div>
                <div class="p-3 bg-slate-800/50 rounded border border-slate-700">
                    <strong class="text-rose-300 block mb-1"><span class="en-inline">Pharming</span></strong>
                    توجيه المستخدم لموقع مزيف <strong>حتى لو كتب الـ URL صح</strong> عن طريق تعديل <span class="en-inline">Local Hosts file</span> أو <span class="en-inline">DNS Cache Poisoning</span>. الحماية: <strong class="text-emerald-300 en-inline">DNSSEC</strong>.
                </div>
            </div>
            <div class="grid grid-cols-1 md:grid-cols-2 gap-3 mt-4">
                <figure class="concept-fig">
                    <img src="assets/lec6/l6_pretexting.webp" alt="Pretexting Attack" loading="lazy" />
                    <figcaption><span>🎬 Pretexting: تأليف سيناريو وهمي لإقناع الضحية</span><span class="font-mono text-cyan-400">🔍 Zoom</span></figcaption>
                </figure>
                <figure class="concept-fig">
                    <img src="assets/lec6/l6_pharming.webp" alt="Pharming DNS Redirection" loading="lazy" />
                    <figcaption><span>🔀 Pharming: تزوير الـ DNS لتوجيه المستخدم لموقع مزيف</span><span class="font-mono text-cyan-400">🔍 Zoom</span></figcaption>
                </figure>
            </div>
        </div>

        <!-- Section 4: Other Techniques & Defense -->
        <div class="p-5 rounded-xl bg-slate-900/80 border border-slate-800">
            <h3 class="text-xl font-bold text-cyan-400 mb-3 flex items-center gap-2">
                <span>🕳️</span> 4. أساليب أخرى (<span class="en-inline">Watering Hole, Baiting, Physical</span>) والدفاع
            </h3>
            <div class="grid grid-cols-1 md:grid-cols-2 gap-4 text-xs text-slate-300">
                <div class="space-y-1.5">
                    <div>• <strong class="text-cyan-300 en-inline">Misinformation vs Disinformation:</strong> الأولى معلومة غلط بدون قصد، الثانية متعمدة للإضرار (مثل خدعة امسح ملفات نظامك عشان فيها فيروس).</div>
                    <div>• <strong class="text-cyan-300 en-inline">Watering Hole Attack:</strong> المهاجم يخترق موقع صغير بتزوره فئة مستهدفة باستمرار عشان يصيب أجهزتهم (<span class="en-inline">Mitigation: AV, EDR, IDS/IPS</span>).</div>
                    <div>• <strong class="text-cyan-300 en-inline">Dumpster Diving:</strong> التفتيش في القمامة عن أوراق/فواتير (الحل: <span class="en-inline">Shredding &amp; Locked bins</span>).</div>
                    <div>• <strong class="text-cyan-300 en-inline">Baiting:</strong> طعم مغري (فلاشة USB في الموقف أو تحميل مجاني) يستغل الفضول (<span class="en-inline">Curiosity</span>).</div>
                    <div>• <strong class="text-cyan-300 en-inline">Tailgating / Piggybacking &amp; Shoulder Surfing:</strong> الدخول ورا موظف مصرح له من الباب، أو التلصص بالنظر على الـ PIN/الباسورد.</div>
                </div>
                <div class="p-3 bg-emerald-950/20 border border-emerald-700/40 rounded space-y-1.5">
                    <strong class="text-emerald-300 block">طرق الدفاع (<span class="en-inline">Human Firewall &amp; Controls</span>):</strong>
                    <div>1. حملات محاكاة التصيد (<span class="en-inline">Simulated Phishing</span>) والتدريب المستمر (<span class="en-inline">Micro-learning</span>).</div>
                    <div>2. ضد استغلال السلطة (<span class="en-inline">Authority</span>): تطبيق <strong class="en-inline">Separation of Duty</strong>، تأكيد ثنائي (<span class="en-inline">Second approval</span>)، ومعاودة الاتصال على أرقام رسمية معروفة (<span class="en-inline">Callback verification</span>).</div>
                </div>
            </div>
            <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-3 mt-4">
                <figure class="concept-fig">
                    <img src="assets/lec6/l6_mis_dis.webp" alt="Misinformation vs Disinformation" loading="lazy" />
                    <figcaption><span>📰 Misinformation vs Disinformation</span><span class="font-mono text-cyan-400">🔍</span></figcaption>
                </figure>
                <figure class="concept-fig">
                    <img src="assets/lec6/l6_watering_hole.webp" alt="Watering Hole Attack" loading="lazy" />
                    <figcaption><span>🕳️ Watering Hole Attack</span><span class="font-mono text-cyan-400">🔍</span></figcaption>
                </figure>
                <figure class="concept-fig">
                    <img src="assets/lec6/l6_dumpster.webp" alt="Dumpster Diving" loading="lazy" />
                    <figcaption><span>🗑️ Dumpster Diving</span><span class="font-mono text-cyan-400">🔍</span></figcaption>
                </figure>
                <figure class="concept-fig">
                    <img src="assets/lec6/l6_baiting.webp" alt="Baiting Attack" loading="lazy" />
                    <figcaption><span>🪝 Baiting (فلاشة/هدية)</span><span class="font-mono text-cyan-400">🔍</span></figcaption>
                </figure>
                <figure class="concept-fig">
                    <img src="assets/lec6/l6_tailgating.webp" alt="Tailgating & Piggybacking" loading="lazy" />
                    <figcaption><span>🚪 Tailgating / Piggybacking</span><span class="font-mono text-cyan-400">🔍</span></figcaption>
                </figure>
                <figure class="concept-fig">
                    <img src="assets/lec6/l6_shoulder.webp" alt="Shoulder Surfing" loading="lazy" />
                    <figcaption><span>👀 Shoulder Surfing</span><span class="font-mono text-cyan-400">🔍</span></figcaption>
                </figure>
            </div>
        </div>
    </div>
    """,
    "memory_aids": [
        {"title": "Phishing vs Spear vs Whaling", "content": "Phishing = شبكة صيد للكل | Spear = رمح موجه لشخص محدد | Whaling = صيد الحيتان (CEO / CFO / أثرياء)."},
        {"title": "Vishing vs Smishing", "content": "V = Voice (مكالمة تليفون) | S = SMS (رسالة نصية)."},
        {"title": "Typosquatting vs Pharming", "content": "Typosquatting = إنت كتبت الـ URL غلط (amason). Pharming = كتبت صح بس الـ DNS/Hosts خدعك (حله DNSSEC)."},
        {"title": "Misinformation vs Disinformation", "content": "Mis = Mistake (غلط غير مقصود) | Dis = Deliberate Deception (تضليل متعمد لإحداث ضرر)."},
        {"title": "Watering Hole", "content": "زي الأسد اللي بيستنى الفريسة عند بئر الميّه: المهاجم بيخترق موقع صغير الضحايا بيزوروه دايماً."},
        {"title": "Baiting", "content": "طُعم يستغل الفضول (Curiosity): فلاشة USB مرمية أو هدية مجانية فيها Malware."},
        {"title": "Tailgating vs Shoulder Surfing", "content": "Tailgating = دخول من باب آمن ورا موظف. Shoulder Surfing = بصّة من فوق كتفك لسرقة PIN/Password."},
        {"title": "Defense Against Authority", "content": "Separation of Duty + Callback على رقم رسمي معروف + تمكين الموظف يسأل ويتأكد."}
    ],
    "memory_drills_html": """
    <div class="p-5 rounded-2xl bg-slate-900/90 border border-cyan-500/30 space-y-4 ar-block">
        <h3 class="text-lg font-bold text-cyan-300 flex items-center gap-2">
            <span>🧠</span> إزاي تحفظ المحاضرة دي بسهولة؟ (<span class="en-inline">Memory Hacks &amp; Drills</span>)
        </h3>
        <div class="grid grid-cols-1 md:grid-cols-2 gap-4 text-xs sm:text-sm text-slate-300">
            <div class="p-4 rounded-xl bg-slate-950/80 border border-slate-800 space-y-2">
                <strong class="text-amber-300 block">1. شفرة التفرقة السريعة بين 4 هجمات متشابهة:</strong>
                <ul class="list-disc list-inside space-y-1">
                    <li><span class="en-inline">Pretexting</span> = تمثيل وقصة (<span class="en-inline">Story/Role</span>).</li>
                    <li><span class="en-inline">Baiting</span> = طُعم وفضول (<span class="en-inline">USB/Free Prize</span>).</li>
                    <li><span class="en-inline">Watering Hole</span> = كمين في موقع مشهور عند الضحايا.</li>
                    <li><span class="en-inline">Pharming</span> = تسميم الـ <span class="en-inline">DNS</span> (علاجه <span class="en-inline">DNSSEC</span>).</li>
                </ul>
            </div>
            <div class="p-4 rounded-xl bg-slate-950/80 border border-slate-800 space-y-2">
                <strong class="text-emerald-300 block">2. خطوات عملية في 3 دقايق لتثبيت المحاضرة:</strong>
                <ul class="space-y-1.5">
                    <li>✅ افتكر مثال إيميل الجامعة في السلايد: جمع 4 محفزات نفسية (<span class="en-inline">Authority, Intimidation, Urgency, Consensus</span>) في رسالة واحدة!</li>
                    <li>✅ اربط كلمة <span class="en-inline">DNSSEC</span> بهجوم <span class="en-inline">Pharming</span>، وربط <span class="en-inline">Shredding</span> بهجوم <span class="en-inline">Dumpster Diving</span>.</li>
                </ul>
            </div>
        </div>
    </div>
    """,
    "mcqs": [
        {
            "id": 1,
            "q": "Why does social engineering remain the lowest-cost, highest-yield attack vector?",
            "options": [
                "Because firewalls cannot filter HTTP traffic.",
                "Because humans are often the weakest link and attackers exploit psychology instead of code.",
                "Because symmetric encryption is easily broken.",
                "Because operating systems have no access control."
            ],
            "ans": "B",
            "explanation": "الهندسة الاجتماعية تعتمد على التلاعب النفسي بالبشر (<span class='en-inline'>Weakest Link</span>) بدل استغلال ثغرات برمجية معقدة."
        },
        {
            "id": 2,
            "q": "An email threatens 'Your university account will be permanently suspended within 30 minutes if you do not verify immediately.' Which psychological triggers are primarily exploited?",
            "options": [
                "Scarcity and Familiarity",
                "Intimidation and Urgency",
                "Consensus and Scarcity",
                "Trust and Curiosity"
            ],
            "ans": "B",
            "explanation": "التهديد بإيقاف الحساب = <strong class='en-inline'>Intimidation</strong>، والمهلة 30 دقيقة = <strong class='en-inline'>Urgency</strong>."
        },
        {
            "id": 3,
            "q": "An attacker researches an employee's public LinkedIn profile and colleagues to craft a highly personalized malicious email. This attack is:",
            "options": ["Mass Phishing", "Spear Phishing", "Typosquatting", "Pharming"],
            "ans": "B",
            "explanation": "جمع معلومات شخصية عن ضحية محددة لإرسال رسالة مخصصة يُسمى <strong class='en-inline'>Spear Phishing</strong>."
        },
        {
            "id": 4,
            "q": "A Whaling attack is a specialized form of spear phishing that targets:",
            "options": [
                "SMS users exclusively",
                "Voice phone lines",
                "Senior executives (CEOs/CFOs) or wealthy individuals",
                "Local DNS host files"
            ],
            "ans": "C",
            "explanation": "<strong class='en-inline'>Whaling</strong> يستهدف كبار التنفيذيين (<span class='en-inline'>CEOs, CFOs</span>) والأشخاص ذوي المناصب أو الثروات الكبيرة."
        },
        {
            "id": 5,
            "q": "What is the difference between Vishing and Smishing?",
            "options": [
                "Vishing uses voice phone calls; Smishing uses SMS text messages.",
                "Vishing targets servers; Smishing targets routers.",
                "Vishing uses DNS poisoning; Smishing uses USB drives.",
                "They are identical terms for email phishing."
            ],
            "ans": "A",
            "explanation": "<span class='en-inline'>Vishing (Voice Phishing)</span> بالمكالمات الهاتفية، و<span class='en-inline'>Smishing</span> برسائل الـ <span class='en-inline'>SMS</span>."
        },
        {
            "id": 6,
            "q": "An attacker impersonates a supplier and sends a fake invoice with updated bank account details to redirect a company's payment. Which BEC type is this?",
            "options": ["CEO Fraud", "Bogus Invoice (Invoice Fraud)", "Attorney Impersonation", "Watering Hole"],
            "ans": "B",
            "explanation": "انتحال صفة مورد وإرسال فاتورة مزورة لتغيير حساب التحويل هو <strong class='en-inline'>Bogus Invoice</strong>."
        },
        {
            "id": 7,
            "q": "Which social engineering technique relies on inventing a believable role and backstory (e.g., IT technician resetting a password) to extract credentials?",
            "options": ["Pretexting", "Tailgating", "Dumpster Diving", "Typosquatting"],
            "ans": "A",
            "explanation": "تأليف قصة ودور مزيف لإقناع الضحية بتسليم معلومات اسمه <strong class='en-inline'>Pretexting</strong>."
        },
        {
            "id": 8,
            "q": "Registering 'amason.com' to capture users who accidentally misspell 'amazon.com' in their browser is known as:",
            "options": ["Pharming", "Typosquatting", "DNS Hijacking", "Watering Hole"],
            "ans": "B",
            "explanation": "تسجيل دومينات بأخطاء إملائية شائعة لاستغلال أخطاء الكتابة يُسمى <strong class='en-inline'>Typosquatting</strong>."
        },
        {
            "id": 9,
            "q": "In which attack is a user redirected to a malicious website EVEN WHEN they type the exact correct URL into the browser?",
            "options": ["Typosquatting", "Pharming", "Shoulder Surfing", "Baiting"],
            "ans": "B",
            "explanation": "في <strong class='en-inline'>Pharming</strong> يتم التلاعب بالـ <span class='en-inline'>Hosts file</span> أو تسميم الـ <span class='en-inline'>DNS</span> فالمستخدم يروح لموقع مزيف حتى لو كتب العنوان صح."
        },
        {
            "id": 10,
            "q": "Which technology provides cryptographic signing of DNS records to mitigate Pharming (DNS cache poisoning) attacks?",
            "options": ["HSTS", "DNSSEC", "VPN", "VLAN"],
            "ans": "B",
            "explanation": "<strong class='en-inline'>DNSSEC</strong> يضيف توقيع رقمي لبيانات الـ DNS لضمان صحتها ومنع الـ <span class='en-inline'>DNS Poisoning</span>."
        },
        {
            "id": 11,
            "q": "How does Disinformation differ from Misinformation?",
            "options": [
                "Disinformation is spread unintentionally; Misinformation is deliberate.",
                "Disinformation is false information deliberately crafted to deceive and cause harm; Misinformation is spread without malicious intent.",
                "Misinformation only occurs over SMS.",
                "There is no difference between them."
            ],
            "ans": "B",
            "explanation": "<span class='en-inline'>Misinformation</span> خطأ غير مقصود، بينما <strong class='en-inline'>Disinformation</strong> تضليل متعمد لإحداث ضرر."
        },
        {
            "id": 12,
            "q": "An attacker compromises an academic blog frequently visited by researchers of a target organization in order to infect their devices. This is a:",
            "options": ["Watering Hole attack", "Baiting attack", "Piggybacking attack", "BEC attack"],
            "ans": "A",
            "explanation": "اختراق موقع تزوره الفئة المستهدفة باستمرار لإصابتهم اسمه <strong class='en-inline'>Watering Hole Attack</strong>."
        },
        {
            "id": 13,
            "q": "Why are Watering Hole attacks hard for an organization to prevent at the external website level?",
            "options": [
                "Because the websites use quantum encryption.",
                "Because the organization has no direct control over the security of external third-party websites visited by employees.",
                "Because Watering Hole attacks only target offline USB drives.",
                "Because DNSSEC disables endpoint antivirus."
            ],
            "ans": "B",
            "explanation": "المؤسسة لا تتحكم في أمان المواقع الخارجية، لذلك تعتمد على الحماية المحلية مثل <span class='en-inline'>Antimalware, EDR, IDS/IPS</span>."
        },
        {
            "id": 14,
            "q": "Searching through an organization's trash bins for discarded printouts, invoices, or org charts is called:",
            "options": ["Shoulder Surfing", "Dumpster Diving", "Tailgating", "Baiting"],
            "ans": "B",
            "explanation": "البحث في القمامة عن مستندات ومعلومات مساعدة للهجوم اسمه <strong class='en-inline'>Dumpster Diving</strong> (والحل هو <span class='en-inline'>Shredding</span>)."
        },
        {
            "id": 15,
            "q": "Leaving malware-infected USB drives in a company parking lot to trigger employee curiosity is an example of:",
            "options": ["Baiting", "Pharming", "Vishing", "Attorney Impersonation"],
            "ans": "A",
            "explanation": "وضع طُعم مثل فلاشة USB لاستغلال فضول الضحية اسمه <strong class='en-inline'>Baiting</strong>."
        },
        {
            "id": 16,
            "q": "An attacker carrying heavy boxes follows an authorized employee through a badge-protected door by exploiting human courtesy. This physical attack is:",
            "options": ["Shoulder Surfing", "Tailgating / Piggybacking", "Watering Hole", "Typosquatting"],
            "ans": "B",
            "explanation": "التسلل خلف شخص مصرح له عبر باب مؤمّن اسمه <strong class='en-inline'>Tailgating / Piggybacking</strong>."
        },
        {
            "id": 17,
            "q": "Directly observing someone typing their ATM PIN or password in an airport or office is called:",
            "options": ["Pretexting", "Shoulder Surfing", "Dumpster Diving", "Smishing"],
            "ans": "B",
            "explanation": "مراقبة الشخص بالنظر أثناء كتابة الـ PIN أو الباسورد اسمها <strong class='en-inline'>Shoulder Surfing</strong>."
        },
        {
            "id": 18,
            "q": "What is the most effective administrative defense against Authority-exploitation BEC requests for urgent wire transfers?",
            "options": [
                "Removing all spam filters.",
                "Separation of duty, second-person approval, and callback verification using official known numbers.",
                "Sharing the CEO's password with finance staff.",
                "Replacing HTTPS with HTTP."
            ],
            "ans": "B",
            "explanation": "فصل المهام (<span class='en-inline'>Separation of Duty</span>)، الموافقة الثنائية، والاتصال بالرقم الرسمي المعروف تمنع احتيال انتحال المدير."
        },
        {
            "id": 19,
            "q": "Which tell-tale sign commonly identifies a mass phishing email?",
            "options": [
                "Cryptographically signed DNSSEC headers",
                "Generic greetings like 'Dear Customer', mismatched sender domains, and urgent suspicious links",
                "Valid callback verification from an internal extension",
                "Mandatory biometric verification"
            ],
            "ans": "B",
            "explanation": "التحية العامة (<span class='en-inline'>Dear Customer</span>)، الدومين المزور، والروابط المشبوهة والاستعجال من أبرز علامات الـ <span class='en-inline'>Phishing</span>."
        },
        {
            "id": 20,
            "q": "In Security Awareness programs, what is the goal of simulated phishing campaigns and micro-learning?",
            "options": [
                "To replace firewalls completely.",
                "To turn humans from the weakest link into active sensors (the Human Firewall).",
                "To perform DNS cache poisoning on competitors.",
                "To allow employees to use unapproved Shadow IT tools."
            ],
            "ans": "B",
            "explanation": "الهدف تحويل الموظفين من أضعف حلقة لـ <strong class='en-inline'>Human Firewall</strong> ومستشعرات نشطة تكتشف الهجمات وتبلغ عنها."
        }
    ]
}
