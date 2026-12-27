# -*- coding: utf-8 -*-

LEC9_DATA = {
    "id": "lec9",
    "number": 9,
    "short_label": "NetSec I",
    "title": "Network Security I (OSI, On-Path, DNS & DDoS)",
    "instructor": "Dr. Alshaimaa Abo-alian",
    "faculty": "Faculty of Computer & Information Sciences, Ain Shams University",
    "badge": "L9: OSI Attacks, MITM, DNS & DDoS",
    "summary_html": """
    <div class="space-y-6 ar-block">
        <!-- Exam Hotspots Banner -->
        <div class="p-5 rounded-xl bg-gradient-to-l from-amber-950/60 via-slate-900 to-slate-900 border border-amber-500/50">
            <h3 class="text-lg font-bold text-amber-300 mb-2 flex items-center gap-2">
                <span>🎯</span> توقعات الامتحان ونقاط التركيز (<span class="en-inline">Exam Hotspots — L9</span>)
            </h3>
            <ul class="list-disc list-inside space-y-1.5 text-xs sm:text-sm text-slate-200">
                <li><strong>ربط الهجمات بطبقات الـ <span class="en-inline">OSI Model</span> (سؤال كلاسيكي!):</strong> L2 (<span class="en-inline">ARP Poisoning, MAC Flooding/Cloning, Evil Twin</span>) · L3 (<span class="en-inline">ICMP Flood, Smurf, Ping of Death</span>) · L4 (<span class="en-inline">SYN Flood, UDP Flood</span>) · L5 (<span class="en-inline">Session Hijacking/Replay</span>) · L6 (<span class="en-inline">SSL Stripping</span>) · L7 (<span class="en-inline">HTTP Flood, Slowloris, RUDY, DNS Amplification, MITB</span>).</li>
                <li><strong>أنواع الـ <span class="en-inline">DDoS</span> الـ 3 (جاءت في سؤال سلايد L10):</strong> <span class="en-inline">Volumetric</span> (استهلاك الباندويث: UDP/ICMP/DNS Amp) vs <span class="en-inline">Protocol</span> (استنزاف جداول الاتصال: SYN Flood) vs <span class="en-inline">Application L7</span> (استهلاك موارد السيرفر: HTTP Flood/Slowloris/R.U.D.Y.).</li>
                <li><strong>الفرق بين <span class="en-inline">MITM</span> و <span class="en-inline">MITB</span> و <span class="en-inline">SSL Stripping</span>:</strong> <span class="en-inline">SSL Stripping</span> بينزل الاتصال من HTTPS لـ HTTP (والحل: <strong class="text-emerald-300 en-inline">HSTS</strong>)، بينما <span class="en-inline">MITB</span> عبارة عن Trojan جوه المتصفح بيعدل المعاملة قبل التشفير.</li>
                <li><strong><span class="en-inline">DNS Hijacking</span> vs <span class="en-inline">DNS Poisoning</span>:</strong> الأول بيغير إعدادات/تسجيل الـ DNS، التاني بيسمم الكاش (<span class="en-inline">Resolver Cache</span>) — وحله <strong class="text-emerald-300 en-inline">DNSSEC</strong>.</li>
            </ul>
        </div>

        <!-- Section 1: OSI Model -->
        <div class="p-5 rounded-xl bg-slate-900/80 border border-slate-800">
            <h3 class="text-xl font-bold text-cyan-400 mb-3 flex items-center gap-2">
                <span>🌐</span> 1. طبقات الـ <span class="en-inline">OSI Model</span> (7 طبقات) وأهم الهجمات
            </h3>
            <div class="grid grid-cols-1 md:grid-cols-2 gap-4 text-xs text-slate-300 mb-3">
                <div class="p-3 bg-blue-950/20 border border-blue-800/40 rounded">
                    <strong class="text-blue-300 block mb-1"><span class="en-inline">Host Layers (Layers 4–7)</span></strong>
                    تضرب <span class="en-inline">Confidentiality &amp; Integrity</span> مباشرة:<br/>
                    • <strong>L7 <span class="en-inline">Application</span>:</strong> <span class="en-inline">HTTP Flood, Slowloris, RUDY, DNS Poisoning/Amp, MITB</span>.<br/>
                    • <strong>L6 <span class="en-inline">Presentation</span>:</strong> التشفير والترجمة ➔ <span class="en-inline">SSL Stripping</span>.<br/>
                    • <strong>L5 <span class="en-inline">Session</span>:</strong> إدارة الجلسات ➔ <span class="en-inline">Session Hijacking / Replay</span>.<br/>
                    • <strong>L4 <span class="en-inline">Transport</span>:</strong> TCP/UDP ➔ <span class="en-inline">SYN Flood, UDP Flood</span>.
                </div>
                <div class="p-3 bg-purple-950/20 border border-purple-800/40 rounded">
                    <strong class="text-purple-300 block mb-1"><span class="en-inline">Media Layers (Layers 1–3)</span></strong>
                    تسمح بالاعتراض أو التوجيه أو تعطيل الاتصال:<br/>
                    • <strong>L3 <span class="en-inline">Network</span>:</strong> الـ IP والتوجيه ➔ <span class="en-inline">ICMP Flood, Ping of Death, Smurf</span>.<br/>
                    • <strong>L2 <span class="en-inline">Data Link</span>:</strong> الـ Frames والـ MAC ➔ <span class="en-inline">ARP Poisoning, MAC Flooding/Cloning, Evil Twin, Deauth</span>.<br/>
                    • <strong>L1 <span class="en-inline">Physical</span>:</strong> الإشارات والكابلات ➔ <span class="en-inline">RF Jamming</span>.
                </div>
            </div>
            <div class="grid grid-cols-1 md:grid-cols-2 gap-3 mt-4">
                <figure class="concept-fig">
                    <img src="assets/lec9/l9_osi.webp" alt="OSI 7 Layers Model" loading="lazy" />
                    <figcaption><span>🌐 طبقات نموذج OSI الـ 7 (Host vs Media Layers)</span><span class="font-mono text-cyan-400">🔍 Zoom</span></figcaption>
                </figure>
                <figure class="concept-fig">
                    <img src="assets/lec9/l9_encap.webp" alt="Encapsulation and Decapsulation" loading="lazy" />
                    <figcaption><span>📦 التغليف وفك التغليف (Encapsulation &amp; Decapsulation)</span><span class="font-mono text-cyan-400">🔍 Zoom</span></figcaption>
                </figure>
            </div>
        </div>

        <!-- Section 2: On-Path Attacks & ARP Poisoning -->
        <div class="p-5 rounded-xl bg-slate-900/80 border border-slate-800">
            <h3 class="text-xl font-bold text-cyan-400 mb-3 flex items-center gap-2">
                <span>🕵️</span> 2. هجمات <span class="en-inline">On-Path Attacks</span> و <span class="en-inline">ARP Poisoning</span>
            </h3>
            <div class="grid grid-cols-1 md:grid-cols-2 gap-3 text-xs text-slate-300">
                <div class="p-3 bg-slate-800/50 rounded border border-slate-700">
                    <strong class="text-cyan-300 block"><span class="en-inline">Man-in-the-Middle (MITM) &amp; ARP Poisoning</span></strong>
                    المهاجم بيقف في النص بين الطرفين ويتنصت أو يعدل البيانات (عن طريق <span class="en-inline">ARP Poisoning, DNS Spoofing, Fake Wi-Fi</span>). بروتوكول <strong class="en-inline">ARP</strong> (اللي بيحول IP لـ MAC) مفيهوش مصادقة، فالمهاجم يبعت ردود ARP مزيفة يربط فيها IP الراوتر بـ MAC جهازه!
                </div>
                <div class="p-3 bg-slate-800/50 rounded border border-slate-700">
                    <strong class="text-amber-300 block"><span class="en-inline">SSL Stripping (L6) &amp; HSTS</span></strong>
                    هجوم MITM بيجبر الضحية تنزل من اتصال مشفر <span class="en-inline">HTTPS</span> لاتصال مكشوف <span class="en-inline">HTTP</span>. الدفاع: <strong class="text-emerald-300 en-inline">HSTS (HTTP Strict Transport Security)</strong> اللي بيجبر المتصفح يتصل بـ HTTPS فقط.
                </div>
                <div class="p-3 bg-slate-800/50 rounded border border-slate-700">
                    <strong class="text-purple-300 block"><span class="en-inline">Session Replay (L5)</span></strong>
                    سرقة الـ <span class="en-inline">Session ID</span> (مثل Cookie أو Token) وانتحال شخصية المستخدم بدون باسورد. الدفاع: <span class="en-inline">Session ID ≥ 128-bit</span> ومهوش بـ <span class="en-inline">SHA-256</span> ومربوط بوقت وبـ IP/بيانات المستخدم مع طلب إعادة مصادقة للعمليات الحساسة.
                </div>
                <div class="p-3 bg-slate-800/50 rounded border border-slate-700">
                    <strong class="text-rose-300 block"><span class="en-inline">Man-in-the-Browser (MITB — L7)</span></strong>
                    <span class="en-inline">Trojan</span> أو إضافة خبيثة جوه المتصفح بتراقب بصمت لحد ما تفتح موقع البنك، وتعدل رقم الحساب والمبلغ <strong>قبل التشفير والإرسال</strong> وتغير رد السيرفر لإخفاء الجريمة!
                </div>
            </div>
            <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3 mt-4">
                <figure class="concept-fig">
                    <img src="assets/lec9/l9_mitm.webp" alt="Man in the Middle Attack" loading="lazy" />
                    <figcaption><span>🕵️ Man-in-the-Middle (MITM)</span><span class="font-mono text-cyan-400">🔍</span></figcaption>
                </figure>
                <figure class="concept-fig">
                    <img src="assets/lec9/l9_ssl_strip.webp" alt="SSL Stripping Downgrade" loading="lazy" />
                    <figcaption><span>🔓 SSL Stripping (HTTPS → HTTP)</span><span class="font-mono text-cyan-400">🔍</span></figcaption>
                </figure>
                <figure class="concept-fig">
                    <img src="assets/lec9/l9_mitb.webp" alt="Man in the Browser Attack" loading="lazy" />
                    <figcaption><span>🌐 Man-in-the-Browser (MITB)</span><span class="font-mono text-cyan-400">🔍</span></figcaption>
                </figure>
                <figure class="concept-fig">
                    <img src="assets/lec9/l9_arp.webp" alt="ARP Poisoning Flow" loading="lazy" />
                    <figcaption><span>🔀 ARP Poisoning (L2 Spoofing)</span><span class="font-mono text-cyan-400">🔍</span></figcaption>
                </figure>
            </div>
        </div>

        <!-- Section 3: DNS Attacks -->
        <div class="p-5 rounded-xl bg-slate-900/80 border border-slate-800">
            <h3 class="text-xl font-bold text-cyan-400 mb-3 flex items-center gap-2">
                <span>📖</span> 3. هجمات الـ <span class="en-inline">DNS</span> (تسميم دليل الهاتف)
            </h3>
            <p class="text-xs text-slate-300 mb-3">الـ <span class="en-inline">DNS</span> (بورت 53 UDP) غير مشفر ولا موثق بطبيعته. أهدافه: <span class="en-inline">URL Redirection</span> أو تخريب سمعة الدومين (<span class="en-inline">Domain Reputation Attack</span>).</p>
            <div class="grid grid-cols-1 md:grid-cols-2 gap-3 text-xs text-slate-300">
                <div class="p-3 bg-slate-800/50 rounded border border-slate-700">
                    <strong class="text-cyan-300 block"><span class="en-inline">DNS Hijacking</span></strong>
                    السيطرة على إعدادات الـ DNS (في الجهاز/الراوتر) أو اختراق حساب الـ <span class="en-inline">Registrar</span> لتغيير الـ Name Servers. الوقاية: <span class="en-inline">MFA</span> عند الـ Registrar وإخفاء بيانات <span class="en-inline">WHOIS</span>.
                </div>
                <div class="p-3 bg-slate-800/50 rounded border border-slate-700">
                    <strong class="text-rose-300 block"><span class="en-inline">DNS Cache Poisoning</span></strong>
                    حقن إجابات مزيفة في كاش خادم الـ DNS أو تعديل ملف الـ <span class="en-inline">hosts</span>. الوقاية: <strong class="text-emerald-300 en-inline">DNSSEC</strong> (توقيع رقمي) + جعل ملف <span class="en-inline">hosts</span> للقراءة فقط.
                </div>
            </div>
            <figure class="concept-fig mt-4 max-w-2xl mx-auto">
                <img src="assets/lec9/l9_dns_attacks.webp" alt="DNS Hijacking vs Poisoning" loading="lazy" />
                <figcaption><span>📖 توضيح هجمات الـ DNS (URL Redirection &amp; Cache Poisoning)</span><span class="font-mono text-cyan-400">🔍 Zoom</span></figcaption>
            </figure>
        </div>

        <!-- Section 4: DoS & DDoS -->
        <div class="p-5 rounded-xl bg-slate-900/80 border border-slate-800">
            <h3 class="text-xl font-bold text-cyan-400 mb-3 flex items-center gap-2">
                <span>🌊</span> 4. هجمات حجب الخدمة (<span class="en-inline">DoS &amp; DDoS</span>) — 3 فئات
            </h3>
            <div class="grid grid-cols-1 md:grid-cols-3 gap-3 text-xs text-slate-300">
                <div class="p-3 bg-blue-950/20 border border-blue-800/40 rounded space-y-1">
                    <strong class="text-blue-300 block">1. <span class="en-inline">Volumetric Attacks</span></strong>
                    الهدف: استهلاك الـ <strong class="en-inline">Bandwidth</strong> بكمية ترافيك ضخمة:<br/>
                    • <span class="en-inline">UDP Flood</span> (بورتات عشوائية).<br/>
                    • <span class="en-inline">ICMP (Ping) Flood</span>.<br/>
                    • <span class="en-inline">DNS Amplification (Reflection)</span>: طلب صغير بـ IP الضحية لـ Open DNS يطلع رد ضخم يغرق الضحية.
                </div>
                <div class="p-3 bg-amber-950/20 border border-amber-800/40 rounded space-y-1">
                    <strong class="text-amber-300 block">2. <span class="en-inline">Protocol Attacks</span></strong>
                    الهدف: استنزاف جداول الاتصال (<span class="en-inline">SYN Backlog</span>) وموارد الأجهزة:<br/>
                    • <span class="en-inline">SYN Flood</span>: فتح اتصالات <span class="en-inline">Half-open</span> بدون إكمال الـ Handshake.<br/>
                    • <span class="en-inline">Ping of Death</span>: باكت ICMP أكبر من الحجم المسموح.<br/>
                    • <span class="en-inline">Smurf Attack</span>: Ping بـ IP الضحية على عنوان الـ Broadcast.
                </div>
                <div class="p-3 bg-rose-950/20 border border-rose-800/40 rounded space-y-1">
                    <strong class="text-rose-300 block">3. <span class="en-inline">Application-Layer (L7)</span></strong>
                    الأصعب في الكشف لأن الترافيك قليل وشبه طبيعي:<br/>
                    • <span class="en-inline">HTTP Flood</span> (آلاف طلبات GET/POST).<br/>
                    • <span class="en-inline">Low-and-Slow</span>: <strong class="en-inline">Slowloris</strong> (يبعت Headers ناقصة ببطء)، و<strong class="en-inline">R.U.D.Y. (Slow POST)</strong> (يبعت الـ Body بايت بايت).
                </div>
            </div>
            <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3 mt-4">
                <figure class="concept-fig">
                    <img src="assets/lec9/l9_ddos_types.webp" alt="DoS vs DDoS" loading="lazy" />
                    <figcaption><span>🌊 DoS vs DDoS (Botnet)</span><span class="font-mono text-cyan-400">🔍</span></figcaption>
                </figure>
                <figure class="concept-fig">
                    <img src="assets/lec9/l9_dns_amp.webp" alt="DNS Amplification Reflection" loading="lazy" />
                    <figcaption><span>📣 DNS Amplification (Reflection)</span><span class="font-mono text-cyan-400">🔍</span></figcaption>
                </figure>
                <figure class="concept-fig">
                    <img src="assets/lec9/l9_syn_flood.webp" alt="SYN Flood Attack" loading="lazy" />
                    <figcaption><span>🤝 SYN Flood (Half-open)</span><span class="font-mono text-cyan-400">🔍</span></figcaption>
                </figure>
                <figure class="concept-fig">
                    <img src="assets/lec9/l9_ping_death.webp" alt="Ping of Death" loading="lazy" />
                    <figcaption><span>💥 Ping of Death</span><span class="font-mono text-cyan-400">🔍</span></figcaption>
                </figure>
                <figure class="concept-fig">
                    <img src="assets/lec9/l9_smurf.webp" alt="Smurf Broadcast Attack" loading="lazy" />
                    <figcaption><span>📡 Smurf Broadcast Attack</span><span class="font-mono text-cyan-400">🔍</span></figcaption>
                </figure>
                <figure class="concept-fig">
                    <img src="assets/lec9/l9_slowloris.webp" alt="Slowloris Attack" loading="lazy" />
                    <figcaption><span>🦥 Slowloris (Slow Headers)</span><span class="font-mono text-cyan-400">🔍</span></figcaption>
                </figure>
                <figure class="concept-fig sm:col-span-2">
                    <img src="assets/lec9/l9_rudy.webp" alt="R.U.D.Y. Slow POST Attack" loading="lazy" />
                    <figcaption><span>🐌 R.U.D.Y. (Slow POST byte-by-byte)</span><span class="font-mono text-cyan-400">🔍</span></figcaption>
                </figure>
            </div>
        </div>
    </div>
    """,
    "memory_aids": [
        {"title": "Host vs Media Layers (OSI)", "content": "Media (1-3): Physical, Data Link, Network. Host (4-7): Transport, Session, Presentation, Application."},
        {"title": "SSL Stripping Defense", "content": "SSL Stripping بينزل من HTTPS لـ HTTP ➔ الحل الأكيد هو HSTS."},
        {"title": "MITM vs MITB", "content": "MITM = في السكة على الشبكة (ARP/DNS). MITB = Trojan جوه المتصفح نفسه يعدل المعاملة قبل التشفير."},
        {"title": "Volumetric vs Protocol vs L7 DDoS", "content": "Volumetric = يخنق الباندويث (UDP/ICMP/DNS Amp). Protocol = يملى الجداول (SYN Flood/Smurf). L7 = يمسك خيوط السيرفر ببطء (Slowloris/RUDY)."},
        {"title": "Slowloris vs R.U.D.Y.", "content": "Slowloris = يبعت HTTP Headers ناقصة ببطء. R.U.D.Y. (Slow POST) = يبعت جسم الـ POST بايت بايت."},
        {"title": "DNS Amplification = Reflection", "content": "طلب صغير بـ Spoofed Victim IP ➔ سيرفر DNS يرد برد كبير جداً على الضحية."},
        {"title": "ARP Weakness", "content": "بروتوكول ARP مفيهوش Authentication، فالمهاجم بيبعت Fake ARP reply يربط IP الجيتواي بـ MAC جهازه."},
        {"title": "DNS Hijacking vs Poisoning", "content": "Hijacking = تغيير إعدادات/تسجيل الـ DNS. Poisoning = تسميم الـ Cache بتاع الـ Resolver (حله DNSSEC)."}
    ],
    "memory_drills_html": """
    <div class="p-5 rounded-2xl bg-slate-900/90 border border-cyan-500/30 space-y-4 ar-block">
        <h3 class="text-lg font-bold text-cyan-300 flex items-center gap-2">
            <span>🧠</span> إزاي تحفظ المحاضرة دي بسهولة؟ (<span class="en-inline">Memory Hacks &amp; Drills</span>)
        </h3>
        <div class="grid grid-cols-1 md:grid-cols-2 gap-4 text-xs sm:text-sm text-slate-300">
            <div class="p-4 rounded-xl bg-slate-950/80 border border-slate-800 space-y-2">
                <strong class="text-amber-300 block">1. احفظ طبقات الـ OSI من تحت لفوق بجملة:</strong>
                <p class="font-mono text-cyan-300" dir="ltr">Please Do Not Throw Sausage Pizza Away</p>
                <p>L1 Physical · L2 Data Link · L3 Network · L4 Transport · L5 Session · L6 Presentation · L7 Application — واربط <strong>S</strong>SL بـ L6، و<strong>S</strong>ession Replay بـ L5، و<strong>S</strong>YN Flood بـ L4!</p>
            </div>
            <div class="p-4 rounded-xl bg-slate-950/80 border border-slate-800 space-y-2">
                <strong class="text-emerald-300 block">2. خطوات عملية في 3 دقايق لتثبيت المحاضرة:</strong>
                <ul class="space-y-1.5">
                    <li>✅ صنف 9 هجمات DDoS في دماغك تحت 3 أعمدة (<span class="en-inline">Volumetric / Protocol / L7</span>).</li>
                    <li>✅ افتكر دايماً: أي هجوم فيه كلمة <strong><span class="en-inline">DNS</span></strong> حله <span class="en-inline">DNSSEC</span>، وأي <strong><span class="en-inline">SSL Stripping</span></strong> حله <span class="en-inline">HSTS</span>.</li>
                </ul>
            </div>
        </div>
    </div>
    """,
    "mcqs": [
        {
            "id": 1,
            "q": "Which OSI layers are classified as 'Media Layers', handling bit transmission, framing, and routing?",
            "options": [
                "Layers 4–7 (Transport to Application)",
                "Layers 1–3 (Physical, Data Link, Network)",
                "Layers 5–7 only",
                "Layers 2 and 6 only"
            ],
            "ans": "B",
            "explanation": "طبقات الـ <strong class='en-inline'>Media Layers</strong> هي الطبقات 1 إلى 3 (<span class='en-inline'>Physical, Data Link, Network</span>)."
        },
        {
            "id": 2,
            "q": "At which OSI layer does an SSL Stripping attack operate to downgrade HTTPS to HTTP?",
            "options": ["Layer 2 (Data Link)", "Layer 4 (Transport)", "Layer 6 (Presentation)", "Layer 3 (Network)"],
            "ans": "C",
            "explanation": "التشفير وفك التشفير (<span class='en-inline'>SSL/TLS</span>) في نموذج OSI يقع في <strong class='en-inline'>Layer 6 (Presentation)</strong>."
        },
        {
            "id": 3,
            "q": "Which defense instructs web browsers to ONLY connect to a website over HTTPS, preventing SSL Stripping downgrade attacks?",
            "options": ["DNSSEC", "HSTS (HTTP Strict Transport Security)", "ARP caching", "UDP filtering"],
            "ans": "B",
            "explanation": "<strong class='en-inline'>HSTS</strong> يُلزم المتصفح بالاتصال عبر HTTPS فقط ويمنع هجوم الـ <span class='en-inline'>SSL Stripping</span>."
        },
        {
            "id": 4,
            "q": "Why is the Address Resolution Protocol (ARP) inherently vulnerable to ARP Poisoning?",
            "options": [
                "ARP uses weak 56-bit DES encryption.",
                "ARP lacks an authentication mechanism to verify the authenticity of ARP reply messages.",
                "ARP only operates over wireless Bluetooth connections.",
                "ARP caches never expire."
            ],
            "ans": "B",
            "explanation": "بروتوكول <span class='en-inline'>ARP</span> لا يملك آلية مصادقة للتحقق من هوية مرسل رد الـ ARP، فبالتالي يقبل الردود المزيفة."
        },
        {
            "id": 5,
            "q": "In a Session Replay attack, how does the attacker gain unauthorized access without knowing the victim's password?",
            "options": [
                "By sending oversized ICMP ping packets.",
                "By capturing and reusing a valid stolen Session ID (cookie or token).",
                "By flooding the switch CAM table.",
                "By modifying the local hosts file."
            ],
            "ans": "B",
            "explanation": "في <strong class='en-inline'>Session Replay</strong> يسرق المهاجم الـ <span class='en-inline'>Session ID</span> (الـ Cookie/Token) ويعيد استخدامه لانتحال الجلسة."
        },
        {
            "id": 6,
            "q": "How does a Man-in-the-Browser (MITB) attack modify a banking transaction?",
            "options": [
                "It alters packets on the physical Ethernet cable.",
                "A Trojan or malicious browser extension intercepts and alters form data inside the browser BEFORE it is encrypted and sent.",
                "It poisons the ISP's DNS resolver.",
                "It sends forged 802.11 deauthentication frames."
            ],
            "ans": "B",
            "explanation": "في <strong class='en-inline'>MITB</strong>، البرمجية الخبيثة جوه المتصفح بتعدل بيانات التحويل <strong>قبل ما تتشفر</strong> وتتبعت للسيرفر."
        },
        {
            "id": 7,
            "q": "What is the key difference between DNS Hijacking and DNS Cache Poisoning?",
            "options": [
                "DNS Hijacking alters DNS configuration/registration (device, router, or registrar), whereas DNS Cache Poisoning injects forged answers into a resolver's cache.",
                "DNS Hijacking only targets Layer 1 cables.",
                "DNS Poisoning is mitigated by HSTS.",
                "There is no difference between them."
            ],
            "ans": "A",
            "explanation": "<span class='en-inline'>DNS Hijacking</span> يستولي على الإعدادات/المسجل، بينما <span class='en-inline'>Cache Poisoning</span> يحقن سجلات مزيفة في ذاكرة الكاش."
        },
        {
            "id": 8,
            "q": "Which standard adds cryptographic signatures to DNS responses to prevent DNS Cache Poisoning?",
            "options": ["HSTS", "DNSSEC", "WPA3", "ICMP"],
            "ans": "B",
            "explanation": "<strong class='en-inline'>DNSSEC</strong> يوقع سجلات الـ DNS رقمياً لضمان صحتها ومنع التلاعب."
        },
        {
            "id": 9,
            "q": "Which category of DDoS attacks aims to saturate the target's network bandwidth with sheer volume of traffic (e.g., UDP Flood, ICMP Flood)?",
            "options": ["Protocol Attacks", "Application-Layer Attacks", "Volumetric Attacks", "Session Attacks"],
            "ans": "C",
            "explanation": "الهجمات التي تستهلك عرض النطاق (<span class='en-inline'>Bandwidth</span>) بكميات ضخمة من البيانات اسمها <strong class='en-inline'>Volumetric Attacks</strong>."
        },
        {
            "id": 10,
            "q": "In a DNS Amplification attack, why does the attacker spoof the victim's IP address as the source IP of small DNS queries?",
            "options": [
                "To encrypt the DNS traffic with the victim's private key.",
                "So open DNS resolvers reflect much larger DNS responses back to the victim, amplifying the flood.",
                "To bypass the switch's CAM table limit.",
                "To steal the victim's browser cookies."
            ],
            "ans": "B",
            "explanation": "تزوير عنوان المصدر بـ IP الضحية يخلي السيرفرات المفتوحة تعكس ردود ضخمة تجاه الضحية (<span class='en-inline'>Reflection &amp; Amplification</span>)."
        },
        {
            "id": 11,
            "q": "How does a SYN Flood (Protocol DDoS) cause a server to reject legitimate connection requests?",
            "options": [
                "By sending oversized ICMP echo packets.",
                "By sending many spoofed SYN packets without completing the TCP 3-way handshake, filling the server's half-open SYN backlog.",
                "By setting the local hosts file to read-only.",
                "By downgrading HTTPS to HTTP."
            ],
            "ans": "B",
            "explanation": "في <strong class='en-inline'>SYN Flood</strong>، المهاجم يترك اتصالات نصف مفتوحة (<span class='en-inline'>Half-open</span>) فتمتلئ قائمة الانتظار ويرفض السيرفر المستخدمين الشرعيين."
        },
        {
            "id": 12,
            "q": "Which legacy Layer 3 attack sends a spoofed ping (with the victim's IP) to a network broadcast address so all hosts reply to the victim?",
            "options": ["Slowloris", "Smurf Attack", "R.U.D.Y.", "MITB"],
            "ans": "B",
            "explanation": "إرسال Ping لعنوان الـ <span class='en-inline'>Broadcast</span> بعنوان الضحية لترد كل الأجهزة عليه هو <strong class='en-inline'>Smurf Attack</strong>."
        },
        {
            "id": 13,
            "q": "Why are Application-Layer (Layer 7) DDoS attacks considered the hardest category to detect?",
            "options": [
                "They require far less traffic and each request mimics legitimate user HTTP behavior.",
                "They operate exclusively on Layer 1 radio waves.",
                "They use physical USB drives.",
                "They trigger immediate switch CAM table overflows."
            ],
            "ans": "A",
            "explanation": "هجمات L7 بتحتاج ترافيك أقل بكتير وكل طلب فيها شكله شبه طبيعي، فصعب تمييزها عن المستخدم الحقيقي."
        },
        {
            "id": 14,
            "q": "Which Low-and-Slow tool opens many connections to a web server and slowly sends partial HTTP headers to tie up server threads?",
            "options": ["Smurf", "Slowloris", "Ping of Death", "macof"],
            "ans": "B",
            "explanation": "أداة <strong class='en-inline'>Slowloris</strong> تبعت أجزاء ناقصة من الـ HTTP Headers ببطء شديد لإبقاء الخيوط مشغولة."
        },
        {
            "id": 15,
            "q": "How does the R.U.D.Y. (R-U-DEAD-YET?) attack exhaust web server resources?",
            "options": [
                "By sending HTTP POST requests with a huge Content-Length and delivering the body one byte at a time.",
                "By flooding random UDP ports.",
                "By poisoning the ARP cache.",
                "By sending oversized fragmented pings."
            ],
            "ans": "A",
            "explanation": "<strong class='en-inline'>R.U.D.Y. (Slow POST)</strong> يبعت فورم POST بحجم كبير لكن يرسل البيانات بايت بايت ببطء شديد."
        },
        {
            "id": 16,
            "q": "Which diagnostic tools rely on ICMP (Internet Control Message Protocol) Echo Request/Reply and error messages?",
            "options": ["ping and traceroute", "HSTS and DNSSEC", "Wireshark and John the Ripper", "GRANT and REVOKE"],
            "ans": "A",
            "explanation": "أداتا <strong class='en-inline'>ping</strong> و <strong class='en-inline'>traceroute</strong> بيعتمدوا على رسائل <span class='en-inline'>ICMP</span>."
        },
        {
            "id": 17,
            "q": "What happens when a target host receives a UDP segment on a port where no application is listening?",
            "options": [
                "It completes a TCP 3-way handshake.",
                "It sends back an ICMP 'Destination Unreachable' packet.",
                "It automatically enables DNSSEC.",
                "It floods all switch ports."
            ],
            "ans": "B",
            "explanation": "لما يجي <span class='en-inline'>UDP</span> على بورت مفيش تطبيق مستني عليه، الجهاز بيرد بـ <strong class='en-inline'>Destination Unreachable</strong>."
        },
        {
            "id": 18,
            "q": "What is a 'Domain Reputation Attack' using DNS?",
            "options": [
                "Registering a domain with a typo.",
                "Redirecting or linking a competitor's domain to malicious/spam infrastructure to lower its reputation score and hurt sales.",
                "Encrypting a domain's database with ransomware.",
                "Installing a hardware keylogger on a DNS server."
            ],
            "ans": "B",
            "explanation": "استغلال الـ DNS لتخفيض تقييم سمعة دومين منافس (<span class='en-inline'>Domain Reputation</span>) والإضرار بمبيعاته."
        },
        {
            "id": 19,
            "q": "Which characteristic makes Session IDs resistant to guessing and replay attacks?",
            "options": [
                "Short 16-bit sequential integers transmitted over HTTP.",
                "At least 128-bit length, hashed (e.g., SHA-256), time-bound, and tied to user attributes.",
                "Static session IDs stored in local hosts files.",
                "Sharing the same session ID for all employees."
            ],
            "ans": "B",
            "explanation": "الـ <span class='en-inline'>Session ID</span> الآمن طوله ≥ 128-bit ومربوط بمدة زمنية وبخصائص المستخدم وتشفير HTTPS."
        },
        {
            "id": 20,
            "q": "At which OSI layer does Session Hijacking (stealing a session cookie) occur?",
            "options": ["Layer 1 (Physical)", "Layer 2 (Data Link)", "Layer 5 (Session)", "Layer 3 (Network)"],
            "ans": "C",
            "explanation": "إدارة الجلسات واختطاف الـ <span class='en-inline'>Session ID</span> يقعان في <strong class='en-inline'>Layer 5 (Session)</strong>."
        }
    ]
}
