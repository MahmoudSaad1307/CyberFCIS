# -*- coding: utf-8 -*-

LEC7_DATA = {
    "id": "lec7",
    "number": 7,
    "short_label": "Malware I",
    "title": "Malware Analysis I (Propagation & Types)",
    "instructor": "Dr. Alshaimaa Abo-alian",
    "faculty": "Faculty of Computer & Information Sciences, Ain Shams University",
    "badge": "L7: Virus, Worm, Trojan & Concealment",
    "summary_html": """
    <div class="space-y-6 ar-block">
        <!-- Exam Hotspots Banner -->
        <div class="p-5 rounded-xl bg-gradient-to-l from-amber-950/60 via-slate-900 to-slate-900 border border-amber-500/50">
            <h3 class="text-lg font-bold text-amber-300 mb-2 flex items-center gap-2">
                <span>🎯</span> توقعات الامتحان ونقاط التركيز (<span class="en-inline">Exam Hotspots — L7</span>)
            </h3>
            <ul class="list-disc list-inside space-y-1.5 text-xs sm:text-sm text-slate-200">
                <li><strong>المقارنة الثلاثية المضمونة (<span class="en-inline">Virus vs Worm vs Trojan</span>):</strong>
                    <span class="en-inline">Virus</span> (يتطلب ملف مضيف <span class="en-inline">Host</span> وتدخل مستخدم، ويتكاثر) vs <span class="en-inline">Worm</span> (مستقل تماماً، ينتشر عبر الشبكة أوتوماتيك بدون تدخل مستخدم) vs <span class="en-inline">Trojan</span> (يخدع المستخدم كبرنامج سليم ولا يتكاثر ذاتياً!).</li>
                <li><strong>تصنيف الفيروسات حسب الهدف vs حسب الإخفاء (<span class="en-inline">Target vs Concealment</span>):</strong> <span class="en-inline">Boot Sector (MBR), File Infector (.exe/.dll), Macro (Word/Excel/Melissa), Multipartite, Fileless (RAM)</span> مقابل <span class="en-inline">Encrypted, Polymorphic, Metamorphic, Stealth</span>.</li>
                <li><strong>مصطلحات شائعة في أسئلة الـ <span class="en-inline">MCQ</span> بالسلايدز:</strong> <span class="en-inline">Malvertising</span> (إعلانات خبيثة في مواقع سليمة)، <span class="en-inline">Drive-by Download</span> (تحميل تلقائي بدون كليك)، <span class="en-inline">Bloatware</span> (برامج مصنع غير مرغوبة)، <span class="en-inline">Logic Bomb</span>، و <span class="en-inline">RAT</span>.</li>
            </ul>
        </div>

        <!-- Section 1: Landscape & Taxonomy -->
        <div class="p-5 rounded-xl bg-slate-900/80 border border-slate-800">
            <h3 class="text-xl font-bold text-cyan-400 mb-3 flex items-center gap-2">
                <span>🦠</span> 1. تعريف <span class="en-inline">Malware</span> وتقسيمه الأساسي
            </h3>
            <p class="text-xs sm:text-sm text-slate-300 mb-3">
                الـ <strong class="text-cyan-300 en-inline">Malware (Malicious Software)</strong> حسب <span class="en-inline">NIST</span> هو برنامج يُزرع خفيةً لضرب الـ <span class="en-inline">CIA</span>. بنصنفه حسب حاجتين:
                <strong><span class="en-inline">Propagation</span> (إزاي بينتشر: <span class="en-inline">Virus, Worm, Trojan</span>)</strong> + <strong><span class="en-inline">Payload</span> (بيعمل إيه بعد ما يدخل)</strong>.
            </p>
            <div class="grid grid-cols-1 md:grid-cols-2 gap-3 text-xs text-slate-300">
                <div class="p-3 bg-slate-800/50 rounded border border-slate-700">
                    <strong class="text-cyan-300 block mb-1">1. حسب الاعتماد على مضيف (<span class="en-inline">Host Dependency</span>):</strong>
                    • <span class="en-inline">Parasitic</span> (يحتاج مضيف): مثل الـ <span class="en-inline">Viruses</span>.<br/>
                    • <span class="en-inline">Independent</span> (مستقل): مثل الـ <span class="en-inline">Worms, Trojans, Rootkits</span>.
                </div>
                <div class="p-3 bg-slate-800/50 rounded border border-slate-700">
                    <strong class="text-cyan-300 block mb-1">2. حسب التكاثر (<span class="en-inline">Self-Replication</span>):</strong>
                    • <span class="en-inline">Replicates</span> (يتكاثر): <span class="en-inline">Viruses &amp; Worms</span>.<br/>
                    • <span class="en-inline">Does NOT replicate</span> (لا يتكاثر): <span class="en-inline">Trojans</span>.
                </div>
            </div>
            <figure class="concept-fig mt-4 max-w-2xl mx-auto">
                <img src="assets/lec7/l7_host_vs_indep.webp" alt="Malware Taxonomy Host-Dependent vs Independent" loading="lazy" />
                <figcaption><span>🦠 تصنيف المالوير: الطفيلي (Virus) مقابل المستقل (Worm / Trojan)</span><span class="font-mono text-cyan-400">🔍 Zoom</span></figcaption>
            </figure>
        </div>

        <!-- Section 2: Virus Lifecycle & Classifications -->
        <div class="p-5 rounded-xl bg-slate-900/80 border border-slate-800">
            <h3 class="text-xl font-bold text-cyan-400 mb-3 flex items-center gap-2">
                <span>🧬</span> 2. الفيروسات (<span class="en-inline">Viruses</span>): دورة الحياة والأنواع
            </h3>
            <div class="p-3 bg-slate-800/60 rounded border border-slate-700 text-xs text-slate-200 mb-3 text-center">
                <strong>4 مراحل للفيروس (<span class="en-inline">Lifecycle</span>):</strong>
                <span class="en-inline text-cyan-300 font-mono">1. Dormant (خامل) ➔ 2. Propagation (تكاثر) ➔ 3. Triggering (شرط الـ Logic Bomb يتحقق) ➔ 4. Execution (تنفيذ الـ Payload)</span>
            </div>
            <div class="grid grid-cols-1 md:grid-cols-2 gap-4 text-xs text-slate-300">
                <div class="p-3 bg-slate-800/40 rounded border border-slate-700 space-y-1.5">
                    <strong class="text-white block">التصنيف حسب الهدف (<span class="en-inline">By Target</span>):</strong>
                    <div>• <strong class="text-cyan-300 en-inline">Boot Sector Infector:</strong> يصيب الـ <span class="en-inline">MBR</span> ويحمل قبل نظام التشغيل وقبل الـ Antivirus (إصلاحه: <span class="en-inline">bootrec /fixmbr</span>).</div>
                    <div>• <strong class="text-cyan-300 en-inline">File Infector:</strong> يلتصق بملفات <span class="en-inline">.exe/.dll/.com</span> (بطرق <span class="en-inline">Overwriting, Prepending, Appending, Cavity/Space-filling</span>).</div>
                    <div>• <strong class="text-cyan-300 en-inline">Macro Virus:</strong> كود <span class="en-inline">VBA</span> جوه ملفات Word/Excel — أشهر مثال: <strong class="en-inline">Melissa Virus (1999)</strong> أصاب <span class="en-inline">normal.dot</span> وبعت نفسه لـ 50 شخص عبر Outlook.</div>
                    <div>• <strong class="text-cyan-300 en-inline">Multipartite:</strong> هجين يصيب أكتر من هدف معاً (<span class="en-inline">Boot sector + Executable files</span>).</div>
                    <div>• <strong class="text-amber-300 en-inline">Fileless Virus:</strong> يعيش في الـ <span class="en-inline">RAM</span> فقط مستغلاً أدوات النظام (<span class="en-inline">PowerShell / WMI</span>) بدون أثر على الهارد!</div>
                </div>
                <div class="p-3 bg-slate-800/40 rounded border border-slate-700 space-y-1.5">
                    <strong class="text-white block">التصنيف حسب التخفي (<span class="en-inline">Concealment Strategy</span>):</strong>
                    <div>• <strong class="text-purple-300 en-inline">Encrypted Virus:</strong> بيشفر جسمه بمفتاح عشوائي مختلف في كل عدوى لتغيير الـ Signature.</div>
                    <div>• <strong class="text-purple-300 en-inline">Polymorphic Virus:</strong> بيغيّر شكله (<span class="en-inline">Bit patterns / Junk instructions</span>) في كل نسخة مع الحفاظ على نفس الـ Payload.</div>
                    <div>• <strong class="text-purple-300 en-inline">Metamorphic Virus:</strong> بيعيد كتابة الكود بتاعه بالكامل في كل جيل فيتغير شكله وسلوكه!</div>
                    <div>• <strong class="text-purple-300 en-inline">Stealth Virus:</strong> بيخدع الـ Antivirus باعتراض استدعاءات النظام (<span class="en-inline">System calls</span>) وإرجاع النسخة الأصلية السليمة عند الفحص.</div>
                </div>
            </div>
            <div class="grid grid-cols-1 md:grid-cols-3 gap-3 mt-4">
                <figure class="concept-fig">
                    <img src="assets/lec7/l7_file_virus.webp" alt="File-Based Virus" loading="lazy" />
                    <figcaption><span>📁 File-Based Virus (.exe/.dll)</span><span class="font-mono text-cyan-400">🔍</span></figcaption>
                </figure>
                <figure class="concept-fig">
                    <img src="assets/lec7/l7_melissa.webp" alt="Melissa Macro Virus" loading="lazy" />
                    <figcaption><span>📝 مثال: Melissa Macro Virus</span><span class="font-mono text-cyan-400">🔍</span></figcaption>
                </figure>
                <figure class="concept-fig">
                    <img src="assets/lec7/l7_fileless.webp" alt="Fileless Virus in RAM" loading="lazy" />
                    <figcaption><span>🧠 Fileless Virus (RAM Only)</span><span class="font-mono text-cyan-400">🔍</span></figcaption>
                </figure>
            </div>
        </div>

        <!-- Section 3: Worms, Trojans & Others -->
        <div class="p-5 rounded-xl bg-slate-900/80 border border-slate-800">
            <h3 class="text-xl font-bold text-cyan-400 mb-3 flex items-center gap-2">
                <span>🪱</span> 3. الديدان (<span class="en-inline">Worms</span>)، أحصنة طروادة (<span class="en-inline">Trojans</span>)، والأنواع الأخرى
            </h3>
            <div class="grid grid-cols-1 md:grid-cols-3 gap-3 text-xs text-slate-300">
                <div class="p-3 bg-blue-950/20 border border-blue-800/40 rounded space-y-1">
                    <strong class="text-blue-300 block en-inline">Worm (الدودة)</strong>
                    <p>برنامج مستقل (<span class="en-inline">Standalone</span>) بينتشر ذاتياً عبر الشبكات باستغلال ثغرات الخدمات، الإيميل، الشبكات المشتركة، أو <span class="en-inline">Remote Login</span> <strong>بدون أي تدخل من المستخدم</strong>. مثال: <strong class="en-inline">ILOVEYOU (2000)</strong>.</p>
                </div>
                <div class="p-3 bg-rose-950/20 border border-rose-800/40 rounded space-y-1">
                    <strong class="text-rose-300 block en-inline">Trojan &amp; RAT</strong>
                    <p>يتنكر في شكل برنامج مفيد (كراكات، <span class="en-inline">Fake Codecs</span>، امتداد مزدوج <span class="en-inline">cat.jpg.exe</span>). يعتمد على الـ <span class="en-inline">Social Engineering</span> و<strong>لا يتكاثر ذاتياً</strong>. الـ <strong class="en-inline">RAT (Remote Access Trojan)</strong> بيفتح قناة <span class="en-inline">C2</span> للتحكم الكامل عن بُعد.</p>
                </div>
                <div class="p-3 bg-amber-950/20 border border-amber-800/40 rounded space-y-1">
                    <strong class="text-amber-300 block">أنواع أخرى (<span class="en-inline">PUPs &amp; Web</span>):</strong>
                    <p>• <strong class="en-inline">Bloatware:</strong> برامج غير مرغوبة مثبته من المصنع.<br/>• <strong class="en-inline">Adware:</strong> يعرض إعلانات مزعجة.<br/>• <strong class="en-inline">Malvertising:</strong> حقن كود خبيث جوه إعلانات في مواقع سليمة (قد ينفذ <span class="en-inline">Drive-by Download</span> بدون كليك).</p>
                </div>
            </div>
            <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3 mt-4">
                <figure class="concept-fig">
                    <img src="assets/lec7/l7_worm_vs_virus.webp" alt="Worm vs Virus Comparison" loading="lazy" />
                    <figcaption><span>🪱 Worm vs Virus</span><span class="font-mono text-cyan-400">🔍</span></figcaption>
                </figure>
                <figure class="concept-fig">
                    <img src="assets/lec7/l7_iloveyou.webp" alt="ILOVEYOU Worm" loading="lazy" />
                    <figcaption><span>💌 مثال: ILOVEYOU Worm</span><span class="font-mono text-cyan-400">🔍</span></figcaption>
                </figure>
                <figure class="concept-fig">
                    <img src="assets/lec7/l7_trojan_horse.webp" alt="Trojan Horse Concept" loading="lazy" />
                    <figcaption><span>🐴 فكرة الـ Trojan Horse</span><span class="font-mono text-cyan-400">🔍</span></figcaption>
                </figure>
                <figure class="concept-fig">
                    <img src="assets/lec7/l7_trojan_examples.webp" alt="Classic Trojan Examples" loading="lazy" />
                    <figcaption><span>🎭 أمثلة Trojans الشهيرة (Fake Download)</span><span class="font-mono text-cyan-400">🔍</span></figcaption>
                </figure>
                <figure class="concept-fig">
                    <img src="assets/lec7/l7_rat.webp" alt="Remote Access Trojan (RAT)" loading="lazy" />
                    <figcaption><span>🎛️ Remote Access Trojan (RAT / C2)</span><span class="font-mono text-cyan-400">🔍</span></figcaption>
                </figure>
                <figure class="concept-fig">
                    <img src="assets/lec7/l7_bloatware.webp" alt="Bloatware Preinstalled Apps" loading="lazy" />
                    <figcaption><span>📱 Bloatware: تطبيقات المصنع غير المرغوبة!</span><span class="font-mono text-cyan-400">🔍</span></figcaption>
                </figure>
                <figure class="concept-fig">
                    <img src="assets/lec7/l7_malvertising.webp" alt="Malvertising Drive-by Download" loading="lazy" />
                    <figcaption><span>📢 Malvertising (إعلان مفخخ)</span><span class="font-mono text-cyan-400">🔍</span></figcaption>
                </figure>
                <figure class="concept-fig">
                    <img src="assets/lec7/l7_adware.webp" alt="Adware Pop-ups" loading="lazy" />
                    <figcaption><span>🪟 Adware (نوافذ إعلانات مزعجة)</span><span class="font-mono text-cyan-400">🔍</span></figcaption>
                </figure>
            </div>
        </div>
    </div>
    """,
    "memory_aids": [
        {"title": "Virus vs Worm vs Trojan", "content": "Virus = محتاج مضيف + كليك منك + بيتكاثر. Worm = مستقل + بينتشر أوتوماتيك على الشبكة. Trojan = متنكر + لا يتكاثر."},
        {"title": "Virus Lifecycle (D-P-T-E)", "content": "Dormant (نايم) ➔ Propagation (ينتشر) ➔ Triggering (Logic Bomb) ➔ Execution (ينفذ الضرر)."},
        {"title": "Polymorphic vs Metamorphic", "content": "Poly = يغيّر شكله/تشفيره بس نفس الكود. Meta = يعيد كتابة الكود نفسه من الصفر كل جيل."},
        {"title": "Fileless Virus", "content": "ساكن في الـ RAM فقط (PowerShell/WMI) — مبيسيبش ملف على الهارد فبيعدي من Signature Scan!"},
        {"title": "Melissa vs ILOVEYOU", "content": "Melissa = Macro Virus في ملف Word (normal.dot). ILOVEYOU = Mass-mailing Worm عبر ملف .vbs."},
        {"title": "Adware vs Malvertising", "content": "Adware = برنامج عندك يعرض إعلانات. Malvertising = إعلان مفخخ على موقع موثوق ينقلك لـ Malware."},
        {"title": "Drive-by Download", "content": "مجرد تفتح موقع مصاب ينزل فيروس لوحده باستغلال ثغرة المتصفح بدون ما تضغط على حاجة!"},
        {"title": "Stealth vs Encrypted Virus", "content": "Stealth = يخدع نظام التشغيل ويرجع النسخة السليمة للـ AV. Encrypted = يشفر جسمه بمفتاح مختلف كل مرة."}
    ],
    "memory_drills_html": """
    <div class="p-5 rounded-2xl bg-slate-900/90 border border-cyan-500/30 space-y-4 ar-block">
        <h3 class="text-lg font-bold text-cyan-300 flex items-center gap-2">
            <span>🧠</span> إزاي تحفظ المحاضرة دي بسهولة؟ (<span class="en-inline">Memory Hacks &amp; Drills</span>)
        </h3>
        <div class="grid grid-cols-1 md:grid-cols-2 gap-4 text-xs sm:text-sm text-slate-300">
            <div class="p-4 rounded-xl bg-slate-950/80 border border-slate-800 space-y-2">
                <strong class="text-amber-300 block">1. جدول المقارنة الذهبي (لا غنى عنه في الامتحان):</strong>
                <div class="font-mono text-[11px] bg-slate-900 p-2.5 rounded border border-slate-800" dir="ltr">
                    Virus : Needs Host? YES | Self-Replicates? YES | Needs User Action? YES<br/>
                    Worm  : Needs Host? NO  | Self-Replicates? YES | Needs User Action? NO<br/>
                    Trojan: Needs Host? NO  | Self-Replicates? NO  | Needs User Action? YES (Social Eng.)
                </div>
            </div>
            <div class="p-4 rounded-xl bg-slate-950/80 border border-slate-800 space-y-2">
                <strong class="text-emerald-300 block">2. خطوات عملية في 3 دقايق لتثبيت المحاضرة:</strong>
                <ul class="space-y-1.5">
                    <li>✅ افتكر 4 كلمات للـ Virus Targets: <span class="en-inline">Boot (MBR) · File (.exe) · Macro (Word) · Multi (الاتنين)</span>.</li>
                    <li>✅ افتكر 4 كلمات للإخفاء: <span class="en-inline">Encrypted · Poly (تغيير شكل) · Meta (إعادة كتابة) · Stealth (خداع الـ OS)</span>.</li>
                </ul>
            </div>
        </div>
    </div>
    """,
    "mcqs": [
        {
            "id": 1,
            "q": "Which key characteristic fundamentally distinguishes a Worm from a Virus?",
            "options": [
                "A worm attaches itself to Word documents using VBA macros.",
                "A worm is a standalone program that spreads automatically across networks without requiring user interaction or a host file.",
                "A worm does not replicate itself.",
                "A worm can only infect Master Boot Records (MBR)."
            ],
            "ans": "B",
            "explanation": "الـ <span class='en-inline'>Worm</span> برنامج مستقل (<span class='en-inline'>Standalone</span>) بيتكاثر وينتشر عبر الشبكة أوتوماتيك بدون ملف مضيف أو تدخل المستخدم."
        },
        {
            "id": 2,
            "q": "Which type of malware masquerades as legitimate software, relies on social engineering, and does NOT self-replicate?",
            "options": ["Trojan", "Worm", "Multipartite Virus", "Macro Virus"],
            "ans": "A",
            "explanation": "الـ <strong class='en-inline'>Trojan</strong> بيتنكر في شكل برنامج سليم، يعتمد على خداع المستخدم، ولا يتكاثر ذاتياً."
        },
        {
            "id": 3,
            "q": "In the four-phase lifecycle of a virus, during which phase are logic bomb conditions checked and satisfied before the payload runs?",
            "options": ["Dormant phase", "Propagation phase", "Triggering phase", "Execution phase"],
            "ans": "C",
            "explanation": "في مرحلة <strong class='en-inline'>Triggering phase</strong> بيتحقق الشرط المخفي (<span class='en-inline'>Logic Bomb</span>) تمهيداً لتنفيذ الـ Payload."
        },
        {
            "id": 4,
            "q": "Which virus type infects the Master Boot Record (MBR) and loads into memory before the operating system and antivirus software start?",
            "options": ["Macro Virus", "Boot Sector Infector", "Fileless Virus", "Space-filling Virus"],
            "ans": "B",
            "explanation": "<strong class='en-inline'>Boot Sector Infector</strong> بيصيب الـ <span class='en-inline'>MBR</span> عشان يتحمل في الذاكرة قبل نظام التشغيل وبرامج الحماية."
        },
        {
            "id": 5,
            "q": "A virus that infects BOTH executable files (.exe) and the Master Boot Record simultaneously is classified as:",
            "options": ["Stealth Virus", "Multipartite Virus", "Fileless Virus", "Encrypted Virus"],
            "ans": "B",
            "explanation": "الفيروس الهجين اللي بيصيب أكتر من هدف (<span class='en-inline'>Boot Sector + Executable files</span>) اسمه <strong class='en-inline'>Multipartite Virus</strong>."
        },
        {
            "id": 6,
            "q": "What is the famous 1999 Melissa virus an example of?",
            "options": [
                "Boot Sector Virus",
                "Macro Virus (embedded in Word documents / normal.dot)",
                "Fileless RAM-only Virus",
                "Remote Access Trojan"
            ],
            "ans": "B",
            "explanation": "فيروس <span class='en-inline'>Melissa</span> كان <strong class='en-inline'>Macro Virus</strong> مخفي في ملف Word (<span class='en-inline'>list.doc</span>) وعدوى قالب <span class='en-inline'>normal.dot</span>."
        },
        {
            "id": 7,
            "q": "Which file infector mechanism inserts virus code into unused empty gaps inside an executable without increasing the file size?",
            "options": ["Overwriting", "Prepending", "Appending", "Cavity / Space-filling"],
            "ans": "D",
            "explanation": "طريقة <strong class='en-inline'>Cavity / Space-filling</strong> بتزرع الكود في المساحات الفارغة جوه الملف التنفيذي من غير ما تزود حجمه."
        },
        {
            "id": 8,
            "q": "Which sophisticated malware operates entirely in RAM by abusing trusted OS tools like PowerShell or WMI, leaving no traditional file footprint on disk?",
            "options": ["Boot Sector Virus", "Macro Virus", "Fileless Virus", "Bloatware"],
            "ans": "C",
            "explanation": "<strong class='en-inline'>Fileless Virus</strong> يشتغل في الذاكرة (<span class='en-inline'>RAM</span>) باستخدام أدوات موثوقة مثل <span class='en-inline'>PowerShell / WMI</span> بدون ملفات على القرص."
        },
        {
            "id": 9,
            "q": "How does a Metamorphic Virus differ from a Polymorphic Virus?",
            "options": [
                "Metamorphic viruses only infect USB drives.",
                "Metamorphic viruses completely rewrite their own code structure in each generation, whereas polymorphic viruses keep the same functionality while altering bit patterns/encryption.",
                "Polymorphic viruses cannot be detected by heuristic scanners.",
                "Metamorphic viruses do not replicate."
            ],
            "ans": "B",
            "explanation": "<span class='en-inline'>Metamorphic</span> يعيد كتابة هيكلة الكود بالكامل كل جيل، بينما <span class='en-inline'>Polymorphic</span> يغيّر المظهر الخارجي بتشفير أو تعليمات وهمية."
        },
        {
            "id": 10,
            "q": "A virus intercepts OS system calls to read an infected file and returns the original uninfected file to the antivirus scanner. Which concealment strategy is this?",
            "options": ["Encrypted Virus", "Stealth Virus", "Polymorphic Virus", "Logic Bomb"],
            "ans": "B",
            "explanation": "اعتراض استدعاءات النظام لإخفاء وجود العدوى عن الانتي فيرس يُسمى <strong class='en-inline'>Stealth Virus</strong>."
        },
        {
            "id": 11,
            "q": "Which concealment technique uses a different random encryption key for the virus body each time it infects a new file?",
            "options": ["Encrypted Virus", "Stealth Virus", "Macro Virus", "Multipartite Virus"],
            "ans": "A",
            "explanation": "في <strong class='en-inline'>Encrypted Virus</strong> بيتغير مفتاح التشفير العشوائي في كل إصابة عشان البصمة (<span class='en-inline'>Signature</span>) تتغير."
        },
        {
            "id": 12,
            "q": "The ILOVEYOU (Love Bug) malware of May 2000 that automatically emailed itself via Outlook and overwrote .jpg/.mp3 files is classified as a:",
            "options": ["Trojan", "Worm", "Boot Sector Virus", "Bloatware"],
            "ans": "B",
            "explanation": "<span class='en-inline'>ILOVEYOU</span> كانت <strong class='en-inline'>Mass-mailing Worm</strong> انتشرت أوتوماتيك عبر جهات اتصال Outlook."
        },
        {
            "id": 13,
            "q": "What is a Remote Access Trojan (RAT)?",
            "options": [
                "A firewall rule blocking remote desktop connections.",
                "A Trojan that establishes a Command-and-Control (C2) channel allowing an attacker to remotely control the victim's machine.",
                "A legitimate software update mechanism.",
                "A type of BIOS boot sector virus."
            ],
            "ans": "B",
            "explanation": "الـ <strong class='en-inline'>RAT</strong> يفتح قناة تحكم (<span class='en-inline'>C2</span>) للمهاجم تدي له سيطرة كاملة على جهاز الضحية عن بُعد."
        },
        {
            "id": 14,
            "q": "A file named 'adorablecat.jpg.exe' is a classic masquerade trick used by which malware category?",
            "options": ["Trojan (Double Extension)", "Boot Sector Virus", "Fileless Malware", "Worm"],
            "ans": "A",
            "explanation": "خدعة الامتداد المزدوج (<span class='en-inline'>Double Extension</span>) من أشهر حيل الـ <strong class='en-inline'>Trojans</strong> لخداع المستخدم."
        },
        {
            "id": 15,
            "q": "Which term refers to incorporating malicious code into advertisements displayed on legitimate websites?",
            "options": ["Adware", "Malvertising", "Pharming", "Whaling"],
            "ans": "B",
            "explanation": "حقن أكواد خبيثة جوه إعلانات على مواقع موثوقة اسمه <strong class='en-inline'>Malvertising</strong>."
        },
        {
            "id": 16,
            "q": "A user visits a legitimate news website and, without clicking anything, their browser silently installs malware via a plugin flaw. What attack is this?",
            "options": ["Drive-by Download", "Adware", "Bloatware", "Logic Bomb"],
            "ans": "A",
            "explanation": "تحميل وتنفيذ المالوير تلقائياً بمجرد فتح الصفحة وبدون كليك اسمه <strong class='en-inline'>Drive-by Download</strong>."
        },
        {
            "id": 17,
            "q": "New laptops arrive with unwanted manufacturer-preinstalled software that slows performance and drains battery. What is this called?",
            "options": ["Spyware", "Trojan", "Bloatware", "Ransomware"],
            "ans": "C",
            "explanation": "البرامج الزائدة المثبتة مسبقاً من المصنع وتبطئ الجهاز اسمها <strong class='en-inline'>Bloatware</strong>."
        },
        {
            "id": 18,
            "q": "Which malware type automatically displays unwanted pop-up ads and banners on a user's device, often bundled with free software (PUPs)?",
            "options": ["Adware", "Rootkit", "Boot Sector Virus", "Logic Bomb"],
            "ans": "A",
            "explanation": "<strong class='en-inline'>Adware</strong> يعرض إعلانات غير مرغوب فيها على الجهاز وغالباً يجي مع البرامج المجانية (<span class='en-inline'>PUPs</span>)."
        },
        {
            "id": 19,
            "q": "What is malicious code hidden inside legitimate software that triggers a harmful payload only when a specific date, time, or event occurs?",
            "options": ["Worm", "Logic Bomb", "Bloatware", "Adware"],
            "ans": "B",
            "explanation": "<strong class='en-inline'>Logic Bomb</strong> كود خبيث مخفي ينفجر وينفذ ضرره فقط عند تحقق شرط معين (تاريخ أو حدث)."
        },
        {
            "id": 20,
            "q": "Which command or action is specifically noted for remediating a Master Boot Record (MBR) boot sector virus?",
            "options": [
                "Clearing browser cookies",
                "Offline rescue media or commands like bootrec /fixmbr",
                "Changing DNS servers to 8.8.8.8",
                "Disabling JavaScript in PDF readers"
            ],
            "ans": "B",
            "explanation": "علاج <span class='en-inline'>Boot Sector Virus</span> يتطلب وسائط إنقاذ خارجية أو أمر <strong class='en-inline'>bootrec /fixmbr</strong> لاستعادة الـ MBR."
        }
    ]
}
