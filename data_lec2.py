# -*- coding: utf-8 -*-

LEC2_DATA = {
    "id": "lec2",
    "number": 2,
    "short_label": "Threats",
    "title": "Cybersecurity Threat Landscape",
    "instructor": "Dr. Alshaimaa Abo-alian",
    "faculty": "Faculty of Computer & Information Sciences, Ain Shams University",
    "badge": "L2: Actors, Surfaces & Frameworks",
    "summary_html": """
    <div class="space-y-6 ar-block">
        <!-- Exam Hotspots Banner -->
        <div class="p-5 rounded-xl bg-gradient-to-l from-amber-950/60 via-slate-900 to-slate-900 border border-amber-500/50">
            <h3 class="text-lg font-bold text-amber-300 mb-2 flex items-center gap-2">
                <span>🎯</span> توقعات الامتحان ونقاط التركيز (<span class="en-inline">Exam Hotspots — L2</span>)
            </h3>
            <ul class="list-disc list-inside space-y-1.5 text-xs sm:text-sm text-slate-200">
                <li><strong><span class="en-inline text-cyan-300">STRIDE Model</span> (مضمون في الامتحانات!):</strong> ربط كل حرف بالانتهاك بتاعه — مثلاً <span class="en-inline">Tampering</span> = تعديل البيانات بدون إذن (<span class="en-inline">Integrity</span>) — جه نصاً في امتحان 2023/سابق!</li>
                <li><strong>دوافع الـ <span class="en-inline">Threat Actors</span>:</strong> سيناريو هجوم فدية على مستشفى = <span class="en-inline">Cybercriminal</span> (هدف مادي)، مقابل <span class="en-inline">Hacktivist</span> (هدف سياسي/اجتماعي)، مقابل <span class="en-inline">Nation-State / APT</span> (تجسس وتخريب طويل المدى).</li>
                <li><strong>مقارنة <span class="en-inline">Attack Surface</span> vs <span class="en-inline">Threat Vector</span>:</strong> الـ <span class="en-inline">Surface</span> هو المكان (Where)، والـ <span class="en-inline">Vector</span> هو الطريقة (How).</li>
                <li><strong><span class="en-inline">NIST CSF 2.0</span>:</strong> الوظيفة السادسة الجديدة <span class="en-inline text-amber-300">Govern (GV)</span> وباقي الوظائف الخمس.</li>
            </ul>
        </div>

        <!-- Section 1: Hacker Types -->
        <div class="p-5 rounded-xl bg-slate-900/80 border border-slate-800">
            <h3 class="text-xl font-bold text-cyan-400 mb-3 flex items-center gap-2">
                <span>🎭</span> 1. أنواع الهاكرز (<span class="en-inline">Types of Hackers</span>)
            </h3>
            <div class="grid grid-cols-1 md:grid-cols-3 gap-4 text-xs">
                <div class="p-4 bg-emerald-950/20 border border-emerald-800/40 rounded-lg">
                    <h4 class="text-emerald-400 font-bold mb-1"><span class="en-inline">White-Hat Hackers</span></h4>
                    <span class="text-[11px] text-emerald-300 font-mono block mb-1.5">Authorized (مصرح لهم)</span>
                    <p class="text-slate-300">بيشتغلوا بتصريح رسمي من المؤسسة لاكتشاف الثغرات وسدها وحماية النظام.</p>
                </div>
                <div class="p-4 bg-rose-950/20 border border-rose-800/40 rounded-lg">
                    <h4 class="text-rose-400 font-bold mb-1"><span class="en-inline">Black-Hat Hackers</span></h4>
                    <span class="text-[11px] text-rose-300 font-mono block mb-1.5">Unauthorized (غير مصرح + نية خبيثة)</span>
                    <p class="text-slate-300">بيقتحموا الأنظمة بدون إذن لكسر الـ <span class="en-inline">CIA triad</span> بغرض السرقة أو الفدية أو التخريب.</p>
                </div>
                <div class="p-4 bg-amber-950/20 border border-amber-800/40 rounded-lg">
                    <h4 class="text-amber-400 font-bold mb-1"><span class="en-inline">Gray-Hat Hackers</span></h4>
                    <span class="text-[11px] text-amber-300 font-mono block mb-1.5">Unauthorized + بدون تدمير</span>
                    <p class="text-slate-300">بيدخل بدون إذن مسبق، لكن مش نيته التخريب؛ يلاقي الثغرة ويبلغ الشركة وغالباً يطلب مكافأة.</p>
                </div>
            </div>
        </div>

        <!-- Section 2: Threat Actors -->
        <div class="p-5 rounded-xl bg-slate-900/80 border border-slate-800">
            <h3 class="text-xl font-bold text-cyan-400 mb-3 flex items-center gap-2">
                <span>👥</span> 2. تصنيف المهاجمين ودوافعهم (<span class="en-inline">Threat Actors</span>)
            </h3>
            <div class="space-y-2.5 text-xs text-slate-300">
                <div class="p-3 bg-slate-800/40 rounded border border-slate-700/60">
                    <strong class="text-cyan-300"><span class="en-inline">Script Kiddies</span> (مهارة ضعيفة):</strong> أشخاص غير محترفين بيستخدموا أدوات جاهزة ومجانية بشكل عشوائي بدافع الفضول أو الشهرة أو <span class="en-inline">DoS</span>.
                </div>
                <div class="p-3 bg-slate-800/40 rounded border border-slate-700/60">
                    <strong class="text-cyan-300"><span class="en-inline">Hacktivists &amp; Cyberterrorists</span> (أيديولوجية/سياسة):</strong> الـ <span class='en-inline'>Hacktivists</span> (مثل <span class='en-inline'>Anonymous</span>) دافعهم سياسي أو اجتماعي مش الفلوس! أما <span class='en-inline'>Cyberterrorists</span> فأكثر تطرفاً وبيستهدفوا البنية التحتية الحساسة لنشر الذعر.
                </div>
                <div class="p-3 bg-slate-800/40 rounded border border-slate-700/60">
                    <strong class="text-cyan-300"><span class="en-inline">Organized Cybercrime</span> (ربح مادي):</strong> عصابات منظمة كشركات هدفها الأساسي <strong>الفلوس</strong> عن طريق الـ <span class='en-inline'>Ransomware</span>، <span class='en-inline'>Phishing</span>، وبيع البيانات في <span class='en-inline'>Dark Web</span>.
                </div>
                <div class="p-3 bg-slate-800/40 rounded border border-rose-800/50">
                    <strong class="text-rose-300"><span class="en-inline">Nation-State Attackers (APTs)</span> (تمويل دول):</strong> أجهزة استخبارات وجيوش إلكترونية بتمويل ضخم وبلا قيود وقت. بتنفذ هجمات <span class='en-inline'>Advanced Persistent Threats (APT)</span>: متقدمة (<span class='en-inline'>Zero-days</span>) ومستمرة (<span class='en-inline'>Persistent</span>) لشهور وسنين للتجسس أو التخريب.
                </div>
                <div class="p-3 bg-slate-800/40 rounded border border-amber-800/50">
                    <strong class="text-amber-300"><span class="en-inline">Shadow IT &amp; Insider Threats</span> (داخلي):</strong> الـ <span class='en-inline'>Shadow IT</span> موظف بيستخدم أدوات غير مصرح بها (مثل <span class='en-inline'>Google Drive</span> شخصي) لتسهيل شغله بحسن نية فيسرّب بيانات. الـ <span class='en-inline'>Insider Threat</span> موظف بيسيء استخدام صلاحياته عمداً أو إهمالاً.
                </div>
            </div>
            <figure class="concept-fig mt-4 max-w-2xl mx-auto">
                <img src="assets/lec2/l2_threat_actors.webp" alt="Threat Actors Spectrum" loading="lazy" />
                <figcaption><span>👥 خريطة مقارنة أنواع المهاجمين ودوافعهم ومستوى مهاراتهم</span><span class="font-mono text-cyan-400">🔍 Zoom</span></figcaption>
            </figure>
        </div>

        <!-- Section 3: Attack Surface vs Threat Vector -->
        <div class="p-5 rounded-xl bg-slate-900/80 border border-slate-800">
            <h3 class="text-xl font-bold text-cyan-400 mb-3 flex items-center gap-2">
                <span>🌐</span> 3. الفرق بين <span class="en-inline">Attack Surface</span> و <span class="en-inline">Threat Vector</span>
            </h3>
            <div class="grid grid-cols-1 md:grid-cols-2 gap-4 text-xs text-slate-300">
                <div class="p-4 bg-slate-800/50 rounded-lg border border-slate-700">
                    <h4 class="text-cyan-300 font-bold mb-1"><span class="en-inline">Attack Surface (The "WHERE")</span></h4>
                    <p>مجموع كل نقاط الدخول المحتملة اللي المهاجم يقدر يستغلها (زي <span class="en-inline">Open ports, Public APIs, Web apps, Employees</span>).</p>
                </div>
                <div class="p-4 bg-slate-800/50 rounded-lg border border-slate-700">
                    <h4 class="text-cyan-300 font-bold mb-1"><span class="en-inline">Threat Vector (The "HOW")</span></h4>
                    <p>الطريقة أو الأداة الفعلية اللي المهاجم بيدخل بيها (زي <span class="en-inline">Phishing email, SQL injection, USB drive, Brute force</span>).</p>
                </div>
            </div>
            <div class="mt-3 p-3 bg-slate-800/30 rounded border border-cyan-500/30 text-xs text-cyan-200">
                💡 <strong>القاعدة الذهبية:</strong> إيميل الـ <span class="en-inline">Phishing</span> هو الـ <strong class="en-inline">Threat Vector</strong> (الطريقة)، والموظف اللي بيستقبله هو جزء من الـ <strong class="en-inline">Attack Surface</strong> (مكان الدخول).
            </div>
        </div>

        <!-- Section 4: NIST CSF 2.0 -->
        <div class="p-5 rounded-xl bg-slate-900/80 border border-slate-800">
            <h3 class="text-xl font-bold text-cyan-400 mb-3 flex items-center gap-2">
                <span>🏛️</span> 4. إطار <span class="en-inline">NIST CSF 2.0</span> (6 وظائف أساسية)
            </h3>
            <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-3 text-xs text-slate-300">
                <div class="p-3 bg-amber-950/20 border border-amber-700/50 rounded"><strong class="text-amber-400 block">1. <span class="en-inline">GOVERN (GV)</span> — جديد في 2.0</strong>وضع استراتيجية المخاطر، السياسات، والمسؤوليات.</div>
                <div class="p-3 bg-blue-950/20 border border-blue-700/50 rounded"><strong class="text-blue-400 block">2. <span class="en-inline">IDENTIFY (ID)</span></strong>جرد الأصول (<span class="en-inline">Assets</span>) وتقييم المخاطر.</div>
                <div class="p-3 bg-purple-950/20 border border-purple-700/50 rounded"><strong class="text-purple-400 block">3. <span class="en-inline">PROTECT (PR)</span></strong>تطبيق الحماية (<span class="en-inline">IAM, Encryption, Training</span>).</div>
                <div class="p-3 bg-yellow-950/20 border border-yellow-700/50 rounded"><strong class="text-yellow-400 block">4. <span class="en-inline">DETECT (DE)</span></strong>المراقبة المستمرة واكتشاف الشذوذ (<span class="en-inline">Logs / Alerts</span>).</div>
                <div class="p-3 bg-rose-950/20 border border-rose-700/50 rounded"><strong class="text-rose-400 block">5. <span class="en-inline">RESPOND (RS)</span></strong>التعامل مع الحوادث، الاحتواء، والتحليل.</div>
                <div class="p-3 bg-emerald-950/20 border border-emerald-700/50 rounded"><strong class="text-emerald-400 block">6. <span class="en-inline">RECOVER (RC)</span></strong>استعادة الأنظمة والبيانات للوضع الطبيعي.</div>
            </div>
            <figure class="concept-fig mt-4 max-w-2xl mx-auto">
                <img src="assets/lec2/l2_nist_csf.webp" alt="NIST CSF 2.0 Wheel and Categories" loading="lazy" />
                <figcaption><span>🏛️ عجلة وجدول إطار NIST CSF 2.0 بالوظائف الست (Govern في المنتصف)</span><span class="font-mono text-cyan-400">🔍 Zoom</span></figcaption>
            </figure>
        </div>

        <!-- Section 5: Threat Modeling -->
        <div class="p-5 rounded-xl bg-slate-900/80 border border-slate-800">
            <h3 class="text-xl font-bold text-cyan-400 mb-3 flex items-center gap-2">
                <span>📐</span> 5. نمذجة التهديدات (<span class="en-inline">Threat Modeling: STRIDE, DREAD, PASTA, ATT&amp;CK</span>)
            </h3>
            <p class="text-xs text-slate-300 mb-3">
                فلسفتها: <span class="en-inline text-cyan-300 font-mono">"Think like an attacker to defend like an architect."</span> وبتجاوب على 4 أسئلة: إحنا بنبني إيه؟ إيه اللي ممكن يبوظ؟ هنتصرف إزاي؟ وعملنا شغلنا كويس قد إيه؟
            </p>
            <div class="overflow-x-auto text-xs mb-4" dir="ltr">
                <table class="w-full text-left border border-slate-800">
                    <thead class="bg-slate-800 text-slate-300">
                        <tr>
                            <th class="p-2 border border-slate-700">Letter</th>
                            <th class="p-2 border border-slate-700">STRIDE Category</th>
                            <th class="p-2 border border-slate-700">Violates</th>
                            <th class="p-2 border border-slate-700">المعنى بالعربي + Mitigation</th>
                        </tr>
                    </thead>
                    <tbody class="divide-y divide-slate-800 text-slate-300">
                        <tr><td class="p-2 font-bold text-cyan-400">S</td><td class="p-2">Spoofing</td><td class="p-2">Authenticity</td><td class="p-2 ar-block">انتحال شخصية/IP ➔ الحل: <span class="en-inline text-emerald-300">MFA / Strong Auth</span></td></tr>
                        <tr><td class="p-2 font-bold text-cyan-400">T</td><td class="p-2">Tampering</td><td class="p-2">Integrity</td><td class="p-2 ar-block">تعديل البيانات بدون إذن ➔ الحل: <span class="en-inline text-emerald-300">Hashes, HMAC, ACLs</span></td></tr>
                        <tr><td class="p-2 font-bold text-cyan-400">R</td><td class="p-2">Repudiation</td><td class="p-2">Non-repudiation</td><td class="p-2 ar-block">إنكار الفعل (ومسح الـ Logs) ➔ الحل: <span class="en-inline text-emerald-300">Audit Logs, Digital Sig</span></td></tr>
                        <tr><td class="p-2 font-bold text-cyan-400">I</td><td class="p-2">Info Disclosure</td><td class="p-2">Confidentiality</td><td class="p-2 ar-block">تسريب/كشف بيانات سرية ➔ الحل: <span class="en-inline text-emerald-300">Encryption (TLS/AES)</span></td></tr>
                        <tr><td class="p-2 font-bold text-cyan-400">D</td><td class="p-2">Denial of Service</td><td class="p-2">Availability</td><td class="p-2 ar-block">تعطيل الخدمة وإغراق السيرفر ➔ الحل: <span class="en-inline text-emerald-300">Rate Limiting, Redundancy</span></td></tr>
                        <tr><td class="p-2 font-bold text-cyan-400">E</td><td class="p-2">Elevation of Privilege</td><td class="p-2">Authorization</td><td class="p-2 ar-block">مستخدم عادي ياخد صلاحية Admin ➔ الحل: <span class="en-inline text-emerald-300">Least Privilege</span></td></tr>
                    </tbody>
                </table>
            </div>
            <div class="grid grid-cols-1 md:grid-cols-3 gap-3 text-xs text-slate-300">
                <div class="p-3 bg-slate-800/40 rounded border border-slate-700">
                    <strong class="text-white block mb-1"><span class="en-inline">DREAD</span> (مات/اتوقف)</strong>
                    متوسط 5 عوامل: <span class="en-inline font-mono text-cyan-300">(D+R+E+A+D)/5</span> (<span class="en-inline">Damage, Reproducibility, Exploitability, Affected users, Discoverability</span>). ميكروسوفت وقفته لأنه <strong>شخصي (<span class="en-inline">Subjective</span>)</strong> ونتائجه غير متسقة.
                </div>
                <div class="p-3 bg-slate-800/40 rounded border border-slate-700">
                    <strong class="text-white block mb-1"><span class="en-inline">PASTA</span> (7 خطوات)</strong>
                    <span class="en-inline">Process for Attack Simulation &amp; Threat Analysis</span> — بيركز على تأثير البزنس ومحاكاة الهجمات الواقعية.
                </div>
                <div class="p-3 bg-slate-800/40 rounded border border-slate-700">
                    <strong class="text-white block mb-1"><span class="en-inline">MITRE ATT&amp;CK</span></strong>
                    قاعدة معرفية لسلوك المهاجمين: <strong class="text-cyan-300 en-inline">Tactics</strong> (الهدف/Why)، <strong class="text-cyan-300 en-inline">Techniques</strong> (الطريقة/How)، <strong class="text-cyan-300 en-inline">Procedures</strong> (الأمر والأداة/What).
                </div>
            </div>
            <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3 mt-4">
                <figure class="concept-fig">
                    <img src="assets/lec2/l2_stride.webp" alt="STRIDE Threat Modeling" loading="lazy" />
                    <figcaption><span>📐 STRIDE Model</span><span class="font-mono text-cyan-400">🔍</span></figcaption>
                </figure>
                <figure class="concept-fig">
                    <img src="assets/lec2/l2_dread.webp" alt="DREAD Risk Model" loading="lazy" />
                    <figcaption><span>📊 DREAD Scoring</span><span class="font-mono text-cyan-400">🔍</span></figcaption>
                </figure>
                <figure class="concept-fig">
                    <img src="assets/lec2/l2_pasta.webp" alt="PASTA 7 Steps" loading="lazy" />
                    <figcaption><span>🍝 PASTA 7-Step</span><span class="font-mono text-cyan-400">🔍</span></figcaption>
                </figure>
                <figure class="concept-fig">
                    <img src="assets/lec2/l2_mitre_ttp.webp" alt="MITRE ATT&CK TTPs" loading="lazy" />
                    <figcaption><span>🎯 MITRE ATT&amp;CK TTPs</span><span class="font-mono text-cyan-400">🔍</span></figcaption>
                </figure>
            </div>
        </div>
    </div>
    """,
    "memory_aids": [
        {"title": "White vs Black vs Gray Hat", "content": "White = مصرح + حماية. Black = غير مصرح + تخريب. Gray = غير مصرح + بدون نية تخريب (بيبلغ الشركة)."},
        {"title": "Attack Surface vs Threat Vector", "content": "Attack Surface = المكان (WHERE — البورت، الموظف). Threat Vector = الطريقة (HOW — إيميل Phishing، SQLi)."},
        {"title": "NIST CSF 2.0 (G-I-P-D-R-R)", "content": "Govern (GV الجديدة) ➔ Identify ➔ Protect ➔ Detect ➔ Respond ➔ Recover."},
        {"title": "STRIDE (S-T-R-I-D-E)", "content": "S=Spoofing(هوية) | T=Tampering(تعديل) | R=Repudiation(إنكار) | I=Info Disclosure(تسريب) | D=DoS(تعطيل) | E=Elevation(ترقية صلاحية)."},
        {"title": "Why DREAD Was Dropped", "content": "اتوقف عشان التقييم فيه شخصي جداً (Subjective & Inconsistent) بين محلل والتاني."},
        {"title": "Threat Actors by Motive", "content": "Script Kiddie (فضول) | Hacktivist (سياسة مش فلوس) | Cybercriminal (فلوس وفدية) | Nation-State (تجسس وتخريب طويل المدى)."},
        {"title": "Shadow IT", "content": "موظف يستخدم تطبيقات سحابية غير معتمدة (مثل Google Drive الشخصي) لتسهيل الشغل فيسبب تسريب غير مقصود."},
        {"title": "MITRE ATT&CK (T-T-P)", "content": "Tactics = Why (الهدف) | Techniques = How (الأسلوب) | Procedures = What (الأداة/الكود الفعلي)."}
    ],
    "memory_drills_html": """
    <div class="p-5 rounded-2xl bg-slate-900/90 border border-cyan-500/30 space-y-4 ar-block">
        <h3 class="text-lg font-bold text-cyan-300 flex items-center gap-2">
            <span>🧠</span> إزاي تحفظ المحاضرة دي بسهولة؟ (<span class="en-inline">Memory Hacks &amp; Drills</span>)
        </h3>
        <div class="grid grid-cols-1 md:grid-cols-2 gap-4 text-xs sm:text-sm text-slate-300">
            <div class="p-4 rounded-xl bg-slate-950/80 border border-slate-800 space-y-2">
                <strong class="text-amber-300 block">1. قصة سريعة لحفظ <span class="en-inline">STRIDE</span> في 30 ثانية:</strong>
                <p>تخيل حرامي دخل بنك: انتحل شخصية عميل (<strong>S</strong>poofing) ➔ عدّل في الرصيد (<strong>T</strong>ampering) ➔ أنكر إنه دخل ومسح الكاميرا (<strong>R</strong>epudiation) ➔ سرق بيانات العملاء (<strong>I</strong>nfo Disclosure) ➔ وقّف السيستم (<strong>D</strong>oS) ➔ وخد صلاحية المدير (<strong>E</strong>levation).</p>
            </div>
            <div class="p-4 rounded-xl bg-slate-950/80 border border-slate-800 space-y-2">
                <strong class="text-emerald-300 block">2. خطوات عملية في 3 دقايق لتثبيت المحاضرة:</strong>
                <ul class="space-y-1.5">
                    <li>✅ اكتب الـ 6 حروف <span class="en-inline">S-T-R-I-D-E</span> في ورقة واكتب قدام كل حرف بيكسر إيه (<span class="en-inline">Authenticity, Integrity, Non-repudiation, Confidentiality, Availability, Authorization</span>).</li>
                    <li>✅ راجع ترتيب <span class="en-inline">NIST CSF 2.0</span> وركز على كلمة <span class="en-inline">Govern (GV)</span>.</li>
                    <li>✅ فرّق في جملة بين <span class="en-inline">Tactics (Why)</span> و <span class="en-inline">Techniques (How)</span> و <span class="en-inline">Procedures (What)</span>.</li>
                </ul>
            </div>
        </div>
    </div>
    """,
    "mcqs": [
        {
            "id": 1,
            "q": "Which type of hacker breaks into systems without prior authorization, but discloses vulnerabilities directly to the vendor without causing malicious destruction?",
            "options": ["White-hat hacker", "Black-hat hacker", "Gray-hat hacker", "Script kiddie"],
            "ans": "C",
            "explanation": "<span class='en-inline'>Gray-hat hackers</span> بيدخلوا بدون تصريح مسبق لكن بدون نية تخريب، وهدفهم تبليغ الشركة بالثغرة."
        },
        {
            "id": 2,
            "q": "What primary characteristic defines 'Script Kiddies'?",
            "options": [
                "Extensive expertise in reverse-engineering binaries.",
                "High skill and deep financial backing from organized syndicates.",
                "Lack of advanced technical skill, relying on pre-made automated tools and exploits.",
                "Exclusively launching attacks inside physical server rooms."
            ],
            "ans": "C",
            "explanation": "<span class='en-inline'>Script Kiddies</span> معندهمش مهارات تقنية عميقة وبيعتمدوا على أدوات وسكربتات جاهزة عملها غيرهم."
        },
        {
            "id": 3,
            "q": "What is the primary motivation driving Hacktivist groups like Anonymous or WikiLeaks?",
            "options": [
                "Illegal financial gain through ransomware extortion.",
                "Advancing political, social, or ideological beliefs through disruption and data leaks.",
                "Conducting state-sponsored military espionage.",
                "Assisting enterprise organizations in hardening network security."
            ],
            "ans": "B",
            "explanation": "الـ <span class='en-inline'>Hacktivists</span> دافعهم سياسي أو اجتماعي أو أيديولوجي (مش الفلوس)، عن طريق تشويه المواقع أو تسريب البيانات."
        },
        {
            "id": 4,
            "q": "How do Cyberterrorists primarily differ from general Hacktivists?",
            "options": [
                "They never use Distributed Denial of Service (DDoS) attacks.",
                "They hold more extreme aims, specifically attacking critical infrastructure to spread fear and cause widespread disruption.",
                "They are strictly authorized internal corporate personnel.",
                "They have no ideological or political agenda."
            ],
            "ans": "B",
            "explanation": "<span class='en-inline'>Cyberterrorists</span> أهدافهم أكثر تطرفاً وبيستهدفوا البنية التحتية الحرجة (<span class='en-inline'>Critical Infrastructure</span>) لنشر الرعب والتعطيل الواسع."
        },
        {
            "id": 5,
            "q": "What distinguishes Advanced Persistent Threats (APTs) launched by Nation-State actors?",
            "options": [
                "They only execute quick, short-lived denial of service attacks.",
                "They are opportunistic, random, and rely solely on free public scripts.",
                "They utilize sophisticated, innovative evasion techniques (Advanced) and maintain long-term covert access (Persistent).",
                "They are carried out exclusively by young lone actors seeking social media clout."
            ],
            "ans": "C",
            "explanation": "<span class='en-inline'>APT</span> بتتميز إنها متقدمة تقنياً (<span class='en-inline'>Advanced</span>) وبتفضل متخفية جوه الشبكة فترات طويلة (<span class='en-inline'>Persistent</span>) للتجسس أو التخريب."
        },
        {
            "id": 6,
            "q": "When employees use unapproved cloud storage services to share corporate files because corporate tools are inconvenient, what security issue is occurring?",
            "options": ["Nation-State Espionage", "Shadow IT", "Zero-day exploitation", "Physical Security Breach"],
            "ans": "B",
            "explanation": "استخدام الموظفين لبرامج أو خدمات سحابية غير معتمدة من الـ IT بيُسمى <strong class='en-inline'>Shadow IT</strong>."
        },
        {
            "id": 7,
            "q": "Which statement correctly captures the relationship between Attack Surface and Threat Vector?",
            "options": [
                "Attack surface is the technique (how), while threat vector is the entry point (where).",
                "Attack surface is the entry points/vulnerabilities (where), while threat vector is the specific method/technique (how).",
                "They are interchangeable terms referring to firewall rules.",
                "Threat vectors only apply to physical facilities."
            ],
            "ans": "B",
            "explanation": "الـ <span class='en-inline'>Attack Surface</span> هو مكان الدخول (<span class='en-inline'>WHERE</span>)، بينما <span class='en-inline'>Threat Vector</span> هو الطريقة (<span class='en-inline'>HOW</span>)."
        },
        {
            "id": 8,
            "q": "Which function was added as a foundational core function in the NIST Cybersecurity Framework (CSF 2.0)?",
            "options": ["Govern (GV)", "Audit (AU)", "Compensate (CP)", "Isolate (IS)"],
            "ans": "A",
            "explanation": "إصدار <span class='en-inline'>NIST CSF 2.0</span> أضاف وظيفة سادسة أساسية هي <strong class='en-inline'>Govern (GV)</strong> للحوكمة وإدارة الاستراتيجية."
        },
        {
            "id": 9,
            "q": "In NIST CSF, which function involves continuous monitoring, anomaly detection, and security logging?",
            "options": ["Identify", "Protect", "Detect", "Recover"],
            "ans": "C",
            "explanation": "المراقبة المستمرة واكتشاف الشذوذ (<span class='en-inline'>Continuous Monitoring &amp; Alerts</span>) من اختصاص وظيفة <strong class='en-inline'>Detect (DE)</strong>."
        },
        {
            "id": 10,
            "q": "Which core principle encapsulates the mindset of threat modeling?",
            "options": [
                "'Trust, but verify.'",
                "'Think like an attacker to defend like an architect.'",
                "'Security through obscurity is paramount.'",
                "'Detecting incidents is better than preventing them.'"
            ],
            "ans": "B",
            "explanation": "الشعار الأساسي لـ <span class='en-inline'>Threat Modeling</span> هو: <span class='en-inline'>Think like an attacker to defend like an architect</span>."
        },
        {
            "id": 11,
            "q": "What are the four fundamental questions answered during threat modeling?",
            "options": [
                "Who attacked? How much money was lost? Who is to blame? Can we prosecute?",
                "What are we building? What can go wrong? What are we going to do about it? How well are we doing?",
                "Which hardware is oldest? When is the warranty expiring? Who is the vendor? What is the price?",
                "What is our budget? How many servers do we have? Is our firewall active? Who is on call?"
            ],
            "ans": "B",
            "explanation": "الأسئلة الـ 4 في <span class='en-inline'>Threat Modeling</span>: ماذا نبني؟ إيه اللي ممكن يبوظ؟ هنتصرف إزاي؟ وقيمنا حلنا إزاي؟"
        },
        {
            "id": 12,
            "q": "In Microsoft's STRIDE framework, which threat category corresponds to an attacker impersonating another legitimate user or system?",
            "options": ["Spoofing", "Tampering", "Repudiation", "Elevation of Privilege"],
            "ans": "A",
            "explanation": "<strong class='en-inline'>Spoofing</strong> معناه انتحال هوية مستخدم أو جهاز شرعي."
        },
        {
            "id": 13,
            "q": "What is the recommended technical mitigation against 'Tampering' in the STRIDE model?",
            "options": [
                "Load balancing and server redundancy",
                "Cryptographic checksums, hashes, and strict access controls",
                "User education against social engineering",
                "Auto-logout after session inactivity"
            ],
            "ans": "B",
            "explanation": "الـ <span class='en-inline'>Tampering</span> بيكسر الـ <span class='en-inline'>Integrity</span>، وبالتالي الحل هو <span class='en-inline'>Hashes / HMAC / Checksums</span> وصلاحيات صارمة."
        },
        {
            "id": 14,
            "q": "An attacker fraudulently transfers company funds and subsequently deletes the audit logs to deny performing the action. Which STRIDE category does this represent?",
            "options": ["Tampering", "Repudiation", "Information Disclosure", "Elevation of Privilege"],
            "ans": "B",
            "explanation": "إنكار القيام بفعل مع مسح السجلات اسمه <strong class='en-inline'>Repudiation</strong> (عكسه <span class='en-inline'>Non-repudiation</span>)."
        },
        {
            "id": 15,
            "q": "How does the DREAD risk assessment model calculate the overall threat risk score?",
            "options": [
                "Score = Damage × Exploitability",
                "Score = (Damage + Reproducibility + Exploitability + Affected Users + Discoverability) / 5",
                "Score = Base Metrics + Temporal Metrics + Environmental Metrics",
                "Score = (Threat × Vulnerability) / Impact"
            ],
            "ans": "B",
            "explanation": "في <span class='en-inline'>DREAD</span> بنجمع الـ 5 عناصر ونقسمهم على 5 (<span class='en-inline'>Average</span>)."
        },
        {
            "id": 16,
            "q": "Why was the DREAD threat scoring model largely discontinued by Microsoft?",
            "options": [
                "It was too computationally expensive to compute with algorithms.",
                "It suffered from high subjectivity and inconsistency between different security analysts.",
                "It failed to address cloud computing environments.",
                "It was replaced by the FBI's cybercrime statistics."
            ],
            "ans": "B",
            "explanation": "اتوقف عشان التقييم فيه شخصي (<span class='en-inline'>Subjective</span>) وغير متسق من شخص للتاني."
        },
        {
            "id": 17,
            "q": "What is PASTA in the context of threat modeling?",
            "options": [
                "A password salting algorithm developed by Cisco.",
                "A 7-step risk-centric threat modeling framework focused on attack simulation.",
                "A hardware token protocol for generating one-time passwords.",
                "A database query tool for auditing SQL permissions."
            ],
            "ans": "B",
            "explanation": "<span class='en-inline'>PASTA</span> هي منهجية من 7 خطوات بتركز على المخاطر ومحاكاة الهجمات (<span class='en-inline'>Risk-centric</span>)."
        },
        {
            "id": 18,
            "q": "In the MITRE ATT&CK framework, what represents the adversary's 'why' or short-term tactical goals (e.g., Initial Access, Exfiltration)?",
            "options": ["Procedures", "Techniques", "Tactics", "Exploits"],
            "ans": "C",
            "explanation": "في <span class='en-inline'>MITRE ATT&amp;CK</span>: الـ <strong class='en-inline'>Tactics</strong> بتمثل هدف المهاجم (<span class='en-inline'>Why</span>)."
        },
        {
            "id": 19,
            "q": "In MITRE ATT&CK, how is a 'Procedure' defined?",
            "options": [
                "The high-level policy approved by corporate management.",
                "The specific actions, tools, commands, and scripts used by an attacker to execute a technique.",
                "A legal document filed with law enforcement after an intrusion.",
                "The annual training plan for blue team analysts."
            ],
            "ans": "B",
            "explanation": "الـ <strong class='en-inline'>Procedures</strong> هي الأدوات والأوامر والسكربتات الفعلية (<span class='en-inline'>What</span>) اللي بينفذ بيها المهاجم الـ <span class='en-inline'>Technique</span>."
        },
        {
            "id": 20,
            "q": "An attacker uses a web proxy to exploit an unvalidated input field and elevate their account to root administrator. In STRIDE, this is an example of:",
            "options": ["Spoofing", "Elevation of Privilege", "Repudiation", "Denial of Service"],
            "ans": "B",
            "explanation": "الحصول على صلاحيات أعلى من المسموح بها (مثل <span class='en-inline'>root/admin</span>) يُسمى <strong class='en-inline'>Elevation of Privilege</strong>."
        }
    ]
}
