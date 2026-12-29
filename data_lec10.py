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
    <div class="space-y-6 ar-block"><!-- Exam Hotspots Banner -->
        <div class="p-5 rounded-[var(--radius-card)] bg-paper-2 border border-accent/50"><h3 class="text-lg font-bold text-accent mb-2 flex items-center gap-2">توقعات الامتحان ونقاط التركيز (<span class="en-inline">Exam Hotspots — L10</span>)
            </h3>
            <ul class="list-disc list-inside space-y-1.5 text-xs sm:text-sm text-ink-2">
                <li><strong>أسئلة الصواب/الخطأ ومقالي 2026 و 2025 المقررة من <span class="en-inline">L10</span>:</strong></li>
                <li>• <strong><span class="en-inline">DMZ</span> (2025 Q1.3 — <span class="text-ok">True</span> — Slide 32):</strong> منطقة عازلة تُستخدم لاستضافة السيرفرات المكشوفة للخارج مثل <span class="en-inline">Web, Email &amp; DNS Servers</span> ولا يُسمح لها ببدء اتصال حر للداخل.</li>
                <li>• <strong><span class="en-inline">Defense in Depth</span> (2025 Q1.4 — <span class="text-bad">False</span> — Slides 23–24):</strong> تعني طبقات حماية <strong>متعددة متداخلة</strong> (<span class="en-inline">Multiple overlapping layers</span>) وليس طبقة واحدة (<span class="en-inline">Single layer</span>)!</li>
                <li>• <strong>هجمات 2026 Q2 من <span class="en-inline">L10</span>:</strong> <span class="en-inline">MAC Flooding</span> (إغراق <span class="en-inline">CAM Table</span> وتحول السويتش لـ <span class="en-inline">Fail-open / Hub</span> — Slides 8–9)، و<span class="en-inline">Deauthentication Attack</span> (حله <span class="en-inline">WPA3 + IEEE 802.11w PMF</span> — Slides 15–16)، ومقارنة <span class="en-inline">Zero-Trust Architecture (ZTA)</span> مع أمان المحيط التقليدي (Slides 34–37).</li>
                <li>• <strong>تنبيه هام (مش علينا):</strong> مواضيع <span class="en-inline">Promiscuous Mode</span>، <span class="en-inline">IPS Real-time Blocking</span>، <span class="en-inline">Signature-based IDS</span>، <span class="en-inline">Honeypot</span>، <span class="en-inline">Ingress/Egress Monitoring</span>، ومصفوفة <span class="en-inline">IDS Confusion Matrix</span> تتبع محاضرة <span class="en-inline">IDS</span> غير الموجودة في السلايدات (<strong class="text-bad">مش علينا</strong>).</li>
            </ul>
        </div>

        <!-- Section 1: Layer 2 Attacks -->
        <div class="p-5 rounded-[var(--radius-card)] bg-paper-2 border border-rule"><h3 class="text-xl font-bold text-cool mb-3 flex items-center gap-2">1. هجمات الطبقة الثانية (<span class="en-inline">Layer 2 / Data Link Attacks</span>)
            </h3>
            <p class="text-xs text-ink-2 mb-3">
                الـ <span class="en-inline">MAC Address</span> عنوان فيزيائي 6 أزواج Hex، والسويتش بيخزن ربط كل MAC بالبورت في جدول اسمه <strong class="text-cool en-inline">CAM Table</strong> (سعته محدودة والـ entry بتنتهي بعد ~300 ثانية خمول).
            </p>
            <div class="grid grid-cols-1 md:grid-cols-2 gap-3 text-xs text-ink-2"><div class="p-3 bg-paper-3 rounded border border-rule-2"><strong class="text-bad block mb-1"><span class="en-inline">MAC Flooding</span> (بأداة <span class="en-inline">macof</span>)</strong>
                    المهاجم يغرق السويتش بآلاف عناوين الـ MAC الوهمية → جدول الـ <span class="en-inline">CAM</span> يتملي → السويتش يدخل وضع <strong class="en-inline">Fail-open (يشتغل زي Hub)</strong> ويبعت الترافيك لكل البورتات → المهاجم يتنصت بـ <span class="en-inline">Wireshark</span>!
                </div>
                <div class="p-3 bg-paper-3 rounded border border-rule-2"><strong class="text-accent block mb-1"><span class="en-inline">MAC Cloning / Spoofing</span> (بأداة <span class="en-inline">macchanger</span>)</strong>
                    المهاجم ينسخ الـ MAC بتاع جهاز مصرح له (مثل طابعة أو لابتوب) عشان يتخطى الـ <span class="en-inline">MAC Filtering</span>، ولما يتصل السويتش يحدّث الـ CAM Table فيحوّل الترافيك للمهاجم!
                </div>
            </div>
            <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3 mt-4"><figure class="concept-fig">
                    <img src="assets/lec10/l10_mac_addr.webp" alt="MAC Address Structure" loading="lazy" />
                    <figcaption><span>تركيب الـ MAC Address</span><span class="font-mono text-cool">Zoom</span></figcaption>
                </figure>
                <figure class="concept-fig">
                    <img src="assets/lec10/l10_cam_switch.webp" alt="Switch CAM Table" loading="lazy" />
                    <figcaption><span>آلية عمل الـ Switch و CAM Table</span><span class="font-mono text-cool">Zoom</span></figcaption>
                </figure>
                <figure class="concept-fig">
                    <img src="assets/lec10/l10_mac_flood.webp" alt="MAC Flooding Fail-Open" loading="lazy" />
                    <figcaption><span>MAC Flooding (Fail-open Hub)</span><span class="font-mono text-cool">Zoom</span></figcaption>
                </figure>
                <figure class="concept-fig">
                    <img src="assets/lec10/l10_mac_clone.webp" alt="MAC Cloning Spoofing" loading="lazy" />
                    <figcaption><span>MAC Cloning / Spoofing</span><span class="font-mono text-cool">Zoom</span></figcaption>
                </figure>
            </div>
        </div>

        <!-- Section 2: Wireless & Bluetooth Attacks -->
        <div class="p-5 rounded-[var(--radius-card)] bg-paper-2 border border-rule"><h3 class="text-xl font-bold text-cool mb-3 flex items-center gap-2">2. الهجمات اللاسلكية (<span class="en-inline">Wireless &amp; Bluetooth Attacks</span>)
            </h3>
            <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-3 text-xs text-ink-2"><div class="p-3 bg-paper-3 rounded border border-rule-2"><strong class="text-cool block"><span class="en-inline">Evil Twin</span></strong>
                    نقطة واي فاي مزيفة بنفس اسم الشبكة الشرعية (<span class="en-inline">SSID</span>) وبإشارة أقوى عشان الأجهزة تتصل بيها تلقائياً ويعمل عليها <span class="en-inline">MITM</span>.
                </div>
                <div class="p-3 bg-paper-3 rounded border border-rule-2"><strong class="text-bad block"><span class="en-inline">Rogue Access Point</span></strong>
                    راوتر/AP غير مصرح به متوصل في بورت شبكة الشركة من جوه → يفتح <strong>باب خلفي يتخطى الـ Firewall</strong>! الحل: <span class="en-inline">IEEE 802.1X</span> وغلق البورتات غير المستخدمة.
                </div>
                <div class="p-3 bg-paper-3 rounded border border-rule-2"><strong class="text-accent block"><span class="en-inline">Deauthentication (Wireless DoS)</span></strong>
                    استغلال إطارات فصل غير مشفرة في 802.11 (<span class="en-inline">aireplay-ng</span>) لطرد المستخدمين. الحل: <strong class="text-ok en-inline">WPA3 + IEEE 802.11w (PMF)</strong>.
                </div>
                <div class="p-3 bg-paper-3 rounded border border-rule-2"><strong class="text-cool block"><span class="en-inline">RF Jamming (Layer 1 DoS)</span></strong>
                    إرسال تشويش راديو قوي على نفس التردد لتعطيل الواي فاي والكاميرات تماماً (مكلف ويحتاج قرب مكاني).
                </div>
                <div class="p-3 bg-paper-3 rounded border border-rule-2 sm:col-span-2"><strong class="text-cool block"><span class="en-inline">Bluetooth: Bluesnarfing vs. Bluejacking</span></strong>
                    • <strong class="en-inline">Bluesnarfing:</strong> سرقة بيانات حساسة بدون إذن (جهات الاتصال، التقويم).<br/>
                    • <strong class="en-inline">Bluejacking:</strong> إرسال رسائل إعلانية مزعجة (<span class="en-inline">Spam</span>) عبر البلوتوث.
                </div>
            </div>
            <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-3 mt-4"><figure class="concept-fig">
                    <img src="assets/lec10/l10_evil_twin.webp" alt="Evil Twin Fake Wi-Fi" loading="lazy" />
                    <figcaption><span>Evil Twin Attack (SSID مزيف)</span><span class="font-mono text-cool">Zoom</span></figcaption>
                </figure>
                <figure class="concept-fig">
                    <img src="assets/lec10/l10_rogue_ap.webp" alt="Rogue AP Behind Firewall" loading="lazy" />
                    <figcaption><span>Rogue AP (يتخطى الفايروول!)</span><span class="font-mono text-cool">Zoom</span></figcaption>
                </figure>
                <figure class="concept-fig">
                    <img src="assets/lec10/l10_deauth.webp" alt="Deauthentication Attack" loading="lazy" />
                    <figcaption><span>Deauth Attack (حله 802.11w)</span><span class="font-mono text-cool">Zoom</span></figcaption>
                </figure>
                <figure class="concept-fig">
                    <img src="assets/lec10/l10_jamming.webp" alt="RF Jamming Attack" loading="lazy" />
                    <figcaption><span>RF Jamming (Layer 1 DoS)</span><span class="font-mono text-cool">Zoom</span></figcaption>
                </figure>
                <figure class="concept-fig">
                    <img src="assets/lec10/l10_bluesnarfing.webp" alt="Bluesnarfing Bluetooth Theft" loading="lazy" />
                    <figcaption><span>Bluesnarfing (سرقة بيانات)</span><span class="font-mono text-cool">Zoom</span></figcaption>
                </figure>
                <figure class="concept-fig">
                    <img src="assets/lec10/l10_bluejacking.webp" alt="Bluejacking Bluetooth Spam" loading="lazy" />
                    <figcaption><span>Bluejacking (رسائل مزعجة)</span><span class="font-mono text-cool">Zoom</span></figcaption>
                </figure>
            </div>
        </div>

        <!-- Section 3: Network Secure Design -->
        <div class="p-5 rounded-[var(--radius-card)] bg-paper-2 border border-rule"><h3 class="text-xl font-bold text-cool mb-3 flex items-center gap-2">3. مبادئ التصميم الأمني للشبكات (<span class="en-inline">Defense in Depth, Segmentation, DMZ, Zero Trust</span>)
            </h3>
            <div class="grid grid-cols-1 md:grid-cols-2 gap-4 text-xs text-ink-2"><div class="p-3 bg-paper-3 rounded border border-rule-2 space-y-1.5"><strong class="text-cool block"><span class="en-inline">Defense in Depth</span> (الدفاع المتعمق)</strong>
                    تطبيق <strong>عدة طبقات حماية متداخلة</strong> (فيزيائي، شبكة، جهاز، تطبيق، بيانات، سياسات) لأن مفيش أداة واحدة مثالية — لو طبقة وقعت اللي بعدها توقف الهجوم.
                </div>
                <div class="p-3 bg-paper-3 rounded border border-rule-2 space-y-1.5"><strong class="text-ok block"><span class="en-inline">Network Segmentation</span></strong>
                    تقسيم الشبكة لمناطق معزولة لمنع الحركة الجانبية (<span class="en-inline">Lateral Movement</span>):<br/>
                    • <span class="en-inline">Physical (Air-Gapped):</span> فصل مادي تام عن الإنترنت (للبنوك/العسكرية).<br/>
                    • <span class="en-inline">Logical (VLANs / Subnets):</span> تقسيم برمجي مرن على نفس الهاردوير.
                </div>
                <div class="p-3 bg-paper-3 rounded border border-rule-2 space-y-1.5"><strong class="text-accent block"><span class="en-inline">DMZ (Demilitarized Zone)</span></strong>
                    منطقة عازلة بين الإنترنت والشبكة الداخلية بتستضيف السيرفرات العامة (<span class="en-inline">Web, Email, DNS</span>). لو سيرفر فيها اتخترق، المهاجم لسه قدامه فايروول تاني قبل الشبكة الداخلية (و الـ DMZ ممنوع تبدأ اتصال للشبكة الداخلية).
                </div>
                <div class="p-3 bg-cool-soft border border-cool/40 rounded space-y-1.5"><strong class="text-cool block"><span class="en-inline">Zero Trust Architecture (ZTA)</span></strong>
                    شعارها: <strong class="en-inline text-ink">"Never trust, always verify"</strong> (مفيش ثقة ضمنية حتى جوه الشبكة!). مبادئها الـ 3: <span class="en-inline">Verify Explicitly</span>، <span class="en-inline">Least Privilege (JIT/JEA)</span>، <span class="en-inline">Assume Breach</span>.<br/>
                    مكوناتها: <strong class="en-inline">Policy Engine (PE)</strong> (العقل اللي بياخد القرار)، <strong class="en-inline">Policy Enforcement Point (PEP)</strong> (العضلات اللي بتنفذ)، و<strong class="en-inline">PDP / PA</strong>.
                </div>
            </div>
            <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-3 mt-4"><figure class="concept-fig">
                    <img src="assets/lec10/l10_defense_depth.webp" alt="Defense in Depth Layers" loading="lazy" />
                    <figcaption><span>Defense in Depth (طبقات متعددة)</span><span class="font-mono text-cool">Zoom</span></figcaption>
                </figure>
                <figure class="concept-fig">
                    <img src="assets/lec10/l10_segmentation.webp" alt="Network Segmentation" loading="lazy" />
                    <figcaption><span>Network Segmentation</span><span class="font-mono text-cool">Zoom</span></figcaption>
                </figure>
                <figure class="concept-fig">
                    <img src="assets/lec10/l10_airgap.webp" alt="Air-Gapped Network" loading="lazy" />
                    <figcaption><span>Physical Isolation (Air-Gap)</span><span class="font-mono text-cool">Zoom</span></figcaption>
                </figure>
                <figure class="concept-fig">
                    <img src="assets/lec10/l10_vlan.webp" alt="Logical Segmentation VLANs" loading="lazy" />
                    <figcaption><span>Logical Segmentation (VLANs)</span><span class="font-mono text-cool">Zoom</span></figcaption>
                </figure>
                <figure class="concept-fig">
                    <img src="assets/lec10/l10_dmz.webp" alt="DMZ Demilitarized Zone" loading="lazy" />
                    <figcaption><span>DMZ: عزل Web &amp; Email Servers</span><span class="font-mono text-cool">Zoom</span></figcaption>
                </figure>
                <figure class="concept-fig">
                    <img src="assets/lec10/l10_zta.webp" alt="Zero Trust Architecture ZTA" loading="lazy" />
                    <figcaption><span>Zero Trust Architecture (PE &amp; PEP)</span><span class="font-mono text-cool">Zoom</span></figcaption>
                </figure>
            </div>
        </div>

        <!-- Section 4: Zero-Trust Request Flow (Slides 35-37) -->
        <div class="p-5 rounded-[var(--radius-card)] bg-paper-2 border border-cool/40"><h3 class="text-xl font-bold text-cool mb-3 flex items-center gap-2">4. خطوات عمل <span class="en-inline">Zero Trust Architecture (ZTA — Slides 35–37)</span>
            </h3>
            <div class="grid grid-cols-1 md:grid-cols-2 gap-3 text-xs text-ink-2">
                <div class="p-3 bg-paper-3 rounded border border-rule-2 space-y-1.5">
                    <strong class="text-cool block">تسلسل الطلب في <span class="en-inline">ZTA (5 Steps — Slide 36)</span>:</strong>
                    <div>1. المستخدم يطلب الوصول إلى المورد ← يعترضه الـ <strong class="en-inline">PEP</strong>.</div>
                    <div>2. الـ <span class="en-inline">PEP</span> يرسل التفاصيل إلى <strong class="en-inline">PDP</strong> (يضم <span class="en-inline">Policy Engine &amp; Policy Admin</span>).</div>
                    <div>3. يجمع إشارات السياق: <span class="en-inline">MFA / Device Posture / Threat Intelligence / SIEM</span>.</div>
                    <div>4. <strong class="en-inline">Policy Engine (PE)</strong> يحسب المخاطر عبر <strong class="en-inline">Trust Algorithm</strong> ويقرر السماح أو الرفض.</div>
                    <div>5. مراقبة مستمرة (<strong class="en-inline">Continuous Monitoring</strong>) وإعادة تقييم الثقة لحظياً حتى بعد السماح!</div>
                </div>
                <div class="p-3 bg-paper-3 rounded border border-rule-2 space-y-1.5">
                    <strong class="text-accent block">قواعد حركة <span class="en-inline">DMZ (Slide 32)</span> &amp; <span class="en-inline">MAC Aging (Slide 7)</span>:</strong>
                    <div>• الإنترنت الخارجي يصل للـ <span class="en-inline">DMZ</span> على البورتات اللازمة فقط.</div>
                    <div>• الـ <span class="en-inline">DMZ</span> <strong>لا يستطيع بدء اتصال حر</strong> بالشبكة الداخلية، بينما الشبكة الداخلية تصل للـ <span class="en-inline">DMZ</span> للإدارة.</div>
                    <div>• في السويتش: جدول <span class="en-inline">CAM Table</span> محدود السعة وتنتهي صلاحية العنصر الخامل بعد نحو <span class="en-inline">300 ثانية</span>.</div>
                </div>
            </div>
        </div>
    </div>
    """,
    "memory_aids": [
        {"title": "MAC Flooding → Fail-open", "content": "يملأ الـ CAM Table بـ MACs وهمية (macof) → السويتش يشتغل زي Hub ويبعت لكل البورتات."},
        {"title": "Evil Twin vs Rogue AP", "content": "Evil Twin = واي فاي مزيف بنفس الـ SSID. Rogue AP = AP غير مصرح متصل بـ LAN الشركة كـ Backdoor يتخطى الفايروول."},
        {"title": "Bluesnarfing vs Bluejacking", "content": "Snarfing = Steal (سرقة بيانات مثل Contacts). Jacking = Junk messages (رسائل مزعجة غير مرغوبة)."},
        {"title": "Defense in Depth", "content": "طبقات حماية متعددة متداخلة (Physical, Perimeter, Network, Host, App, Data, Policies)، مش طبقة واحدة أبداً."},
        {"title": "DMZ Purpose & Rule", "content": "منطقة وسطى تستضيف السيرفرات العامة (Web, Email, DNS) والـ DMZ لا يبدأ اتصال حر للشبكة الداخلية."},
        {"title": "Zero Trust PE vs PEP", "content": "PE (Policy Engine) = العقل اللي يقيّم بـ Trust Algorithm. PEP (Enforcement Point) = العضلات اللي تنفذ وتنهي الاتصال."},
        {"title": "Deauth Fix vs Rogue AP Fix", "content": "منع Deauth: WPA3 + IEEE 802.11w (PMF). منع Rogue AP: تعطيل البورتات غير المستخدمة + IEEE 802.1X."},
        {"title": "Air-Gap vs VLANs", "content": "Air-Gapped = عزل فيزيائي تام بدون أي كابل أو وايرلس. Logical (VLANs) = عزل برمجي على نفس السويتش."}
    ],
    "memory_drills_html": """
    <div class="p-5 rounded-[var(--radius-card)] bg-paper-2 border border-cool/30 space-y-4 ar-block"><h3 class="text-lg font-bold text-cool flex items-center gap-2">إزاي تحفظ المحاضرة دي بسهولة؟ (<span class="en-inline">Memory Hacks &amp; Drills</span>)
        </h3>
        <div class="grid grid-cols-1 md:grid-cols-2 gap-4 text-xs sm:text-sm text-ink-2"><div class="p-4 rounded-[var(--radius-card)] bg-paper-3 border border-rule space-y-2"><strong class="text-accent block">1. شفرة الحمايات في الشبكات: <span class="en-inline">802.11w vs 802.1X</span></strong>
                <ul class="list-disc list-inside space-y-1">
                    <li><strong class="text-ok en-inline">WPA3 + IEEE 802.11w (PMF)</strong> → يوثّق إطارات الإدارة ويحمي من <span class="en-inline">Deauthentication</span>.</li>
                    <li><strong class="text-cool en-inline">IEEE 802.1X + Port Shutdown</strong> → يمنع توصيل <span class="en-inline">Rogue AP</span> بسويتش الشركة.</li>
                </ul>
            </div>
            <div class="p-4 rounded-[var(--radius-card)] bg-paper-3 border border-rule space-y-2"><strong class="text-ok block">2. خطوات عملية في 3 دقايق لتثبيت المحاضرة:</strong>
                <ul class="space-y-1.5">
                    <li>احفظ الـ 3 مبادئ بتاعت Zero Trust: <span class="en-inline">Verify Explicitly · Least Privilege (JIT/JEA) · Assume Breach</span>.</li>
                    <li>ارسم في دماغك مثلث الشبكة: <span class="en-inline">Internet → Firewall 1 → DMZ (Web/Email/DNS) → Firewall 2 → Internal LAN</span>.</li>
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
            "options": ["Policy Enforcement Point (PEP)", "Policy Engine (PE)", "CAM Table", "VLAN Tag"],
            "ans": "B",
            "explanation": "<strong class='en-inline'>Policy Engine (PE)</strong> هو العقل اللي يقيّم الإشارات ويقرر السماح أو الرفض، والـ <span class='en-inline'>PEP</span> هو العضلات اللي بتنفذ."
        },
        {
            "id": 16,
            "q": "In Zero Trust Architecture (ZTA), what is the main role of the Policy Enforcement Point (PEP)?",
            "options": [
                "It acts as the 'muscle' that intercepts requests, enforces the PE's decision, and monitors or terminates connections.",
                "It computes offline password hashes in a rainbow table.",
                "It floods switch CAM tables with fake MAC addresses.",
                "It grants implicit trust to any user inside the headquarters LAN."
            ],
            "ans": "A",
            "explanation": "الـ <strong class='en-inline'>PEP</strong> هو نقطة التنفيذ ('العضلات') اللي تعترض الطلب وتنفذ قرار الـ <span class='en-inline'>Policy Engine</span> وتراقب أو تقطع الاتصال (Slide 37)."
        },
        {
            "id": 17,
            "q": "In a traditional Cisco Ethernet switch, what happens to an idle entry in the CAM table after the aging timeout (typically 300 seconds)?",
            "options": [
                "It is permanently locked and cannot be overwritten.",
                "The entry expires and is removed from the CAM table so new addresses can be learned.",
                "The switch switches into WPA3 mode.",
                "The frame is encrypted with DES."
            ],
            "ans": "B",
            "explanation": "جدول الـ <span class='en-inline'>CAM</span> ديناميكي وسعته محدودة، وأي عنوان خامل لفترة (~300 ثانية) تنتهي صلاحيته ويتم حذفه (Slide 7)."
        },
        {
            "id": 18,
            "q": "Which rule applies to network traffic entering and leaving a Demilitarized Zone (DMZ)?",
            "options": [
                "External users can freely access the internal database directly without a firewall.",
                "External users reach the DMZ only on needed ports, and the DMZ cannot freely initiate connections to the internal network.",
                "The DMZ has higher trust than the internal network and bypasses all firewalls.",
                "Only Bluetooth devices can connect to the DMZ."
            ],
            "ans": "B",
            "explanation": "الـ <strong class='en-inline'>DMZ</strong> لا تستطيع بدء اتصالات حرة للشبكة الداخلية، والمستخدمون من الخارج يصلون للـ DMZ عبر البورتات المطلوبة فقط (Slide 32)."
        },
        {
            "id": 19,
            "q": "What are the three core principles of Zero Trust Architecture (ZTA) listed in Lecture 10?",
            "options": [
                "Implicit Trust, Flat Network, and Single Firewall",
                "Verify Explicitly, Least Privilege (JIT & JEA), and Assume Breach",
                "MAC Flooding, Evil Twin, and Deauthentication",
                "Air-Gap, CAM Flooding, and Plaintext DNS"
            ],
            "ans": "B",
            "explanation": "المبادئ الـ 3 للـ <strong class='en-inline'>ZTA</strong> هي: <span class='en-inline'>Verify Explicitly</span> و <span class='en-inline'>Least Privilege (JIT/JEA)</span> و <span class='en-inline'>Assume Breach</span> (Slide 34)."
        },
        {
            "id": 20,
            "q": "What operational trade-off is noted for Physically Isolated (Air-Gapped) networks?",
            "options": [
                "They allow effortless instant public web browsing.",
                "While highly secure with no physical links outside, data transfer is difficult and often relies on removable media which introduces its own risks.",
                "They require sharing one Wi-Fi SSID with guest cafes.",
                "They rely on IEEE 802.11 management frames."
            ],
            "ans": "B",
            "explanation": "الشبكة المعزولة فيزيائياً (<span class='en-inline'>Air-Gapped</span>) عالية الأمان لكن نقل البيانات إليها صعب وغالباً يعتمد على وسائط محمولة (<span class='en-inline'>Removable media</span>) لها مخاطرها الخاصة (Slide 29)."
        }
    ]
}
