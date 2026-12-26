# -*- coding: utf-8 -*-

LEC10_DATA = {
    "id": "lec10",
    "number": 10,
    "short_label": "NetSec II",
    "title": "Network Security II (L2, Wireless, Design & Monitoring)",
    "instructor": "Dr. Alshaimaa Abo-alian",
    "faculty": "Faculty of Computer & Information Sciences, Ain Shams University",
    "badge": "L10: Layer 2, Wireless, DMZ, ZTA & IDS/IPS",
    "summary_html": """
    <div class="space-y-6 ar-block">
        <!-- Exam Hotspots Banner -->
        <div class="p-5 rounded-xl bg-gradient-to-l from-amber-950/60 via-slate-900 to-slate-900 border border-amber-500/50">
            <h3 class="text-lg font-bold text-amber-300 mb-2 flex items-center gap-2">
                <span>🎯</span> توقعات الامتحان ونقاط التركيز (<span class="en-inline">Exam Hotspots — L10 (أعلى محاضرة في T/F 2025!)</span>)
            </h3>
            <ul class="list-disc list-inside space-y-1.5 text-xs sm:text-sm text-slate-200">
                <li><strong>6 أسئلة كاملة من أصل 10 في <span class="en-inline">Final 2025 Q1</span> جت من مواضيع المحاضرة دي!</strong></li>
                <li>• <strong><span class="en-inline">DMZ</span> (2025 Q1.3 — <span class="text-emerald-300">True</span>):</strong> استخدام شائع للـ <span class="en-inline">DMZ</span> هو استضافة السيرفرات المكشوفة للجمهور مثل الـ <span class="en-inline">Web &amp; Email Servers</span>.</li>
                <li>• <strong><span class="en-inline">Defense in Depth</span> (2025 Q1.4 — <span class="text-rose-400">False</span>):</strong> معناها طبقات حماية <strong>متعددة متداخلة</strong> (<span class="en-inline">Multiple layers</span>) وليس طبقة واحدة (<span class="en-inline">Single layer</span>)!</li>
                <li>• <strong><span class="en-inline">Promiscuous Mode</span> (2025 Q1.6 — <span class="text-rose-400">False</span>):</strong> الـ <span class="en-inline">Promiscuous Mode</span> بيسمح للـ <span class="en-inline">Passive Sensor</span> يتنصت على كل الترافيك المنسوخ (<span class="en-inline">SPAN/Mirror port</span>) — اللي لازم يتحط في المسار الفيزيائي (<span class="en-inline">Inline</span>) هو الـ <strong class="en-inline">IPS</strong> مش Promiscuous Mode!</li>
                <li>• <strong><span class="en-inline">IPS</span> vs <span class="en-inline">Signature-based IDS</span> (2025 Q1.7 <span class="text-emerald-300">True</span> &amp; Q1.8 <span class="text-rose-400">False</span>):</strong> الـ <span class="en-inline">IPS</span> بيمنع الهجمات فوريا (<span class="en-inline">Actively blocks in real time</span>)، بينما الـ <span class="en-inline">Signature-based IDS</span> <strong>غير فعال</strong> ضد الـ <span class="en-inline">Zero-day attacks</span>.</li>
                <li>• <strong><span class="en-inline">Honeypot</span> (2025 Q1.9 — <span class="text-rose-400">False</span>):</strong> الـ <span class="en-inline">Honeypot</span> طعم لجذب المهاجمين ولا يجب أبداً أن يحتوي على بيانات إنتاج حقيقية أو حساسة (<span class="en-inline">Decoy data only</span>).</li>
                <li>• <strong><span class="en-inline">Ingress vs Egress</span> (2025 Q1.10 — <span class="text-rose-400">False</span>):</strong> <span class="en-inline">Ingress</span> يراقب الداخل للشبكة؛ اللي بيمنع الترافيك الخارج غير المصرح به هو الـ <strong class="en-inline">Egress monitoring</strong>!</li>
            </ul>
        </div>

        <!-- Section 1: Layer 2 Attacks -->
        <div class="p-5 rounded-xl bg-slate-900/80 border border-slate-800">
            <h3 class="text-xl font-bold text-cyan-400 mb-3 flex items-center gap-2">
                <span>🔌</span> 1. هجمات الطبقة الثانية (<span class="en-inline">Layer 2 / Data Link Attacks</span>)
            </h3>
            <p class="text-xs text-slate-300 mb-3">
                الـ <span class="en-inline">MAC Address</span> عنوان فيزيائي 6 أزواج Hex، والسويتش بيخزن ربط كل MAC بالبورت في جدول اسمه <strong class="text-cyan-300 en-inline">CAM Table</strong> (سعته محدودة والـ entry بتنتهي بعد ~300 ثانية خمول).
            </p>
            <div class="grid grid-cols-1 md:grid-cols-2 gap-3 text-xs text-slate-300">
                <div class="p-3 bg-slate-800/50 rounded border border-slate-700">
                    <strong class="text-rose-300 block mb-1"><span class="en-inline">MAC Flooding</span> (بأداة <span class="en-inline">macof</span>)</strong>
                    المهاجم يغرق السويتش بآلاف عناوين الـ MAC الوهمية ➔ جدول الـ <span class="en-inline">CAM</span> يتملي ➔ السويتش يدخل وضع <strong class="en-inline">Fail-open (يشتغل زي Hub)</strong> ويبعت الترافيك لكل البورتات ➔ المهاجم يتنصت بـ <span class="en-inline">Wireshark</span>!
                </div>
                <div class="p-3 bg-slate-800/50 rounded border border-slate-700">
                    <strong class="text-amber-300 block mb-1"><span class="en-inline">MAC Cloning / Spoofing</span> (بأداة <span class="en-inline">macchanger</span>)</strong>
                    المهاجم ينسخ الـ MAC بتاع جهاز مصرح له (مثل طابعة أو لابتوب) عشان يتخطى الـ <span class="en-inline">MAC Filtering</span>، ولما يتصل السويتش يحدّث الـ CAM Table فيحوّل الترافيك للمهاجم!
                </div>
            </div>
        </div>

        <!-- Section 2: Wireless & Bluetooth Attacks -->
        <div class="p-5 rounded-xl bg-slate-900/80 border border-slate-800">
            <h3 class="text-xl font-bold text-cyan-400 mb-3 flex items-center gap-2">
                <span>📡</span> 2. الهجمات اللاسلكية (<span class="en-inline">Wireless &amp; Bluetooth Attacks</span>)
            </h3>
            <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-3 text-xs text-slate-300">
                <div class="p-3 bg-slate-800/50 rounded border border-slate-700">
                    <strong class="text-cyan-300 block"><span class="en-inline">Evil Twin</span></strong>
                    نقطة واي فاي مزيفة بنفس اسم الشبكة الشرعية (<span class="en-inline">SSID</span>) وبإشارة أقوى عشان الأجهزة تتصل بيها تلقائياً ويعمل عليها <span class="en-inline">MITM</span>.
                </div>
                <div class="p-3 bg-slate-800/50 rounded border border-slate-700">
                    <strong class="text-rose-300 block"><span class="en-inline">Rogue Access Point</span></strong>
                    راوتر/AP غير مصرح به متوصل في بورت شبكة الشركة من جوه ➔ يفتح <strong>باب خلفي يتخطى الـ Firewall</strong>! الحل: <span class="en-inline">IEEE 802.1X</span> وغلق البورتات غير المستخدمة.
                </div>
                <div class="p-3 bg-slate-800/50 rounded border border-slate-700">
                    <strong class="text-amber-300 block"><span class="en-inline">Deauthentication (Wireless DoS)</span></strong>
                    استغلال إطارات فصل غير مشفرة في 802.11 (<span class="en-inline">aireplay-ng</span>) لطرد المستخدمين. الحل: <strong class="text-emerald-300 en-inline">WPA3 + IEEE 802.11w (PMF)</strong>.
                </div>
                <div class="p-3 bg-slate-800/50 rounded border border-slate-700">
                    <strong class="text-purple-300 block"><span class="en-inline">RF Jamming (Layer 1 DoS)</span></strong>
                    إرسال تشويش راديو قوي على نفس التردد لتعطيل الواي فاي والكاميرات تماماً (مكلف ويحتاج قرب مكاني).
                </div>
                <div class="p-3 bg-slate-800/50 rounded border border-slate-700 sm:col-span-2">
                    <strong class="text-blue-300 block"><span class="en-inline">Bluetooth: Bluesnarfing vs. Bluejacking</span></strong>
                    • <strong class="en-inline">Bluesnarfing:</strong> سرقة بيانات حساسة بدون إذن (جهات الاتصال، التقويم).<br/>
                    • <strong class="en-inline">Bluejacking:</strong> إرسال رسائل إعلانية مزعجة (<span class="en-inline">Spam</span>) عبر البلوتوث.
                </div>
            </div>
        </div>

        <!-- Section 3: Network Secure Design -->
        <div class="p-5 rounded-xl bg-slate-900/80 border border-slate-800">
            <h3 class="text-xl font-bold text-cyan-400 mb-3 flex items-center gap-2">
                <span>🏰</span> 3. مبادئ التصميم الأمني للشبكات (<span class="en-inline">Defense in Depth, Segmentation, DMZ, Zero Trust</span>)
            </h3>
            <div class="grid grid-cols-1 md:grid-cols-2 gap-4 text-xs text-slate-300">
                <div class="p-3 bg-slate-800/50 rounded border border-slate-700 space-y-1.5">
                    <strong class="text-cyan-300 block"><span class="en-inline">Defense in Depth</span> (الدفاع المتعمق)</strong>
                    تطبيق <strong>عدة طبقات حماية متداخلة</strong> (فيزيائي، شبكة، جهاز، تطبيق، بيانات، سياسات) لأن مفيش أداة واحدة مثالية — لو طبقة وقعت اللي بعدها توقف الهجوم.
                </div>
                <div class="p-3 bg-slate-800/50 rounded border border-slate-700 space-y-1.5">
                    <strong class="text-emerald-300 block"><span class="en-inline">Network Segmentation</span></strong>
                    تقسيم الشبكة لمناطق معزولة لمنع الحركة الجانبية (<span class="en-inline">Lateral Movement</span>):<br/>
                    • <span class="en-inline">Physical (Air-Gapped):</span> فصل مادي تام عن الإنترنت (للبنوك/العسكرية).<br/>
                    • <span class="en-inline">Logical (VLANs / Subnets):</span> تقسيم برمجي مرن على نفس الهاردوير.
                </div>
                <div class="p-3 bg-slate-800/50 rounded border border-slate-700 space-y-1.5">
                    <strong class="text-amber-300 block"><span class="en-inline">DMZ (Demilitarized Zone)</span></strong>
                    منطقة عازلة بين الإنترنت والشبكة الداخلية بتستضيف السيرفرات العامة (<span class="en-inline">Web, Email, DNS</span>). لو سيرفر فيها اتخترق، المهاجم لسه قدامه فايروول تاني قبل الشبكة الداخلية (و الـ DMZ ممنوع تبدأ اتصال للشبكة الداخلية).
                </div>
                <div class="p-3 bg-purple-950/20 border border-purple-700/50 rounded space-y-1.5">
                    <strong class="text-purple-300 block"><span class="en-inline">Zero Trust Architecture (ZTA)</span></strong>
                    شعارها: <strong class="en-inline text-white">"Never trust, always verify"</strong> (مفيش ثقة ضمنية حتى جوه الشبكة!). مبادئها الـ 3: <span class="en-inline">Verify Explicitly</span>، <span class="en-inline">Least Privilege (JIT/JEA)</span>، <span class="en-inline">Assume Breach</span>.<br/>
                    مكوناتها: <strong class="en-inline">Policy Engine (PE)</strong> (العقل اللي بياخد القرار)، <strong class="en-inline">Policy Enforcement Point (PEP)</strong> (العضلات اللي بتنفذ)، و<strong class="en-inline">PDP / PA</strong>.
                </div>
            </div>
        </div>

        <!-- Section 4: Network Monitoring (Exam 2025 Direct Hits) -->
        <div class="p-5 rounded-xl bg-slate-900/80 border border-emerald-500/40">
            <h3 class="text-xl font-bold text-emerald-400 mb-3 flex items-center gap-2">
                <span>📡</span> 4. أنظمة المراقبة والدفاع الشبكي (<span class="en-inline">IDS / IPS / Honeypot / Ingress-Egress</span>)
            </h3>
            <div class="grid grid-cols-1 sm:grid-cols-2 gap-3 text-xs text-slate-300">
                <div class="p-3 bg-slate-800/50 rounded border border-slate-700">
                    <strong class="text-cyan-300 block"><span class="en-inline">IDS vs. IPS &amp; Promiscuous Mode</span></strong>
                    • <strong class="en-inline">IDS:</strong> مراقب سلبي (بيطلع Alert فقط)، وغالباً بيشتغل بـ <strong class="en-inline">Promiscuous Mode</strong> على نسخة من الترافيك (<span class="en-inline">SPAN/TAP</span>) ومش محتاج يتحط في المسار الفيزيائي المباشر.<br/>
                    • <strong class="en-inline">IPS:</strong> يتحط <span class="en-inline">Inline</span> في المسار و<strong>بيمنع الهجوم فوراً في الوقت الحقيقي (<span class="en-inline">Blocks in real time</span>)</strong>.<br/>
                    • <strong class="text-rose-300 en-inline">Signature-based IDS:</strong> يكتشف الهجمات المعروفة فقط، و<strong>غير فعال ضد <span class="en-inline">Zero-day</span></strong>.
                </div>
                <div class="p-3 bg-slate-800/50 rounded border border-slate-700">
                    <strong class="text-amber-300 block"><span class="en-inline">Honeypots &amp; Ingress vs. Egress</span></strong>
                    • <strong class="en-inline">Honeypot:</strong> مصيدة لجذب المهاجمين ودراسة أساليبهم — لازم تحتوي على <strong>بيانات وهمية (<span class="en-inline">Decoy/Fake data</span>)</strong> وليس بيانات إنتاج حساسة!<br/>
                    • <strong class="en-inline">Ingress Monitoring:</strong> يراقب الترافيك <strong>الداخل</strong> للشبكة.<br/>
                    • <strong class="en-inline">Egress Monitoring:</strong> يراقب الترافيك <strong>الخارج</strong> (هو اللي يمنع تسريب البيانات الخارجي <span class="en-inline">Unauthorized outbound traffic</span>).
                </div>
            </div>
        </div>
    </div>
    """,
    "memory_aids": [
        {"title": "MAC Flooding → Fail-open", "content": "يملأ الـ CAM Table بـ MACs وهمية ➔ السويتش يشتغل زي Hub ويبعت لكل البورتات."},
        {"title": "Evil Twin vs Rogue AP", "content": "Evil Twin = واي فاي مزيف بره بنفس الـ SSID. Rogue AP = راوتر مزروع جوه شبكة الشركة وبيتخطى الفايروول."},
        {"title": "Bluesnarfing vs Bluejacking", "content": "Snarfing = Steal (سرقة بيانات). Jacking = Junk messages (إرسال رسائل إعلانية مزعجة)."},
        {"title": "Defense in Depth", "content": "طبقات متعددة (Multiple layers)، مش طبقة واحدة أبداً (سؤال امتحان 2025!)."},
        {"title": "DMZ Purpose", "content": "منطقة وسطى بتستضيف السيرفرات العامة (Web, Email, DNS) لحماية الشبكة الداخلية."},
        {"title": "Zero Trust PE vs PEP", "content": "PE (Policy Engine) = العقل اللي يقرر. PEP (Enforcement Point) = العضلات اللي تنفذ وتقطع الاتصال."},
        {"title": "IDS vs IPS & Signature", "content": "IDS = تنبيه فقط (Promiscuous/Passive). IPS = منع فوري (Inline/Active). Signature IDS = فاشل ضد Zero-day."},
        {"title": "Honeypot & Ingress/Egress", "content": "Honeypot = بيانات وهمية فقط (مش حساسة). Ingress = داخل (In). Egress = خارج (Exit)."}
    ],
    "memory_drills_html": """
    <div class="p-5 rounded-2xl bg-slate-900/90 border border-cyan-500/30 space-y-4 ar-block">
        <h3 class="text-lg font-bold text-cyan-300 flex items-center gap-2">
            <span>🧠</span> إزاي تحفظ المحاضرة دي بسهولة؟ (<span class="en-inline">Memory Hacks &amp; Drills</span>)
        </h3>
        <div class="grid grid-cols-1 md:grid-cols-2 gap-4 text-xs sm:text-sm text-slate-300">
            <div class="p-4 rounded-xl bg-slate-950/80 border border-slate-800 space-y-2">
                <strong class="text-amber-300 block">1. شفرة الاتجاهات: <span class="en-inline">In = Ingress</span> و <span class="en-inline">Exit = Egress</span></strong>
                <ul class="list-disc list-inside space-y-1">
                    <li>أي جملة في الامتحان بتقول "منع خروج الترافيك (<span class="en-inline">Outbound</span>)" ➔ دي وظيفة <strong class="text-cyan-300 en-inline">Egress</strong> مش Ingress!</li>
                    <li>و <strong class="text-emerald-300 en-inline">802.11w (PMF / WPA3)</strong> ➔ يحمي من <span class="en-inline">Deauthentication</span>، بينما <strong class="text-emerald-300 en-inline">802.1X</strong> ➔ يمنع <span class="en-inline">Rogue AP</span>.</li>
                </ul>
            </div>
            <div class="p-4 rounded-xl bg-slate-950/80 border border-slate-800 space-y-2">
                <strong class="text-emerald-300 block">2. خطوات عملية في 3 دقايق لتثبيت المحاضرة:</strong>
                <ul class="space-y-1.5">
                    <li>✅ راجع أسئلة الـ T/F من 3 إلى 10 في تاب <span class="en-inline">Solved Finals (2025 Q1)</span> لأنها كلها من المحاضرة دي!</li>
                    <li>✅ ارسم في دماغك مثلث الشبكة: <span class="en-inline">Internet → Firewall 1 → DMZ (Web/Email) → Firewall 2 → Internal LAN</span>.</li>
                </ul>
            </div>
        </div>
    </div>
    """,
    "mcqs": [
        {
            "id": 1,
            "q": "What is stored inside a network switch's Content Addressable Memory (CAM) table?",
            "options": [
                "Public IP addresses mapped to DNS domain names",
                "Device MAC addresses mapped to specific physical switch ports",
                "Salted password hashes of network admins",
                "SSL/TLS certificates for internal servers"
            ],
            "ans": "B",
            "explanation": "جدول <strong class='en-inline'>CAM Table</strong> في السويتش بيربط كل <span class='en-inline'>MAC address</span> بالبورت الفيزيائي الخاص بيه."
        },
        {
            "id": 2,
            "q": "How does a MAC Flooding attack allow an attacker to sniff other users' network traffic on a switch?",
            "options": [
                "It overflows the CAM table with fake source MACs, forcing the switch into fail-open mode where it broadcasts frames like a hub.",
                "It upgrades the switch firmware to WPA3.",
                "It injects fake DNS responses into the switch.",
                "It sends deauthentication frames to wired Ethernet cables."
            ],
            "ans": "A",
            "explanation": "إغراق جدول الـ CAM بعناوين مزيفة يجبر السويتش يشتغل في وضع <span class='en-inline'>Fail-open</span> ويبث الفريمات لكل البورتات زي الـ Hub."
        },
        {
            "id": 3,
            "q": "In MAC Cloning (Spoofing), why does an attacker copy a legitimate device's MAC address?",
            "options": [
                "To encrypt Wi-Fi signals using AES-256.",
                "To impersonate the authorized device, bypass MAC-based access control, and receive traffic intended for the victim.",
                "To physically jam 2.4 GHz radio signals.",
                "To permanently wipe the switch's flash memory."
            ],
            "ans": "B",
            "explanation": "نسخ MAC جهاز مصرح له بيسمح بتخطي فلترة الـ MAC وتحويل الترافيك للمهاجم لما السويتش يحدّث الـ CAM Table."
        },
        {
            "id": 4,
            "q": "An attacker sets up a fake wireless access point with the same SSID as a coffee shop's legitimate Wi-Fi so victims auto-connect. What attack is this?",
            "options": ["Jamming attack", "Deauthentication attack", "Evil Twin attack", "Bluesnarfing attack"],
            "ans": "C",
            "explanation": "إنشاء نقطة وصول مزيفة بنفس اسم الشبكة (<span class='en-inline'>SSID</span>) لخداع المستخدمين اسمه <strong class='en-inline'>Evil Twin</strong>."
        },
        {
            "id": 5,
            "q": "Why is a Rogue Access Point plugged into an office LAN port particularly dangerous?",
            "options": [
                "It slows down the BIOS boot sequence.",
                "It creates an unauthorized wireless backdoor inside the internal network that bypasses the perimeter firewall.",
                "It encrypts all local database rows with ransomware.",
                "It disables HSTS in external web browsers."
            ],
            "ans": "B",
            "explanation": "الـ <strong class='en-inline'>Rogue AP</strong> يتوصل جوه الشبكة الداخلية وبيفتح باب خلفي يتخطى الـ <span class='en-inline'>Firewall</span>."
        },
        {
            "id": 6,
            "q": "Which standard mitigates Rogue Access Points on wired switch ports by authenticating devices before granting network access?",
            "options": ["IEEE 802.1X", "ICMP Echo", "Plaintext ARP", "Telnet"],
            "ans": "A",
            "explanation": "الوقاية من الـ <span class='en-inline'>Rogue AP</span> تشمل الفحص اللاسلكي وغلق البورتات وتفعيل <strong class='en-inline'>IEEE 802.1X</strong> على بورتات السويتش."
        },
        {
            "id": 7,
            "q": "Which defense prevents Wi-Fi Deauthentication (Disassociation) attacks by cryptographically authenticating management frames?",
            "options": [
                "WPA3 with IEEE 802.11w Protected Management Frames (PMF)",
                "Disabling DNSSEC",
                "MAC Flooding",
                "Opening all switch ports"
            ],
            "ans": "A",
            "explanation": "استخدام <strong class='en-inline'>WPA3 + IEEE 802.11w (PMF)</strong> يشفر ويوثق إطارات الإدارة ويمنع تزوير الـ Deauth."
        },
        {
            "id": 8,
            "q": "An attacker uses a powerful radio transmitter to saturate a 2.4 GHz Wi-Fi frequency, causing a complete outage. What is this attack?",
            "options": ["Evil Twin", "RF Jamming (Layer 1 DoS)", "Bluejacking", "MAC Cloning"],
            "ans": "B",
            "explanation": "التشويش اللاسلكي على نفس التردد لتعطيل الاتصال في الطبقة الفيزيائية هو <strong class='en-inline'>RF Jamming</strong>."
        },
        {
            "id": 9,
            "q": "How does Bluesnarfing differ from Bluejacking?",
            "options": [
                "Bluesnarfing steals private data (contacts/calendar) via Bluetooth, whereas Bluejacking sends unsolicited spam/ad messages.",
                "Bluejacking steals database passwords; Bluesnarfing jams Wi-Fi.",
                "Bluesnarfing is a wired switch attack.",
                "They are identical terms."
            ],
            "ans": "A",
            "explanation": "<span class='en-inline'>Bluesnarfing</span> يسرق بيانات الضحية عبر البلوتوث، بينما <span class='en-inline'>Bluejacking</span> يبعت رسائل إعلانية مزعجة فقط."
        },
        {
            "id": 10,
            "q": "Which statement accurately describes 'Defense in Depth'?",
            "options": [
                "Relying on a single strong firewall to protect all enterprise assets.",
                "Deploying multiple overlapping security controls at different layers so if one fails, others still stop the breach.",
                "Exposing internal databases directly in the DMZ.",
                "Disabling endpoint antivirus to improve network speed."
            ],
            "ans": "B",
            "explanation": "<strong class='en-inline'>Defense in Depth</strong> يعني وضع طبقات حماية متعددة متداخلة (<span class='en-inline'>Multiple layers</span>) وليس طبقة واحدة."
        },
        {
            "id": 11,
            "q": "What is the primary security purpose of Network Segmentation?",
            "options": [
                "To allow all devices to broadcast traffic to every subnet.",
                "To divide a network into isolated zones to contain breaches and limit an attacker's lateral movement.",
                "To eliminate the need for passwords.",
                "To replace encryption on public Wi-Fi."
            ],
            "ans": "B",
            "explanation": "تقسيم الشبكة (<span class='en-inline'>Segmentation</span>) يعزل القطاعات ويحد من الحركة الجانبية للمهاجم (<span class='en-inline'>Lateral Movement</span>)."
        },
        {
            "id": 12,
            "q": "How does Logical Segmentation (e.g., VLANs) differ from Physical Air-Gapped Isolation?",
            "options": [
                "Logical segmentation isolates traffic via software rules/VLANs on shared hardware, while Air-Gapping completely separates hardware with no physical links.",
                "Air-Gapping uses VLAN tags over the internet.",
                "Logical segmentation requires separate switches and cables per department.",
                "There is no difference."
            ],
            "ans": "A",
            "explanation": "العزل المنطقي (<span class='en-inline'>VLANs</span>) يتم برمجياً على نفس السويتش، أما <span class='en-inline'>Air-Gap</span> ففصل فيزيائي كامل بدون أي كابل أو اتصال."
        },
        {
            "id": 13,
            "q": "What is the most common use of a DMZ (Demilitarized Zone)?",
            "options": [
                "Storing top-secret HR payroll databases with direct public access.",
                "Hosting public-facing servers like web, email, and DNS servers isolated from the internal network.",
                "Running offline brute-force password cracking tools.",
                "Replacing endpoint detection and response (EDR)."
            ],
            "ans": "B",
            "explanation": "الـ <strong class='en-inline'>DMZ</strong> تستضيف السيرفرات العامة (<span class='en-inline'>Web, Email, DNS</span>) مع عزلها بجدار حماية عن الشبكة الداخلية."
        },
        {
            "id": 14,
            "q": "Which of the following is NOT true about Zero Trust Architecture (ZTA)?",
            "options": [
                "It assumes the network has already been breached.",
                "It is designed to make a system completely trusted once inside the perimeter.",
                "Its motto is 'Never trust, always verify.'",
                "It eliminates implicit trust based on network location."
            ],
            "ans": "B",
            "explanation": "<span class='en-inline'>Zero Trust</span> لا يمنح ثقة كاملة أبداً لأي مستخدم أو شبكة داخلية (<span class='en-inline'>Never trust, always verify</span>)."
        },
        {
            "id": 15,
            "q": "In Zero Trust Architecture, which component acts as the 'brain' that evaluates signals and decides whether to grant or deny access?",
            "options": ["Policy Enforcement Point (PEP)", "Policy Engine (PE)", "CAM Table", "Honeypot"],
            "ans": "B",
            "explanation": "<strong class='en-inline'>Policy Engine (PE)</strong> هو العقل اللي يقيّم الإشارات ويقرر السماح أو الرفض، والـ <span class='en-inline'>PEP</span> هو اللي بينفذ."
        },
        {
            "id": 16,
            "q": "How does an Intrusion Prevention System (IPS) differ from a passive IDS?",
            "options": [
                "An IPS cannot inspect packet payloads.",
                "An IPS sits inline and actively blocks detected attacks in real time, whereas an IDS only alerts.",
                "An IPS only monitors physical locks.",
                "An IDS blocks traffic faster than an IPS."
            ],
            "ans": "B",
            "explanation": "الـ <strong class='en-inline'>IPS</strong> يقف في مسار الترافيك ويمنع الهجمات فوريا (<span class='en-inline'>Actively blocks in real time</span>)."
        },
        {
            "id": 17,
            "q": "Why is a Signature-based IDS ineffective at detecting zero-day attacks?",
            "options": [
                "Because zero-day attacks have no previously known signature in the IDS database.",
                "Because signature-based IDS only works on Layer 1 cables.",
                "Because zero-day attacks use valid SSL certificates only.",
                "Because signature-based IDS blocks all traffic by default."
            ],
            "ans": "A",
            "explanation": "الـ <span class='en-inline'>Signature-based IDS</span> بيدور على بصمات لهجمات معروفة مسبقاً، فبيفشل أمام الـ <span class='en-inline'>Zero-day</span> الجديد."
        },
        {
            "id": 18,
            "q": "What kind of data should a Honeypot contain to safely attract attackers and study their techniques?",
            "options": [
                "Critical production customer databases and real passwords",
                "Simulated/decoy data with no real sensitive production data",
                "Live HR payroll records",
                "Unencrypted admin private keys"
            ],
            "ans": "B",
            "explanation": "الـ <strong class='en-inline'>Honeypot</strong> مصيدة ولازم تحتوي على بيانات وهمية فقط (<span class='en-inline'>Decoy data</span>) وممنوع تماماً تحط فيها بيانات حساسة حقيقية."
        },
        {
            "id": 19,
            "q": "Which monitoring approach inspects OUTBOUND traffic leaving an internal network to prevent unauthorized data exfiltration?",
            "options": ["Ingress monitoring", "Egress monitoring", "MAC flooding", "Bluesnarfing"],
            "ans": "B",
            "explanation": "مراقبة الترافيك الخارج من الشبكة (<span class='en-inline'>Outbound</span>) هي وظيفة <strong class='en-inline'>Egress monitoring</strong> (بينما <span class='en-inline'>Ingress</span> للداخل)."
        },
        {
            "id": 20,
            "q": "Does operating a network sensor in Promiscuous Mode require placing it physically inline between the source and destination?",
            "options": [
                "Yes, promiscuous mode only works inline.",
                "No, promiscuous mode allows a passive sensor connected via a mirror/SPAN port or tap to capture all frames on the segment.",
                "Yes, otherwise it becomes a Rogue AP.",
                "No, because promiscuous mode only captures Bluetooth packets."
            ],
            "ans": "B",
            "explanation": "<span class='en-inline'>Promiscuous Mode</span> يتيح لكارت الشبكة التقاط كل الفريمات المنسوخة عبر <span class='en-inline'>SPAN/Mirror port</span> بدون ما يكون موجود في المسار الفيزيائي المباشر."
        }
    ]
}
