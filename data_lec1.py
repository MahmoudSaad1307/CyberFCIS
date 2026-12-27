# -*- coding: utf-8 -*-

LEC1_DATA = {
    "id": "lec1",
    "number": 1,
    "short_label": "Intro",
    "title": "Introduction to Cybersecurity",
    "instructor": "Dr. Alshaimaa Abo-alian",
    "faculty": "Faculty of Computer & Information Sciences, Ain Shams University",
    "badge": "L1: Foundations & Core Concepts",
    "summary_html": """
    <div class="space-y-6 ar-block">
        <!-- Exam Hotspots Banner -->
        <div class="p-5 rounded-xl bg-gradient-to-l from-amber-950/60 via-slate-900 to-slate-900 border border-amber-500/50">
            <h3 class="text-lg font-bold text-amber-300 mb-2 flex items-center gap-2">
                <span>🎯</span> توقعات الامتحان ونقاط التركيز (<span class="en-inline">Exam Hotspots — L1</span>)
            </h3>
            <ul class="list-disc list-inside space-y-1.5 text-xs sm:text-sm text-slate-200">
                <li><strong>ثابت في أسئلة الـ <span class="en-inline">MCQ</span>:</strong> الفرق بين <span class="en-inline text-cyan-300">CIA Triad</span> (أهداف المدافع) و <span class="en-inline text-rose-300">DAD Triad</span> (أهداف المهاجم).</li>
                <li><strong>تصنيف الـ <span class="en-inline">Security Controls</span>:</strong> أمثلة على <span class="en-inline">Technical</span> (Firewall/IDS) vs <span class="en-inline">Operational</span> (Log monitoring) vs <span class="en-inline">Managerial</span> (Policies/Training) vs <span class="en-inline">Physical</span> — جت مباشرة في امتحانات سابقة!</li>
                <li><strong>سلسلة الهجوم:</strong> ترتيب <span class="en-inline text-cyan-300">Vulnerability → Threat → Risk</span> وسؤال السيناريو (مثلاً: سيرفر شغال على OS قديم = <span class="en-inline">Vulnerability</span>).</li>
                <li><strong>الفرق الدقيق:</strong> <span class="en-inline">CVE</span> (رقم الثغرة) vs <span class="en-inline">CWE</span> (السبب الجذري) vs <span class="en-inline">CVSS</span> (درجة الخطورة 0–10).</li>
            </ul>
        </div>

        <!-- Section 1: Statistics -->
        <div class="p-5 rounded-xl bg-slate-900/80 border border-slate-800">
            <h3 class="text-xl font-bold text-cyan-400 mb-3 flex items-center gap-2">
                <span>📊</span> 1. نظرة عامة وإحصائيات 2024 (<span class="en-inline">Cybersecurity Statistics</span>)
            </h3>
            <p class="text-slate-300 text-sm mb-3">
                حسب تقارير <span class="en-inline">FBI / USA Facts</span>، الخسائر المالية من الهجمات الإلكترونية زادت بنسبة <strong class="text-rose-400">33%</strong> مقارنة بـ 2023:
            </p>
            <div class="grid grid-cols-2 md:grid-cols-4 gap-3 text-center my-4" dir="ltr">
                <div class="p-3 bg-slate-800/60 rounded-lg border border-slate-700/60">
                    <span class="text-xs text-slate-400 uppercase font-mono">2018 Losses</span>
                    <div class="text-lg font-bold text-slate-200">$2.7B</div>
                </div>
                <div class="p-3 bg-slate-800/60 rounded-lg border border-slate-700/60">
                    <span class="text-xs text-slate-400 uppercase font-mono">2021 Losses</span>
                    <div class="text-lg font-bold text-slate-200">$6.9B</div>
                </div>
                <div class="p-3 bg-slate-800/60 rounded-lg border border-slate-700/60">
                    <span class="text-xs text-slate-400 uppercase font-mono">2023 Losses</span>
                    <div class="text-lg font-bold text-amber-400">$12.5B</div>
                </div>
                <div class="p-3 bg-slate-800/60 rounded-lg border border-cyan-500/40">
                    <span class="text-xs text-cyan-400 uppercase font-mono">2024 (+33%)</span>
                    <div class="text-lg font-bold text-cyan-300">$16.6B</div>
                </div>
            </div>
            <ul class="list-disc list-inside space-y-1.5 text-slate-300 text-xs sm:text-sm">
                <li><strong>الأكثر انتشاراً (<span class="en-inline">Most Common</span>):</strong> الـ <span class="en-inline text-cyan-300">Phishing</span> (أكبر عدد ضحايا وشكاوى).</li>
                <li><strong>الأكثر تكلفة (<span class="en-inline">Costliest</span>):</strong> <span class="en-inline text-cyan-300">Investment Scams</span> بخسائر تتجاوز <strong>$6.6B</strong>.</li>
                <li><strong><span class="en-inline text-cyan-300">Business Email Compromise (BEC)</span>:</strong> خسائر <strong>$2.8B</strong> (21.4K شكوى)، و<span class="en-inline">Extortion</span> بـ <strong>$143.2M</strong>.</li>
            </ul>
            <figure class="concept-fig mt-4 max-w-xl mx-auto">
                <img src="assets/lec1/l1_stats.webp" alt="FBI Cyberattack Financial Losses Chart" loading="lazy" />
                <figcaption><span>📊 رسم بياني: تطور خسائر الهجمات الإلكترونية (FBI / USA Facts)</span><span class="font-mono text-cyan-400">🔍 Zoom</span></figcaption>
            </figure>
        </div>

        <!-- Section 2: Importance & InfoSec vs CyberSec -->
        <div class="p-5 rounded-xl bg-slate-900/80 border border-slate-800">
            <h3 class="text-xl font-bold text-cyan-400 mb-3 flex items-center gap-2">
                <span>🛡️</span> 2. الفرق بين <span class="en-inline">InfoSec</span> و <span class="en-inline">Cybersecurity</span> وأهميتها
            </h3>
            <div class="grid grid-cols-1 md:grid-cols-2 gap-4 mb-4">
                <div class="p-4 bg-slate-800/50 rounded-lg border border-slate-700">
                    <h4 class="text-white font-bold mb-1"><span class="en-inline">Information Security (InfoSec)</span></h4>
                    <p class="text-xs text-slate-300">المظلة الأكبر والأشمل: بتحمي المعلومات الحساسة سواء كانت <strong>رقمية (<span class="en-inline">Digital</span>) أو ورقية/فيزيائية (<span class="en-inline">Non-digital</span>)</strong> زي الأوراق، الخزائن، وغرف الملفات.</p>
                </div>
                <div class="p-4 bg-slate-800/50 rounded-lg border border-cyan-600/50">
                    <h4 class="text-cyan-300 font-bold mb-1"><span class="en-inline">Cybersecurity</span></h4>
                    <p class="text-xs text-slate-300">جزء متخصص من الـ <span class="en-inline">InfoSec</span> بيركز <strong>حصرياً على البيانات الإلكترونية والشبكات</strong> (<span class="en-inline">Electronic Data &amp; Networked Systems</span>) وحمايتها من السرقة أو التعطيل.</p>
                </div>
            </div>
            <div class="p-3 bg-slate-800/40 rounded border border-slate-700 text-xs text-slate-300">
                <strong>لماذا الـ <span class="en-inline">Cybersecurity</span> مهم؟ (8 ركائز):</strong> حماية البيانات السرية، استمرارية العمل (<span class="en-inline">Business Continuity</span>)، سمعة الشركة وثقة العملاء، منع الخسائر المالية، صد التهديدات (<span class="en-inline">APT / Ransomware</span>)، خصوصية البيانات (<span class="en-inline">PII</span>)، حماية الملكية الفكرية (<span class="en-inline">IP</span>)، والالتزام بالقوانين (<span class="en-inline">GDPR / HIPAA / PCI-DSS</span>).
            </div>
        </div>

        <!-- Section 3: Red vs Blue Team & Branches -->
        <div class="p-5 rounded-xl bg-slate-900/80 border border-slate-800">
            <h3 class="text-xl font-bold text-cyan-400 mb-3 flex items-center gap-2">
                <span>⚔️</span> 3. الفرق الدفاعية والهجومية (<span class="en-inline">Red Team vs. Blue Team</span>)
            </h3>
            <div class="grid grid-cols-1 md:grid-cols-2 gap-4 mb-3">
                <div class="p-4 bg-rose-950/30 rounded-lg border border-rose-800/50">
                    <h4 class="text-rose-400 font-bold mb-1"><span class="en-inline">Red Team (Offensive)</span></h4>
                    <p class="text-xs text-slate-300">فريق الهجوم الأخلاقي: بيحاكي المهاجمين عشان يكتشف الثغرات قبل المجرمين (<span class="en-inline">Penetration Testing, Ethical Hacking, Black-box Testing, Social Engineering</span>).</p>
                </div>
                <div class="p-4 bg-sky-950/30 rounded-lg border border-sky-800/50">
                    <h4 class="text-sky-400 font-bold mb-1"><span class="en-inline">Blue Team (Defensive)</span></h4>
                    <p class="text-xs text-slate-300">فريق الدفاع: بيحمي البنية التحتية ويراقب السجلات ويرد على الحوادث (<span class="en-inline">SOC Monitoring, Incident Response, Threat Hunting, Digital Forensics / DFIR</span>).</p>
                </div>
            </div>
            <p class="text-xs text-slate-400"><strong>أهم التخصصات:</strong> <span class="en-inline">Network Security, AppSec, Cloud Security, Endpoint (EDR), PenTesting, SOC Analyst, DFIR, Malware Analysis, GRC, Threat Intelligence (CTI)</span>.</p>
        </div>

        <!-- Section 4: CIA vs DAD -->
        <div class="p-5 rounded-xl bg-slate-900/80 border border-slate-800">
            <h3 class="text-xl font-bold text-cyan-400 mb-3 flex items-center gap-2">
                <span>🔺</span> 4. مثلث الحماية (<span class="en-inline">CIA Triad</span>) vs مثلث الهجوم (<span class="en-inline">DAD Triad</span>)
            </h3>
            <div class="grid grid-cols-1 md:grid-cols-2 gap-4 text-xs">
                <div class="p-4 bg-emerald-950/20 border border-emerald-800/50 rounded-lg">
                    <h4 class="text-emerald-400 font-bold mb-2"><span class="en-inline">CIA Triad</span> (أهداف المدافع)</h4>
                    <ul class="space-y-1.5 text-slate-300">
                        <li>• <strong class="text-white"><span class="en-inline">Confidentiality</span> (السرية):</strong> محدش يشوف البيانات غير المصرح له.</li>
                        <li>• <strong class="text-white"><span class="en-inline">Integrity</span> (سلامة البيانات):</strong> محدش يعدل أو يبوظ البيانات بدون إذن.</li>
                        <li>• <strong class="text-white"><span class="en-inline">Availability</span> (التوافر):</strong> النظام والبيانات شغالين ومتاحين وقت الحاجة (مثل وجود <span class="en-inline">Backup &amp; UPS</span>).</li>
                    </ul>
                </div>
                <div class="p-4 bg-rose-950/20 border border-rose-800/50 rounded-lg">
                    <h4 class="text-rose-400 font-bold mb-2"><span class="en-inline">DAD Triad</span> (أهداف المهاجم)</h4>
                    <ul class="space-y-1.5 text-slate-300">
                        <li>• <strong class="text-white"><span class="en-inline">Disclosure</span> (كشف):</strong> بيكسر الـ <span class="en-inline">Confidentiality</span> (تسريب أو تجسس).</li>
                        <li>• <strong class="text-white"><span class="en-inline">Alteration</span> (تعديل):</strong> بيكسر الـ <span class="en-inline">Integrity</span> (تلاعب في ملفات أو أرصدة).</li>
                        <li>• <strong class="text-white"><span class="en-inline">Denial / Destruction</span> (تعطيل/تدمير):</strong> بيكسر الـ <span class="en-inline">Availability</span> (زي <span class="en-inline">DDoS</span> أو <span class="en-inline">Ransomware</span>).</li>
                    </ul>
                </div>
            </div>
            <div class="mt-3 p-3 bg-slate-800/50 rounded border border-slate-700 text-xs text-slate-300">
                <span class="text-amber-300">أهداف إضافية (<span class="en-inline">Non-CIA</span>):</span>
                <span class="en-inline">Authenticity</span> (التأكد من هوية المرسل)، <span class="en-inline">Privacy</span> (حماية <span class="en-inline">PII</span>)، و <span class="en-inline">Non-repudiation</span> (عدم الإنكار — المرسل ميقدرش ينكر إنه بعت الرسالة).
            </div>
            <figure class="concept-fig mt-4 max-w-2xl mx-auto">
                <img src="assets/lec1/l1_cia_vs_dad.webp" alt="CIA Triad vs DAD Triad" loading="lazy" />
                <figcaption><span>🔺 مقارنة بصرية: مثلث المدافع (CIA) مقابل مثلث المهاجم (DAD)</span><span class="font-mono text-cyan-400">🔍 Zoom</span></figcaption>
            </figure>
        </div>

        <!-- Section 5: Chain & CVE/CWE/CVSS -->
        <div class="p-5 rounded-xl bg-slate-900/80 border border-slate-800">
            <h3 class="text-xl font-bold text-cyan-400 mb-3 flex items-center gap-2">
                <span>🏷️</span> 5. سلسلة الخطر و <span class="en-inline">CVE / CWE / CVSS / Zero-Day</span>
            </h3>
            <div class="p-3 bg-slate-800/60 rounded border border-slate-700 text-center mb-4 text-xs sm:text-sm">
                <span class="en-inline font-mono text-cyan-300 font-bold">Vulnerability (نقطة ضعف داخلية) ➔ Threat (خطر خارجي بيستغلها) ➔ Risk (احتمالية × حجم الخسارة)</span>
            </div>
            <div class="grid grid-cols-1 md:grid-cols-3 gap-3 text-xs text-slate-300 mb-3">
                <div class="p-3 bg-slate-800/50 rounded border border-slate-700">
                    <strong class="text-cyan-300 block mb-1"><span class="en-inline">CVE</span> (رقم البطاقة)</strong>
                    قاموس بتديره <span class="en-inline">MITRE + CNAs</span> بيعطي رقم فريد لكل ثغرة معروفة بصيغة <span class="en-inline">CVE-YYYY-NNNNN</span> (بيجاوب: <em>أنهي ثغرة؟</em>).
                </div>
                <div class="p-3 bg-slate-800/50 rounded border border-slate-700">
                    <strong class="text-cyan-300 block mb-1"><span class="en-inline">CWE</span> (السبب الجذري)</strong>
                    تصنيف لأخطاء الكود والتصميم بتديره <span class="en-inline">MITRE</span> مثل <span class="en-inline">CWE-79 (XSS)</span> (بيجاوب: <em>حصلت ليه؟</em>).
                </div>
                <div class="p-3 bg-slate-800/50 rounded border border-slate-700">
                    <strong class="text-cyan-300 block mb-1"><span class="en-inline">CVSS</span> (درجة الخطورة)</strong>
                    تقييم رقمي من <strong>0 إلى 10</strong> بتديره <span class="en-inline">FIRST</span>:
                    <span class="en-inline block mt-1 text-[11px] text-amber-300">0.1–3.9 Low | 4–6.9 Med | 7–8.9 High | 9–10 Crit</span>
                </div>
            </div>
            <p class="text-xs text-slate-400">
                • <strong><span class="en-inline">Zero-Day Exploit</span>:</strong> استغلال ثغرة قبل ما الشركة المصنعة تعرفها أو تنزل لها <span class="en-inline">Patch</span>.<br/>
                • <strong>أقسام الويب:</strong> <span class="en-inline">Surface Web (~4%)</span>، <span class="en-inline">Deep Web (~96% غير مفهرس)</span>، والـ <span class="en-inline">Dark Web (&lt;1% من Deep Web</span> وبيحتاج <span class="en-inline">Tor</span>). قاعدة <span class="en-inline">Exploit-DB</span> تديرها <span class="en-inline">Offensive Security</span>.
            </p>
            <div class="grid grid-cols-1 md:grid-cols-3 gap-3 mt-4">
                <figure class="concept-fig">
                    <img src="assets/lec1/l1_cve_cwe_cvss.webp" alt="CVE vs CWE vs CVSS" loading="lazy" />
                    <figcaption><span>🏷️ الفرق بين CVE و CWE و CVSS</span><span class="font-mono text-cyan-400">🔍 Zoom</span></figcaption>
                </figure>
                <figure class="concept-fig">
                    <img src="assets/lec1/l1_deep_dark_web.webp" alt="Surface Web vs Deep Web vs Dark Web" loading="lazy" />
                    <figcaption><span>🕸️ طبقات الويب (Surface / Deep / Dark Web)</span><span class="font-mono text-cyan-400">🔍 Zoom</span></figcaption>
                </figure>
                <figure class="concept-fig">
                    <img src="assets/lec1/l1_threats.webp" alt="Threat Categories Taxonomy" loading="lazy" />
                    <figcaption><span>⚠️ تصنيف التهديدات (Natural vs Human)</span><span class="font-mono text-cyan-400">🔍 Zoom</span></figcaption>
                </figure>
            </div>
        </div>

        <!-- Section 6: Controls & 5 Risk Dimensions -->
        <div class="p-5 rounded-xl bg-slate-900/80 border border-slate-800">
            <h3 class="text-xl font-bold text-cyan-400 mb-3 flex items-center gap-2">
                <span>⚙️</span> 6. الضوابط الأمنية (<span class="en-inline">Security Controls</span>) وأبعاد الخطر
            </h3>
            <div class="grid grid-cols-1 md:grid-cols-2 gap-4 text-xs text-slate-300 mb-3">
                <div class="p-3 bg-slate-800/40 rounded border border-slate-700">
                    <strong class="text-white block mb-1.5">تصنيف الضوابط حسب طريقة التنفيذ (<span class="en-inline">Category</span>):</strong>
                    <ul class="space-y-1">
                        <li>• <strong class="text-cyan-300"><span class="en-inline">Managerial / Administrative</span>:</strong> السياسات والتوعية (<span class="en-inline">Policies, Training, IR Plans</span>).</li>
                        <li>• <strong class="text-cyan-300"><span class="en-inline">Technical / Logical</span>:</strong> برمجيات وأجهزة أوتوماتيك (<span class="en-inline">Firewall, IDS/IPS, Antivirus, Encryption</span>).</li>
                        <li>• <strong class="text-cyan-300"><span class="en-inline">Operational</span>:</strong> إجراءات يومية بينفذها البشر (<span class="en-inline">Log monitoring, Manual patching</span>).</li>
                        <li>• <strong class="text-cyan-300"><span class="en-inline">Physical</span>:</strong> حماية المباني (<span class="en-inline">Locks, Guards, CCTV, Fences</span>).</li>
                    </ul>
                </div>
                <div class="p-3 bg-slate-800/40 rounded border border-slate-700">
                    <strong class="text-white block mb-1.5">تصنيف الضوابط حسب الوظيفة (<span class="en-inline">Functional Type</span>):</strong>
                    <ul class="space-y-1">
                        <li>• <strong class="text-emerald-300"><span class="en-inline">Preventive</span>:</strong> يمنع قبل ما يحصل (<span class="en-inline">Firewall, Encryption, Locks</span>).</li>
                        <li>• <strong class="text-amber-300"><span class="en-inline">Detective</span>:</strong> يكتشف أثناء/بعد الحدث (<span class="en-inline">IDS, Log monitoring, CCTV</span>).</li>
                        <li>• <strong class="text-sky-300"><span class="en-inline">Corrective</span>:</strong> يصلح الضرر ويرجع الشغل (<span class="en-inline">Backups, Disaster Recovery</span>).</li>
                        <li>• <strong class="text-purple-300"><span class="en-inline">Deterrent</span>:</strong> يخوّف المهاجم نفسياً (<span class="en-inline">Warning signs, Guards</span>).</li>
                        <li>• <strong class="text-rose-300"><span class="en-inline">Compensating</span>:</strong> بديل مؤقت لو الحل الأساسي مش متاح (مثلاً باسورد قوي لنظام قديم مفيهوش <span class="en-inline">MFA</span>).</li>
                    </ul>
                </div>
            </div>
            <p class="text-xs text-slate-400">
                <strong>الأبعاد الـ 5 للخطر (<span class="en-inline">5 Risk Dimensions</span>):</strong> <span class="en-inline">Financial</span> (فلوس), <span class="en-inline">Operational</span> (توقف شغل), <span class="en-inline">Compliance</span> (غرامات <span class="en-inline">GDPR</span>), <span class="en-inline">Reputational</span> (سمعة), <span class="en-inline">Strategic</span> (سرقة <span class="en-inline">IP</span>).
            </p>
            <div class="grid grid-cols-1 md:grid-cols-2 gap-3 mt-4">
                <figure class="concept-fig">
                    <img src="assets/lec1/l1_controls_cat.webp" alt="Security Controls by Category" loading="lazy" />
                    <figcaption><span>⚙️ تصنيف الضوابط الأمنية حسب النوع</span><span class="font-mono text-cyan-400">🔍 Zoom</span></figcaption>
                </figure>
                <figure class="concept-fig">
                    <img src="assets/lec1/l1_controls_func.webp" alt="Security Controls by Function" loading="lazy" />
                    <figcaption><span>🛡️ تصنيف الضوابط الأمنية حسب الوظيفة</span><span class="font-mono text-cyan-400">🔍 Zoom</span></figcaption>
                </figure>
            </div>
        </div>
    </div>
    """,
    "memory_aids": [
        {"title": "CIA vs. DAD", "content": "المدافع بيحمي CIA (Confidentiality, Integrity, Availability) — المهاجم عايز يكسرها بـ DAD (Disclosure, Alteration, Denial/Destruction)."},
        {"title": "InfoSec vs. CyberSec", "content": "InfoSec = كل أشكال المعلومات (ديجيتال + ورق مطبوع). CyberSec = البيانات والشبكات الإلكترونية فقط."},
        {"title": "Vulnerability → Threat → Risk", "content": "Vulnerability = الباب مفتوح (نقطة ضعف). Threat = الحرامي (التهديد). Risk = احتمال دخول الحرامي وحجم السرقة."},
        {"title": "CVE vs CWE vs CVSS", "content": "CVE = البطاقة (أنهي ثغرة؟). CWE = سبب المرض (ليه حصلت؟). CVSS = الترمومتر من 0 لـ 10 (خطورتها قد إيه؟)."},
        {"title": "4 Control Categories", "content": "Technical = أجهزة/كود (Firewall). Operational = بشر بيراقبوا يومياً (Log monitoring). Managerial = ورق وسياسات (Policies). Physical = حراسة وأقفال."},
        {"title": "Preventive vs Detective vs Corrective", "content": "Preventive = يمنع قبل (قفل). Detective = يكشف وقت/بعد (كاميرا/IDS). Corrective = يرجع الوضع (Backup)."},
        {"title": "Red Team vs Blue Team", "content": "Red = الهجوم الأخلاقي (Pentest). Blue = الدفاع والمراقبة (SOC, DFIR)."},
        {"title": "Compensating Control", "content": "خطة بديلة: لما السيستم القديم ما يدعمش MFA، تعوضه بـ Strong Password + IP Whitelisting."}
    ],
    "memory_drills_html": """
    <div class="p-5 rounded-2xl bg-slate-900/90 border border-cyan-500/30 space-y-4 ar-block">
        <h3 class="text-lg font-bold text-cyan-300 flex items-center gap-2">
            <span>🧠</span> إزاي تحفظ المحاضرة دي بسهولة؟ (<span class="en-inline">Memory Hacks &amp; Drills</span>)
        </h3>
        <div class="grid grid-cols-1 md:grid-cols-2 gap-4 text-xs sm:text-sm text-slate-300">
            <div class="p-4 rounded-xl bg-slate-950/80 border border-slate-800 space-y-2">
                <strong class="text-amber-300 block">1. شفرة التفرقة بين الـ Controls (سؤال امتحان مضمون!):</strong>
                <p>اسأل نفسك: <strong>مين اللي شغال؟</strong></p>
                <ul class="list-disc list-inside space-y-1">
                    <li>لو برنامج/هاردوير شغال لوحده (<span class="en-inline">Firewall, Encryption, AV</span>) ➔ <strong class="text-cyan-300 en-inline">Technical</strong>.</li>
                    <li>لو بني آدم بيعمل روتين يومي (<span class="en-inline">Log monitoring, Patching</span>) ➔ <strong class="text-emerald-300 en-inline">Operational</strong>.</li>
                    <li>لو قرار إداري أو تدريب (<span class="en-inline">Policy, Awareness</span>) ➔ <strong class="text-purple-300 en-inline">Managerial</strong>.</li>
                </ul>
            </div>
            <div class="p-4 rounded-xl bg-slate-950/80 border border-slate-800 space-y-2">
                <strong class="text-emerald-300 block">2. خطوات عملية في 3 دقايق لتثبيت المحاضرة:</strong>
                <ul class="space-y-1.5">
                    <li>✅ ارسم قدامك جدول من عمودين: <span class="en-inline">CIA</span> وقدامه <span class="en-inline">DAD</span> ووصل كل حرف بعكسه (<span class="en-inline">C↔D, I↔A, A↔D</span>).</li>
                    <li>✅ افتكر جملة واحدة لـ <span class="en-inline">CVE / CWE / CVSS</span>: "رقمها - سببها - درجتها".</li>
                    <li>✅ حل أسئلة الـ Quiz بتاعت المحاضرة في تاب <span class="en-inline">Quiz</span> وشوف كل غلطة اتسببت فيها كلمة إيه.</li>
                </ul>
            </div>
        </div>
    </div>
    """,
    "mcqs": [
        {
            "id": 1,
            "q": "According to the FBI / USA Facts data presented in Lecture 1, by what percentage did net financial losses from reported cyberattack complaints increase from 2023 to 2024?",
            "options": ["15%", "25%", "33%", "50%"],
            "ans": "C",
            "explanation": "خسائر 2024 وصلت لـ $16.6B مقارنة بـ $12.5B في 2023، وده بيمثل زيادة بنسبة <strong class='en-inline'>33%</strong>."
        },
        {
            "id": 2,
            "q": "Which cybercrime category accounted for the HIGHEST total financial loss ($6.6 billion) in 2024 according to FBI statistics?",
            "options": ["Phishing", "Investment scams", "Extortion", "Business Email Compromise (BEC)"],
            "ans": "B",
            "explanation": "رغم إن الـ <span class='en-inline'>Phishing</span> كان الأكثر انتشاراً (أعلى عدد ضحايا)، إلا إن <strong class='en-inline'>Investment scams</strong> سببت أعلى خسائر مالية بقيمة $6.6B."
        },
        {
            "id": 3,
            "q": "How does Information Security (InfoSec) differ fundamentally from Cybersecurity?",
            "options": [
                "InfoSec protects only electronic systems, whereas Cybersecurity covers physical paper files.",
                "InfoSec covers sensitive data in both digital and non-digital formats, while Cybersecurity focuses exclusively on electronic data and networked technology.",
                "Cybersecurity is governed by laws, whereas InfoSec has no regulatory compliance.",
                "There is no difference; they are exact technical synonyms."
            ],
            "ans": "B",
            "explanation": "الـ <span class='en-inline'>InfoSec</span> بتحمي المعلومات في أي شكل (ورقي أو رقمي)، أما <span class='en-inline'>Cybersecurity</span> فتركز حصرياً على البيانات الإلكترونية والشبكات."
        },
        {
            "id": 4,
            "q": "What were the primary cybercrime complaints and financial loss numbers for Business Email Compromise (BEC) in 2024?",
            "options": [
                "86.4K complaints and $143.2M losses",
                "21.4K complaints and $2.8B losses",
                "47.9K complaints and $6.6B losses",
                "3.2K complaints and $364.9M losses"
            ],
            "ans": "B",
            "explanation": "حسب إحصائيات المحاضرة: <span class='en-inline'>BEC</span> سجل <span class='en-inline'>21.4K</span> شكوى بخسائر وصلت لـ <span class='en-inline'>$2.8B</span>."
        },
        {
            "id": 5,
            "q": "In the DAD triad (representing attacker objectives), which threat corresponds directly to violating Integrity?",
            "options": ["Disclosure", "Alteration", "Denial", "Destruction"],
            "ans": "B",
            "explanation": "في <span class='en-inline'>DAD Triad</span>: الـ <span class='en-inline'>Disclosure</span> بيكسر السرية (<span class='en-inline'>C</span>)، والـ <strong class='en-inline'>Alteration</strong> بيكسر السلامة (<span class='en-inline'>Integrity</span>)، والـ <span class='en-inline'>Denial/Destruction</span> بيكسر التوافر (<span class='en-inline'>A</span>)."
        },
        {
            "id": 6,
            "q": "Which cybersecurity objective guarantees that a sender or entity cannot deny having executed a digital transaction or action?",
            "options": ["Authenticity", "Non-repudiation", "Integrity", "Privacy"],
            "ans": "B",
            "explanation": "<span class='en-inline'>Non-repudiation</span> (عدم الإنكار) يضمن إن المرسل ميقدرش ينكر إنه بعت الرسالة أو نفذ العملية."
        },
        {
            "id": 7,
            "q": "Which of the following is classified as a 'Virtual Asset'?",
            "options": ["Data center generator", "IoT environmental sensor", "Proprietary database schema", "Network edge router"],
            "ans": "C",
            "explanation": "قواعد البيانات والبرمجيات والملكية الفكرية تعتبر <span class='en-inline'>Virtual Assets</span>، بينما الراوتر والسنسور والمولد أصول مادية (<span class='en-inline'>Physical Assets</span>)."
        },
        {
            "id": 8,
            "q": "What is the correct logical progression of the Cybercrime Chain?",
            "options": [
                "Threat ➔ Vulnerability ➔ Risk",
                "Risk ➔ Threat ➔ Vulnerability",
                "Vulnerability ➔ Threat ➔ Risk",
                "Exploit ➔ Risk ➔ Vulnerability"
            ],
            "ans": "C",
            "explanation": "الترتيب المنطقي: تبدأ بوجود ثغرة (<span class='en-inline'>Vulnerability</span>) ➔ يجي تهديد يستغلها (<span class='en-inline'>Threat</span>) ➔ فينتج خطر وخسارة محتملة (<span class='en-inline'>Risk</span>)."
        },
        {
            "id": 9,
            "q": "Who manages the Common Vulnerabilities and Exposures (CVE) dictionary, and what is its standard identification format?",
            "options": [
                "FIRST; format is CVSS-NNNNN",
                "MITRE Corporation in collaboration with CNAs; format is CVE-YYYY-NNNNN",
                "Offensive Security; format is CWE-NNNNN",
                "NIST; format is CSF-YYYY-ID"
            ],
            "ans": "B",
            "explanation": "قاموس <span class='en-inline'>CVE</span> بتديره مؤسسة <span class='en-inline'>MITRE</span> مع <span class='en-inline'>CNAs</span> بالصيغة القياسية <span class='en-inline'>CVE-YYYY-NNNNN</span>."
        },
        {
            "id": 10,
            "q": "What is the primary role of Common Weakness Enumeration (CWE)?",
            "options": [
                "Assigning a 0–10 numerical severity rating to an exploit.",
                "Listing specific commercial software patches released by Microsoft.",
                "Serving as a taxonomy of common software coding and design flaws to identify root causes (the 'why').",
                "Providing a catalog of proof-of-concept exploits for ethical hackers."
            ],
            "ans": "C",
            "explanation": "الـ <span class='en-inline'>CWE</span> بتصنف الأخطاء البرمجية والتصميمية الشائعة (السبب الجذري / <span class='en-inline'>the 'why'</span>) زي <span class='en-inline'>CWE-79 (XSS)</span>."
        },
        {
            "id": 11,
            "q": "A CVSS v4.0 vulnerability score of 8.2 falls under which qualitative severity rating?",
            "options": ["Low", "Medium", "High", "Critical"],
            "ans": "C",
            "explanation": "مقياس <span class='en-inline'>CVSS</span>: من 0.1–3.9 (<span class='en-inline'>Low</span>)، من 4–6.9 (<span class='en-inline'>Medium</span>)، من 7–8.9 (<strong class='en-inline'>High</strong>)، من 9–10 (<span class='en-inline'>Critical</span>)."
        },
        {
            "id": 12,
            "q": "What defines a 'Zero-day' exploit?",
            "options": [
                "An attack that takes zero seconds to complete over the network.",
                "An exploit taking advantage of a vulnerability before the vendor is aware of it or before a patch is available.",
                "A vulnerability that has been assigned a CVSS score of 0.0.",
                "An exploit published on Exploit-DB on the first day of every month."
            ],
            "ans": "B",
            "explanation": "<span class='en-inline'>Zero-day</span> معناه إن المهاجم بيستغل ثغرة قبل ما الشركة المصنعة تعرفها أو تنزل لها <span class='en-inline'>Patch</span> (أمامهم صفر يوم للاستعداد)."
        },
        {
            "id": 13,
            "q": "What percentage of the Deep Web is estimated to be composed of the Dark Web?",
            "options": ["About 50%", "Over 90%", "Less than 1%", "Roughly 25%"],
            "ans": "C",
            "explanation": "الـ <span class='en-inline'>Deep Web</span> بيمثل ~96% من الويب، والـ <span class='en-inline'>Dark Web</span> (اللي بيحتاج <span class='en-inline'>Tor</span>) أقل من <strong>1%</strong> من الـ <span class='en-inline'>Deep Web</span>."
        },
        {
            "id": 14,
            "q": "Which organization maintains 'The Exploit Database' (Exploit-DB) for public security research?",
            "options": ["MITRE Corporation", "FIRST", "Offensive Security", "Cisco Systems"],
            "ans": "C",
            "explanation": "منصة <span class='en-inline'>Exploit-DB</span> بتديرها شركة <span class='en-inline'>Offensive Security</span> لنشر الـ <span class='en-inline'>Proof-of-Concept</span> لأغراض البحث."
        },
        {
            "id": 15,
            "q": "Under human threat categories, what is an accidental system misconfiguration made by an authorized IT employee classified as?",
            "options": ["Malicious - Directed", "Malicious - Random", "Benign - Human Error", "Natural Threat"],
            "ans": "C",
            "explanation": "طالما الخطأ غير مقصود ومن موظف مصرح له، بيتصنف كـ <span class='en-inline'>Benign - Human Error</span> (نية حسنة لكن خطأ بشري)."
        },
        {
            "id": 16,
            "q": "A company suffers a major breach resulting in a $20M fine under GDPR regulations. Which dimension of cyber risk does this represent?",
            "options": ["Operational Risk", "Compliance Risk", "Strategic Risk", "Reputational Risk"],
            "ans": "B",
            "explanation": "الغرامات القانونية ومخالفة القوانين مثل <span class='en-inline'>GDPR / HIPAA</span> تقع تحت <strong class='en-inline'>Compliance Risk</strong>."
        },
        {
            "id": 17,
            "q": "Which cybersecurity role is specifically responsible for 24/7 security monitoring, alert triage, and SIEM correlation?",
            "options": ["Ethical Hacker", "SOC Analyst", "Cloud Security Engineer", "Risk & Compliance Analyst"],
            "ans": "B",
            "explanation": "<span class='en-inline'>SOC Analyst</span> مسؤول عن المراقبة المستمرة 24/7 وتحليل التنبيهات عبر <span class='en-inline'>SIEM</span>."
        },
        {
            "id": 18,
            "q": "A security awareness training workshop for new hires is an example of which security control CATEGORY?",
            "options": ["Technical control", "Physical control", "Operational control", "Managerial / Administrative control"],
            "ans": "D",
            "explanation": "التدريب، التوعية، والسياسات (<span class='en-inline'>Policies &amp; Awareness Training</span>) بتصنف كـ <strong class='en-inline'>Managerial / Administrative controls</strong>."
        },
        {
            "id": 19,
            "q": "Which specific functional type of security control is intended to mitigate damage and restore systems following a cyberattack?",
            "options": ["Preventive control", "Deterrent control", "Corrective control", "Compensating control"],
            "ans": "C",
            "explanation": "<span class='en-inline'>Corrective control</span> هدفه تقليل الضرر واستعادة النظام بعد الهجوم (زي الـ <span class='en-inline'>Backups</span> وخطط الـ <span class='en-inline'>Incident Response</span>)."
        },
        {
            "id": 20,
            "q": "An organization relies on an old legacy server that cannot support Multi-Factor Authentication (MFA). The security team enforces a stricter password policy and IP whitelisting instead. What type of control is this?",
            "options": ["Compensating control", "Detective control", "Deterrent control", "Directive control"],
            "ans": "A",
            "explanation": "<span class='en-inline'>Compensating control</span> هو ضابط تعويضي/بديل بنستخدمه لما يكون الضابط الأساسي (<span class='en-inline'>MFA</span>) غير ممكن تقنياً."
        }
    ]
}
