# -*- coding: utf-8 -*-

LEC8_DATA = {
    "id": "lec8",
    "number": 8,
    "short_label": "Malware II",
    "title": "Malware Analysis II (Payloads, APT & Defenses)",
    "instructor": "Dr. Alshaimaa Abo-alian",
    "faculty": "Faculty of Computer & Information Sciences, Ain Shams University",
    "badge": "L8: Payloads, Stuxnet, AV Generations & EDR",
    "summary_html": """
    <div class="space-y-6 ar-block">
        <!-- Exam Hotspots Banner -->
        <div class="p-5 rounded-xl bg-gradient-to-l from-amber-950/60 via-slate-900 to-slate-900 border border-amber-500/50">
            <h3 class="text-lg font-bold text-amber-300 mb-2 flex items-center gap-2">
                <span>🎯</span> توقعات الامتحان ونقاط التركيز (<span class="en-inline">Exam Hotspots — L8</span>)
            </h3>
            <ul class="list-disc list-inside space-y-1.5 text-xs sm:text-sm text-slate-200">
                <li><strong>فخ امتحان 2025 (Q1.5 — <span class="text-rose-400">False</span>!):</strong> جملة <span class="en-inline">"All malware payloads are designed to steal data."</span> غلط 100%! لأن الـ <span class="en-inline">Payloads</span> أربع عائلات: <span class="en-inline">System Corruption</span> (تدمير زي Chernobyl/Shamoon + Ransomware)، <span class="en-inline">Bots/Zombies</span> (تعدين وDDoS)، <span class="en-inline">Information Theft</span> (سرقة)، و<span class="en-inline">Stealthing</span> (إخفاء).</li>
                <li><strong>التفريق بين الـ <span class="en-inline">Payloads</span>:</strong> <span class="en-inline">Crypto Ransomware</span> (تشفير) vs <span class="en-inline">Locker</span> (قفل OS) vs <span class="en-inline">Leakware</span> (ابتزاز مزدوج بنشر البيانات) vs <span class="en-inline">Scareware</span> (نوافذ خوف مزيفة)؛ و<span class="en-inline">Rootkit</span> (إخفاء العمليات والصلاحيات) vs <span class="en-inline">Keylogger</span> vs <span class="en-inline">Botnet</span>.</li>
                <li><strong>أجيال الـ <span class="en-inline">Antivirus</span> الـ 4:</strong> <span class="en-inline">1st Signature</span> (فاشل ضد Zero-day و Fileless) ➔ <span class="en-inline">2nd Heuristic</span> (تحليل ثابت للكود) ➔ <span class="en-inline">3rd Behavior / Sandbox</span> (عيبها Sandbox-aware &amp; Overhead) ➔ <span class="en-inline">4th AI / EDR</span>.</li>
            </ul>
        </div>

        <!-- Section 1: 4 Payload Families -->
        <div class="p-5 rounded-xl bg-slate-900/80 border border-slate-800">
            <h3 class="text-xl font-bold text-cyan-400 mb-3 flex items-center gap-2">
                <span>💣</span> 1. تصنيف الـ <span class="en-inline">Malware</span> حسب الـ <span class="en-inline">Payload</span> (4 عائلات)
            </h3>
            <div class="grid grid-cols-1 md:grid-cols-2 gap-4 text-xs text-slate-300">
                <div class="p-4 bg-rose-950/20 border border-rose-800/40 rounded-lg space-y-1.5">
                    <strong class="text-rose-300 text-sm block">1. <span class="en-inline">System Corruption &amp; Ransomware</span></strong>
                    <div>• <strong class="text-white">التدمير:</strong> مثل <strong class="en-inline">Chernobyl / CIH (1998)</strong> (استخدم <span class="en-inline">Spacefiller</span> ومسح أول 1MB من الـ MBR يوم 26 أبريل)، و<strong class="en-inline">Shamoon (2012)</strong> (مسح 30 ألف جهاز في أرامكو).</div>
                    <div>• <strong class="text-white en-inline">Crypto Ransomware:</strong> يشفر الملفات ويطلب فدية (<span class="en-inline">WannaCry</span>).</div>
                    <div>• <strong class="text-white en-inline">Locker Ransomware:</strong> يقفل النظام بالكامل برسالة مزيفة (<span class="en-inline">Reveton</span>).</div>
                    <div>• <strong class="text-white en-inline">Scareware:</strong> تحذيرات كاذبة لبيع برامج وهمية؛ <strong class="text-white en-inline">Leakware:</strong> يسرق ويشفر ويهدد بالنشر (<span class="en-inline">Double Extortion</span>).</div>
                </div>
                <div class="p-4 bg-amber-950/20 border border-amber-800/40 rounded-lg space-y-1.5">
                    <strong class="text-amber-300 text-sm block">2. <span class="en-inline">Bots, Zombies &amp; Cryptojacking</span></strong>
                    <div>• الـ <strong class="en-inline">Botnet</strong> شبكة أجهزة مخترقة (<span class="en-inline">Zombies/Bots</span>) بيتحكم فيها <span class="en-inline">Bot Herder</span> عبر خادم <span class="en-inline">C2</span> لشن <span class="en-inline">DDoS</span> أو Spam.</div>
                    <div>• الـ <strong class="en-inline">Cryptojacking</strong> استغلال موارد الضحية بدون إذن لتعدين العملات الرقمية (أعراضه: <span class="en-inline">High CPU/GPU, Overheating, Slow PC, High electricity</span>).</div>
                </div>
                <div class="p-4 bg-blue-950/20 border border-blue-800/40 rounded-lg space-y-1.5">
                    <strong class="text-blue-300 text-sm block">3. <span class="en-inline">Information Theft</span></strong>
                    <div>• <strong class="text-white en-inline">Keyloggers:</strong> تسجيل كل ضغطات الكيبورد (سوفتوير أو هاردوير).</div>
                    <div>• <strong class="text-white en-inline">Spyware:</strong> سرقة سجل التصفح، لقطات شاشة، وكاميرا/مايك.</div>
                    <div>• <strong class="text-white en-inline">Data Exfiltration / Stealers:</strong> مثل <strong class="en-inline">RedLine Stealer</strong> (يُباع كـ <span class="en-inline">MaaS</span> لسرقة باسوردات المتصفح ومحافظ الكريبتو).</div>
                </div>
                <div class="p-4 bg-purple-950/20 border border-purple-800/40 rounded-lg space-y-1.5">
                    <strong class="text-purple-300 text-sm block">4. <span class="en-inline">Stealthing</span> (داعم للبقاء متخفياً)</strong>
                    <div>• <strong class="text-white en-inline">Rootkits:</strong> يخفي العمليات والملفات والحسابات الخبيثة من <span class="en-inline">Task Manager</span> وأدوات الحماية باعتراض الـ <span class="en-inline">OS calls</span>.</div>
                    <div>• <strong class="text-white en-inline">Backdoor (Trapdoor):</strong> باب خلفي يتخطى المصادقة (<span class="en-inline">Reverse shell / Listening port</span>)، و<span class="en-inline">Maintenance Hook</span> يستخدمه المبرمجون للاختبار.</div>
                </div>
            </div>
            <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-5 gap-3 mt-4">
                <figure class="concept-fig">
                    <img src="assets/lec8/l8_chernobyl.webp" alt="Chernobyl CIH Virus" loading="lazy" />
                    <figcaption><span>☢️ Chernobyl (CIH)</span><span class="font-mono text-cyan-400">🔍</span></figcaption>
                </figure>
                <figure class="concept-fig">
                    <img src="assets/lec8/l8_shamoon.webp" alt="Shamoon Aramco Attack" loading="lazy" />
                    <figcaption><span>🛢️ Shamoon (Aramco)</span><span class="font-mono text-cyan-400">🔍</span></figcaption>
                </figure>
                <figure class="concept-fig">
                    <img src="assets/lec8/l8_wannacry.webp" alt="WannaCry Crypto Ransomware" loading="lazy" />
                    <figcaption><span>🔒 WannaCry (Crypto)</span><span class="font-mono text-cyan-400">🔍</span></figcaption>
                </figure>
                <figure class="concept-fig">
                    <img src="assets/lec8/l8_reveton.webp" alt="Reveton Locker Ransomware" loading="lazy" />
                    <figcaption><span>🚫 Reveton (Locker)</span><span class="font-mono text-cyan-400">🔍</span></figcaption>
                </figure>
                <figure class="concept-fig">
                    <img src="assets/lec8/l8_scareware.webp" alt="Scareware Warning Signs" loading="lazy" />
                    <figcaption><span>😱 Scareware Fake Alert</span><span class="font-mono text-cyan-400">🔍</span></figcaption>
                </figure>
                <figure class="concept-fig">
                    <img src="assets/lec8/l8_leakware.webp" alt="Leakware Double Extortion" loading="lazy" />
                    <figcaption><span>📤 Leakware (ابتزاز مزدوج)</span><span class="font-mono text-cyan-400">🔍</span></figcaption>
                </figure>
                <figure class="concept-fig">
                    <img src="assets/lec8/l8_botnet.webp" alt="Botnet C2 Architecture" loading="lazy" />
                    <figcaption><span>🤖 Botnet &amp; Zombies</span><span class="font-mono text-cyan-400">🔍</span></figcaption>
                </figure>
                <figure class="concept-fig">
                    <img src="assets/lec8/l8_cryptojacking.webp" alt="Cryptojacking" loading="lazy" />
                    <figcaption><span>⛏️ Cryptojacking</span><span class="font-mono text-cyan-400">🔍</span></figcaption>
                </figure>
                <figure class="concept-fig">
                    <img src="assets/lec8/l8_redline.webp" alt="RedLine Stealer" loading="lazy" />
                    <figcaption><span>🕵️ RedLine Stealer</span><span class="font-mono text-cyan-400">🔍</span></figcaption>
                </figure>
                <figure class="concept-fig">
                    <img src="assets/lec8/l8_rootkit.webp" alt="Rootkit Stealthing" loading="lazy" />
                    <figcaption><span>🥷 Rootkit (إخفاء)</span><span class="font-mono text-cyan-400">🔍</span></figcaption>
                </figure>
            </div>
        </div>

        <!-- Section 2: APTs, Stuxnet & Exploit Kits -->
        <div class="p-5 rounded-xl bg-slate-900/80 border border-slate-800">
            <h3 class="text-xl font-bold text-cyan-400 mb-3 flex items-center gap-2">
                <span>🎯</span> 2. التهديدات المستمرة (<span class="en-inline">APT</span>)، <span class="en-inline">Stuxnet</span>، و <span class="en-inline">Exploit Kits</span>
            </h3>
            <div class="grid grid-cols-1 md:grid-cols-2 gap-4 text-xs text-slate-300">
                <div class="p-3 bg-slate-800/50 rounded border border-slate-700 space-y-1">
                    <strong class="text-cyan-300 block"><span class="en-inline">APT &amp; Case Study: Stuxnet (2010)</span></strong>
                    <p>الـ <span class="en-inline">APT</span> هجوم طويل المدى وممول من دول (<span class="en-inline">Targeted, Stealthy, Persistent, Resourceful</span>). أشهر مثال <strong class="en-inline">Stuxnet</strong> الذي استهدف مفاعل نطنز بإيران عبر فلاشات <span class="en-inline">USB</span> و<span class="en-inline">Zero-days</span> و<span class="en-inline">PLC Rootkit</span> لتخريب أجهزة الطرد المركزي مع إظهار قراءات طبيعية للمراقبين.</p>
                </div>
                <div class="p-3 bg-slate-800/50 rounded border border-slate-700 space-y-1">
                    <strong class="text-amber-300 block"><span class="en-inline">Exploit Kits (Crimeware)</span></strong>
                    <p>أدوات جاهزة (غالباً <span class="en-inline">PHP scripts</span> على خوادم ويب مثل <span class="en-inline">Angler, Blackhole</span>) بتسمح حتى للمبتدئين بدمج ونشر هجمات تلقائية.</p>
                </div>
            </div>
            <figure class="concept-fig mt-4 max-w-xl mx-auto">
                <img src="assets/lec8/l8_stuxnet.webp" alt="Stuxnet Nuclear PLC Attack" loading="lazy" />
                <figcaption><span>☢️ Stuxnet: استهداف أجهزة التحكم الصناعية PLC في مفاعل نطنز عبر USB</span><span class="font-mono text-cyan-400">🔍 Zoom</span></figcaption>
            </figure>
        </div>

        <!-- Section 3: 4 Generations of Anti-Virus & EDR -->
        <div class="p-5 rounded-xl bg-slate-900/80 border border-slate-800">
            <h3 class="text-xl font-bold text-cyan-400 mb-3 flex items-center gap-2">
                <span>🛡️</span> 3. تطور مضادات الفيروسات (4 أجيال) و <span class="en-inline">Sandbox &amp; EDR</span>
            </h3>
            <div class="grid grid-cols-1 sm:grid-cols-2 gap-3 text-xs text-slate-300 mb-3">
                <div class="p-3 bg-slate-800/50 rounded border border-slate-700">
                    <strong class="text-cyan-300 block">1st Gen: <span class="en-inline">Signature-Based</span></strong>
                    يقارن الملف على القرص بقاعدة بصمات معروفة.
                    <br/><span class="text-emerald-300">الميزة:</span> دقة عالية، <span class="en-inline">Low False Positives</span>، خفيف.
                    <br/><span class="text-rose-300">العيب:</span> يفشل ضد <strong class="en-inline">Zero-day</strong>، <strong class="en-inline">Polymorphic/Metamorphic</strong>، و<strong class="en-inline">Fileless</strong>.
                </div>
                <div class="p-3 bg-slate-800/50 rounded border border-slate-700">
                    <strong class="text-blue-300 block">2nd Gen: <span class="en-inline">Heuristic-Based</span></strong>
                    تحليل ثابت للكود والمنطق (<span class="en-inline">Static Analysis</span>) للبحث عن أوامر مشبوهة بدون تشغيله. يكتشف الـ <span class="en-inline">Polymorphic</span> لكنه أبطأ وقد يعطي <span class="en-inline">False Positives</span>.
                </div>
                <div class="p-3 bg-slate-800/50 rounded border border-slate-700">
                    <strong class="text-purple-300 block">3rd Gen: <span class="en-inline">Behavior-Based &amp; Sandbox</span></strong>
                    يراقب سلوك البرنامج وقت التشغيل (<span class="en-inline">Dynamic</span>) مقارنة بالـ <span class="en-inline">Baseline</span> داخل بيئة معزولة (<span class="en-inline">Sandbox / VM</span>). يكشف <span class="en-inline">Zero-day &amp; Fileless</span>، لكن عيبه استهلاك الموارد ووجود <strong class="en-inline">Sandbox-aware Malware</strong> (بيفحص الـ VM أو حركة الماوس ويقف ساكت!).
                </div>
                <div class="p-3 bg-emerald-950/20 border border-emerald-700/50 rounded">
                    <strong class="text-emerald-300 block">4th Gen: <span class="en-inline">AI + EDR (Endpoint Detection &amp; Response)</span></strong>
                    يدمج كل الأجيال السابقة مع الذكاء الاصطناعي، ويربط بيانات كل الأجهزة (<span class="en-inline">Endpoints</span>) مركزياً لعزل الجهاز المصاب وقتل العمليات المشبوهة تلقائياً.
                </div>
            </div>
            <div class="grid grid-cols-1 md:grid-cols-3 gap-3 mt-4">
                <figure class="concept-fig">
                    <img src="assets/lec8/l8_av_gen.webp" alt="Signature vs Heuristic AV" loading="lazy" />
                    <figcaption><span>🧬 تطور أجيال الـ Antivirus</span><span class="font-mono text-cyan-400">🔍 Zoom</span></figcaption>
                </figure>
                <figure class="concept-fig">
                    <img src="assets/lec8/l8_sandbox.webp" alt="Sandbox Analysis VM" loading="lazy" />
                    <figcaption><span>📦 Sandbox: تشغيل معزول لمراقبة السلوك</span><span class="font-mono text-cyan-400">🔍 Zoom</span></figcaption>
                </figure>
                <figure class="concept-fig">
                    <img src="assets/lec8/l8_edr.webp" alt="EDR Endpoint Detection and Response" loading="lazy" />
                    <figcaption><span>🛡️ EDR: مراقبة واستجابة مركزية</span><span class="font-mono text-cyan-400">🔍 Zoom</span></figcaption>
                </figure>
            </div>
        </div>
    </div>
    """,
    "memory_aids": [
        {"title": "4 Payload Families", "content": "1. Corruption (تدمير وفدية) | 2. Bots/Zombies (DDoS وتعدين) | 3. Info Theft (سرقة بيانات) | 4. Stealthing (Rootkit/Backdoor)."},
        {"title": "Exam 2025 Trap: All Payloads Steal Data?", "content": "FALSE! مش كلهم للسرقة؛ في تدمير (Chernobyl/Shamoon)، في تعدين (Cryptojacking)، في إخفاء (Rootkit)."},
        {"title": "Crypto vs Locker vs Leakware", "content": "Crypto = يشفر ملفاتك (WannaCry). Locker = يقفل الويندوز (Reveton). Leakware = يسرق + يشفر + يهدد بالنشر."},
        {"title": "Chernobyl vs Shamoon", "content": "Chernobyl (CIH) = مسح MBR يوم 26 أبريل بـ Spacefiller. Shamoon = مسح 30 ألف جهاز في أرامكو 2012."},
        {"title": "Rootkit vs Keylogger vs Botnet", "content": "Rootkit = يأخذ صلاحية Admin ويختفي من النظام. Keylogger = يسجل الكيبورد. Botnet = جيش أجهزة للـ DDoS."},
        {"title": "4 AV Generations", "content": "1. Signature (بصمة) ➔ 2. Heuristic (تحليل كود ثابت) ➔ 3. Behavior/Sandbox (مراقبة سلوك) ➔ 4. AI + EDR (استجابة شاملة)."},
        {"title": "Sandbox-Aware Tricks", "content": "المالوير بيكتشف الـ VM (قلة RAM/CPU، عدم حركة الماوس، ملفات VMware) فيعمل نفسه بريء!"},
        {"title": "Stuxnet Targets", "content": "USB Autorun + Zero-days + PLC Rootkit لتدمير أجهزة الطرد المركزي النووية فيزيائياً."}
    ],
    "memory_drills_html": """
    <div class="p-5 rounded-2xl bg-slate-900/90 border border-cyan-500/30 space-y-4 ar-block">
        <h3 class="text-lg font-bold text-cyan-300 flex items-center gap-2">
            <span>🧠</span> إزاي تحفظ المحاضرة دي بسهولة؟ (<span class="en-inline">Memory Hacks &amp; Drills</span>)
        </h3>
        <div class="grid grid-cols-1 md:grid-cols-2 gap-4 text-xs sm:text-sm text-slate-300">
            <div class="p-4 rounded-xl bg-slate-950/80 border border-slate-800 space-y-2">
                <strong class="text-amber-300 block">1. سلم أجيال الأنتي فيرس في 4 كلمات:</strong>
                <p class="font-mono text-cyan-300" dir="ltr">Signature (Past) → Heuristic (Code) → Behavior (Action) → EDR (All + AI)</p>
                <p>افتكر قاعدة عامة في الامتحان: أي أداة بتعتمد على <strong><span class="en-inline">Signature</span></strong> بتفشل قدام <strong><span class="en-inline">Zero-day</span></strong> (سواء AV أو IDS!).</p>
            </div>
            <div class="p-4 rounded-xl bg-slate-950/80 border border-slate-800 space-y-2">
                <strong class="text-emerald-300 block">2. خطوات عملية في 3 دقايق لتثبيت المحاضرة:</strong>
                <ul class="space-y-1.5">
                    <li>✅ حل الـ 3 سيناريوهات اللي في آخر سلايد المحاضرة: (<span class="en-inline">Spyware/Stealer</span>، <span class="en-inline">Adware</span>، <span class="en-inline">Leakware/Double Extortion</span>).</li>
                    <li>✅ افتكر فخ 2025: مش كل <span class="en-inline">Malware Payload</span> معمول لسرقة البيانات!</li>
                </ul>
            </div>
        </div>
    </div>
    """,
    "mcqs": [
        {
            "id": 1,
            "q": "Which statement about malware payloads is TRUE?",
            "options": [
                "All malware payloads are designed exclusively to steal data.",
                "A single malware can carry multiple payloads across categories such as corruption, botnets, theft, and stealthing.",
                "Stealthing payloads always delete the Master Boot Record.",
                "Ransomware never steals data before encrypting it."
            ],
            "ans": "B",
            "explanation": "المالوير الواحد ممكن يحمل أكتر من <span class='en-inline'>Payload</span> (تخريب، بوت نت، سرقة، إخفاء) ومش كلهم للسرقة فقط."
        },
        {
            "id": 2,
            "q": "Which destructive virus hid inside .exe gaps using spacefiller techniques and overwrote the first megabyte (MBR) of hard drives on April 26?",
            "options": ["Shamoon", "Chernobyl (CIH)", "WannaCry", "Reveton"],
            "ans": "B",
            "explanation": "فيروس <strong class='en-inline'>Chernobyl (CIH)</strong> استخدم <span class='en-inline'>Spacefiller</span> ومسح الـ MBR يوم 26 أبريل."
        },
        {
            "id": 3,
            "q": "Which destructive malware was used in the 2012 cyberattack against Saudi Aramco, wiping around 30,000 computers?",
            "options": ["Chernobyl", "Shamoon (DistTrack)", "Melissa", "ILOVEYOU"],
            "ans": "B",
            "explanation": "فيروس <strong class='en-inline'>Shamoon (DistTrack)</strong> استهدف شركة أرامكو السعودية في 2012 ومسح نحو 30 ألف جهاز."
        },
        {
            "id": 4,
            "q": "How does Locker Ransomware differ from Crypto Ransomware?",
            "options": [
                "Locker Ransomware encrypts individual files with AES.",
                "Locker Ransomware locks the entire device/OS with fake warnings without necessarily encrypting personal files.",
                "Crypto Ransomware never asks for cryptocurrency.",
                "Locker Ransomware only mines cryptocurrency."
            ],
            "ans": "B",
            "explanation": "<span class='en-inline'>Locker Ransomware</span> (مثل <span class='en-inline'>Reveton</span>) بيقفل نظام التشغيل كله بدون تشفير الملفات بالضرورة."
        },
        {
            "id": 5,
            "q": "An attacker encrypts a law firm's confidential database AND threatens to publish the stolen copies online unless ransom is paid. This double extortion is called:",
            "options": ["Scareware", "Leakware", "Adware", "Cryptojacking"],
            "ans": "B",
            "explanation": "الابتزاز المزدوج بالتشفير والتهديد بنشر البيانات المسروقة اسمه <strong class='en-inline'>Leakware</strong>."
        },
        {
            "id": 6,
            "q": "Which malware uses fake pop-up security alerts to trick users into buying useless cleanup tools?",
            "options": ["Scareware", "Rootkit", "Backdoor", "Botnet"],
            "ans": "A",
            "explanation": "<strong class='en-inline'>Scareware</strong> بيعتمد على تخويف الضحية بنوافذ مزيفة لشراء برامج وهمية."
        },
        {
            "id": 7,
            "q": "A company's web server is overwhelmed by millions of requests from thousands of infected computers worldwide controlled by a C2 server. Which malware is involved?",
            "options": ["Keylogger", "Rootkit", "Botnet (Zombies)", "Logic Bomb"],
            "ans": "C",
            "explanation": "أجهزة مخترقة (<span class='en-inline'>Zombies</span>) تحت تحكم <span class='en-inline'>C2</span> لشن <span class='en-inline'>DDoS</span> هي <strong class='en-inline'>Botnet</strong>."
        },
        {
            "id": 8,
            "q": "High CPU/GPU utilization, overheating, increased electricity bills, and slow performance are classic symptoms of:",
            "options": ["Cryptojacking", "SQL Injection", "Tailgating", "DNSSEC"],
            "ans": "A",
            "explanation": "الاستنزاف المستمر للمعالج والطاقة من أعراض التعدين الخفي (<strong class='en-inline'>Cryptojacking</strong>)."
        },
        {
            "id": 9,
            "q": "A staff member's password was stolen after malware captured every keystroke they typed. Which malware was most likely used?",
            "options": ["Keylogger", "Ransomware", "Worm", "Bloatware"],
            "ans": "A",
            "explanation": "تسجيل ضغطات لوحة المفاتيح لسرقة كلمات المرور هو وظيفة الـ <strong class='en-inline'>Keylogger</strong>."
        },
        {
            "id": 10,
            "q": "After infection, malware sends browser credentials, screenshots every 30 seconds, and microphone recordings to an external server. This is:",
            "options": ["Adware", "Spyware / Info Stealer", "Locker Ransomware", "Bloatware"],
            "ans": "B",
            "explanation": "تجسس على الشاشة والمايك وسرقة بيانات التصفح هو <strong class='en-inline'>Spyware / Info Stealer</strong>."
        },
        {
            "id": 11,
            "q": "Which malware type is specifically designed to hide processes, files, and malicious activity from the OS and Task Manager?",
            "options": ["Keylogger", "Rootkit", "Ransomware", "Adware"],
            "ans": "B",
            "explanation": "<strong class='en-inline'>Rootkit</strong> يخفي العمليات والملفات الخبيثة عن نظام التشغيل و<span class='en-inline'>Task Manager</span>."
        },
        {
            "id": 12,
            "q": "What is a 'Maintenance Hook' in software security?",
            "options": [
                "An authorized antivirus signature update.",
                "A backdoor left by programmers to debug and test programs that bypasses normal authentication.",
                "A hardware keylogger attached to USB ports.",
                "A sandbox virtual machine snapshot."
            ],
            "ans": "B",
            "explanation": "<span class='en-inline'>Maintenance Hook</span> هو نوع من الـ <span class='en-inline'>Backdoor</span> بيتركه المبرمجون للاختبار والصيانة ويتخطى المصادقة."
        },
        {
            "id": 13,
            "q": "How did Stuxnet (2010) physically damage uranium enrichment centrifuges while hiding from operators?",
            "options": [
                "By sending mass phishing emails to the plant's suppliers.",
                "By spreading via USB drives and using a PLC rootkit to alter centrifuge speeds while feeding normal-looking data to monitors.",
                "By launching a DNS amplification DDoS attack.",
                "By displaying fake Locker Ransomware pop-ups."
            ],
            "ans": "B",
            "explanation": "<span class='en-inline'>Stuxnet</span> انتشر عبر USB واستخدم <span class='en-inline'>PLC Rootkit</span> لتخريب الأجهزة فيزيائياً مع عرض بيانات طبيعية للمراقبين."
        },
        {
            "id": 14,
            "q": "What are pre-packaged crimeware toolkits (often PHP scripts like Angler or Blackhole) used to automate cyberattacks called?",
            "options": ["Sandbox VMs", "Exploit Kits", "Bloom Filters", "Honeypots"],
            "ans": "B",
            "explanation": "<strong class='en-inline'>Exploit Kits</strong> حزم برمجية جاهزة بتسهّل على المهاجمين المبتدئين نشر البرمجيات الخبيثة."
        },
        {
            "id": 15,
            "q": "Why is 1st-Generation Signature-Based Antivirus ineffective against zero-day and fileless malware?",
            "options": [
                "It requires a physical firewall to run.",
                "It only matches disk files against known hash/byte signatures, so unknown zero-days and RAM-only fileless malware evade it.",
                "It always produces 100% false positives.",
                "It disables the Windows Registry."
            ],
            "ans": "B",
            "explanation": "الجيل الأول بيعتمد على بصمات معروفة على القرص، فبيفشل ضد الـ <span class='en-inline'>Zero-day</span> (مجهول) والـ <span class='en-inline'>Fileless</span> (في الـ RAM فقط)."
        },
        {
            "id": 16,
            "q": "Which Antivirus generation uses static analysis to inspect a file's code structure and suspicious API calls WITHOUT executing it?",
            "options": [
                "1st Gen (Signature-based)",
                "2nd Gen (Heuristic-based)",
                "3rd Gen (Behavior-based)",
                "4th Gen (EDR)"
            ],
            "ans": "B",
            "explanation": "الجيل الثاني (<strong class='en-inline'>Heuristic-based</strong>) بيعمل تحليل ثابت (<span class='en-inline'>Static analysis</span>) للكود وهيكلته بدون تشغيله."
        },
        {
            "id": 17,
            "q": "What is a major challenge faced by 3rd-Generation Behavior-Based / Sandbox detection?",
            "options": [
                "It cannot detect unknown zero-day attacks.",
                "Sandbox-aware malware detects VM artifacts or lack of human mouse movement and stays dormant until timeout.",
                "It never uses CPU or RAM resources.",
                "It works only for encrypted emails."
            ],
            "ans": "B",
            "explanation": "من أكبر تحديات الـ <span class='en-inline'>Sandbox</span> إن البرمجيات المتطورة (<span class='en-inline'>Sandbox-aware</span>) بتكتشف البيئة الوهمية وتوقف نشاطها."
        },
        {
            "id": 18,
            "q": "A calculator app suddenly tries to modify critical Windows Registry keys during execution. Which detection method catches this anomaly?",
            "options": [
                "Signature-based hash matching",
                "Behavior-based detection",
                "Typosquatting defense",
                "Dumpster diving audit"
            ],
            "ans": "B",
            "explanation": "مقارنة السلوك الفعلي وقت التشغيل ضد السلوك الطبيعي (<span class='en-inline'>Baseline</span>) هو جوهر <strong class='en-inline'>Behavior-based detection</strong>."
        },
        {
            "id": 19,
            "q": "Which 4th-Generation security solution aggregates telemetry across ALL endpoints to a central database and can automatically isolate an infected host?",
            "options": [
                "Endpoint Detection and Response (EDR)",
                "Classic MD5 Scanner",
                "Local hosts file",
                "Simple Packet Filter"
            ],
            "ans": "A",
            "explanation": "<strong class='en-inline'>EDR</strong> يجمع البيانات من كل الـ Endpoints مركزياً ويقدر يعزل الجهاز المصاب وينهي العمليات الخبيثة تلقائياً."
        },
        {
            "id": 20,
            "q": "Which requirement of malware countermeasures means the solution resists evasion techniques used by attackers?",
            "options": ["Generalization", "Timeliness", "Resiliency", "Minimal DoS costs"],
            "ans": "C",
            "explanation": "<strong class='en-inline'>Resiliency</strong> تعني قدرة الحل الدفاعي على مقاومة محاولات التخفي والـ <span class='en-inline'>Evasion</span>."
        }
    ]
}
