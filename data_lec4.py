# -*- coding: utf-8 -*-

LEC4_DATA = {
    "id": "lec4",
    "number": 4,
    "short_label": "Auth",
    "title": "User Authentication",
    "instructor": "Dr. Alshaimaa Abo-alian",
    "faculty": "Faculty of Computer & Information Sciences, Ain Shams University",
    "badge": "L4: Passwords, Protocols, Tokens & Biometrics",
    "summary_html": """
    <div class="space-y-6 ar-block"><!-- Exam Hotspots Banner -->
        <div class="p-5 rounded-[var(--radius-card)] bg-paper-2 border border-accent/50"><h3 class="text-lg font-bold text-accent mb-2 flex items-center gap-2">توقعات الامتحان ونقاط التركيز (<span class="en-inline">Exam Hotspots — L4</span>)
            </h3>
            <ul class="list-disc list-inside space-y-1.5 text-xs sm:text-sm text-ink-2">
                <li><strong>مسألة حساب وقت الـ Brute-Force ومساحة <span class="en-inline">Precomputed Table</span> و <span class="en-inline">Rainbow Tables</span> (امتحان 2025 Q3 — 11 درجة و 2024 Q2 — 10 درجات طبق الأصل من Slide 19!):</strong> حساب <span class="en-inline">N^L / Rate</span> و <span class="en-inline">N^L × bytes/entry</span>، فكرة <span class="en-inline">Rainbow Tables (TMTO)</span>، وأهم طرق الحماية (<span class="en-inline">Salting, Key-Stretching, Password Length</span>).</li>
                <li><strong>هجمات كلمات المرور الـ 8 (Slides 20–26 — 2026 Q1.5 &amp; 2024 Q1.9):</strong> التمييز بين <span class="en-inline">Password Spraying</span> (باسورد شائع على حسابات كثيرة لتفادي القفل)، <span class="en-inline">Brute-Force (Specific Account)</span>، <span class="en-inline">Offline Dictionary</span>، و<span class="en-inline">Credential Stuffing</span>.</li>
                <li><strong>عوامل المصادقة والقياسات الحيوية (<span class="en-inline">Biometrics &amp; Tokens</span>):</strong> <span class="en-inline">Knowledge / Possession / Inherence (Static vs Dynamic)</span> (2024 Q1.8)، والـ <span class="en-inline">TOTP vs HOTP</span> والـ <span class="en-inline">FAR / FRR / EER</span>.</li>
                <li><strong>تنبيه هام (مش علينا):</strong> مواضيع <span class="en-inline">Kerberos (AS/TGS/TGT)</span>، و<span class="en-inline">Suppress-Replay</span>، و<span class="en-inline">Needham-Schroeder (KDC)</span>، ومسائل تحليل بروتوكولات المصادقة و<span class="en-inline">TVPs / Sequence Numbers</span> غير موجودة في سلايدات <span class="en-inline">L4</span> الحالية (<strong class="text-bad">مش علينا</strong>).</li>
            </ul>
        </div>

        <!-- Section 1: Foundations & 3 Factors -->
        <div class="p-5 rounded-[var(--radius-card)] bg-paper-2 border border-rule"><h3 class="text-xl font-bold text-cool mb-3 flex items-center gap-2">1. أساسيات المصادقة وعوامل التحقق الـ 3 (<span class="en-inline">Authentication Factors</span>)
            </h3>
            <p class="text-xs sm:text-sm text-ink-2 mb-3">
                الـ <strong class="en-inline text-cool">User Authentication</strong> (أو <span class="en-inline">Entity Authentication</span>) هي خط الدفاع الأول، وعليها بيتبني الـ <span class="en-inline">Access Control</span> والـ <span class="en-inline">Accountability</span>. في الـ <span class="en-inline">Mutual Authentication</span> الطرفين بيثبتوا هويتهم لبعض (زي البنك بشهادة <span class="en-inline">TLS</span> والعميل بالباسورد).
            </p>
            <div class="grid grid-cols-1 md:grid-cols-3 gap-3 text-xs text-ink-2"><div class="p-3 bg-cool-soft rounded border border-cool/40"><strong class="text-cool block mb-1">1. <span class="en-inline">Knowledge</span> (حاجة تعرفها)</strong>
                    <span class="en-inline text-cool text-[11px] block mb-1">Something You Know</span>
                    <span class="en-inline">Passwords, PINs, Passphrases</span>. أرخص وأشهر نوع لكنه الأضعف لوحده.
                </div>
                <div class="p-3 bg-ok-soft rounded border border-ok/40"><strong class="text-ok block mb-1">2. <span class="en-inline">Possession</span> (حاجة معاك)</strong>
                    <span class="en-inline text-ok text-[11px] block mb-1">Something You Have</span>
                    <span class="en-inline">Smart Cards, USB Tokens, OTP Apps</span>. محتاج سرقة فيزيائية عشان يخترق.
                </div>
                <div class="p-3 bg-cool-soft rounded border border-cool/40"><strong class="text-cool block mb-1">3. <span class="en-inline">Inherence</span> (صفة فيك)</strong>
                    <span class="en-inline text-cool text-[11px] block mb-1">Something You Are / Do</span>
                    <span class="en-inline">Static Physiological</span> (بصمة، عين، وجه) أو <span class="en-inline">Dynamic Behavioral</span> (صوت، إيقاع الكتابة <span class="en-inline">Keystroke</span>، مشية).
                </div>
            </div>
            <div class="mt-3 p-3 bg-accent-soft border border-accent/40 rounded text-xs text-ink-2"><strong class="text-accent">قاعدة <span class="en-inline">MFA (Multi-Factor Authentication)</span>:</strong> لازم عاملين من <strong>فئتين مختلفتين</strong>! (باسورد + سؤال أمان = × نفس الفئة؛ باسورد + OTP Token =  <span class="en-inline">MFA</span>).
            </div>
            <figure class="concept-fig mt-4 max-w-2xl mx-auto">
                <img src="assets/lec4/l4_factors.webp" alt="3 Authentication Factors" loading="lazy" />
                <figcaption><span>مقارنة عوامل المصادقة الثلاثة (Knowledge / Possession / Inherence)</span><span class="font-mono text-cool">Zoom</span></figcaption>
            </figure>
        </div>

        <!-- Section 2: Password Storage & Precomputed Tables -->
        <div class="p-5 rounded-[var(--radius-card)] bg-paper-2 border border-rule"><h3 class="text-xl font-bold text-cool mb-3 flex items-center gap-2">2. تخزين كلمات المرور وخطر <span class="en-inline">Rainbow Tables</span>
            </h3>
            <div class="grid grid-cols-1 md:grid-cols-3 gap-3 text-xs text-ink-2 mb-4"><div class="p-3 bg-bad-soft border border-bad/40 rounded"><strong class="text-bad block">× 1. <span class="en-inline">Encryption: E(K, P)</span></strong>
                    عيبها القاتل: لازم تخزن مفتاح فك التشفير <span class="en-inline">K</span> على نفس السيستم؛ لو المخترق سرق الـ DB هيسرق <span class="en-inline">K</span> ويفك كل الباسوردات!
                </div>
                <div class="p-3 bg-accent-soft border border-accent/40 rounded"><strong class="text-accent block">Note: 2. <span class="en-inline">Hashing: H(P)</span></strong>
                    دالة اتجاه واحد لا تُفك. لكن عيبها: نفس الباسورد يطلع نفس الهاش → عرضة لـ <span class="en-inline">Precomputed &amp; Rainbow Tables</span>.
                </div>
                <div class="p-3 bg-ok-soft border border-ok/40 rounded"><strong class="text-ok block"> 3. <span class="en-inline">Salted Hash: Salt || H(P || Salt)</span></strong>
                    أفضل حل: بنضيف قيمة عشوائية فريدة (<span class="en-inline">Salt</span>) لكل مستخدم قبل الهاش. بيدمر الـ <span class="en-inline">Rainbow Tables</span> تماماً!
                </div>
            </div>
            <div class="p-4 bg-paper-3 border border-cool/30 rounded-[var(--radius-card)] text-xs sm:text-sm text-ink-2 space-y-2"><strong class="text-cool block">معادلة حساب مساحة <span class="en-inline">Precomputed Table</span> (فاينال 2025):</strong>
                <div class="math-box text-ok" dir="ltr">$$\\text{Total Storage} = N^{L} \\times (\\text{Password Bytes} + \\text{Hash Bytes})$$
                    <div class="text-[11px] text-muted mt-1">where \\(N\\) = Charset Size, \\(L\\) = Password Length</div>
                </div>
                <p>ولتقليل المساحة المهاجم بيستخدم <strong class="en-inline">Rainbow Tables</strong> (سلاسل <span class="en-inline">Hash + Reduction Function</span> وتخزين البداية \\(P_0\\) والنهاية \\(P_m\\) فقط — <span class="en-inline">Time-Memory Tradeoff</span>).</p>
            </div>
            <figure class="concept-fig mt-4 max-w-xl mx-auto">
                <img src="assets/lec4/l4_rainbow.webp" alt="Precomputed Hash & Rainbow Table" loading="lazy" />
                <figcaption><span>فكرة الجداول المحسوبة مسبقاً و Rainbow Tables (Time-Memory Tradeoff)</span><span class="font-mono text-cool">Zoom</span></figcaption>
            </figure>
        </div>

        <!-- Section 3: 8 Password Attacks & Bloom Filter -->
        <div class="p-5 rounded-[var(--radius-card)] bg-paper-2 border border-rule"><h3 class="text-xl font-bold text-cool mb-3 flex items-center gap-2">3. الـ 8 هجمات على الباسورد والـ <span class="en-inline">Bloom Filter</span>
            </h3>
            <div class="grid grid-cols-1 sm:grid-cols-2 gap-2.5 text-xs text-ink-2 mb-3"><div class="p-2.5 bg-paper-3 rounded border border-rule-2"><strong>1. <span class="en-inline">Offline Dictionary</span>:</strong> سرقة ملف الهاشات وتجربة قواميس كلمات أوفلاين بالـ GPU بدون قفل حساب.</div>
                <div class="p-2.5 bg-paper-3 rounded border border-rule-2"><strong>2. <span class="en-inline">Brute-Force</span>:</strong> تجربة كل الاحتمالات على حساب واحد أونلاين (الحل: <span class="en-inline">Account Lockout ≤ 5</span>).</div>
                <div class="p-2.5 bg-paper-3 rounded border border-rule-2"><strong>3. <span class="en-inline">Password Spraying</span>:</strong> تجربة باسوردين شائعين على آلاف الحسابات عشان تتفادى الـ <span class="en-inline">Lockout</span>!</div>
                <div class="p-2.5 bg-paper-3 rounded border border-rule-2"><strong>4. <span class="en-inline">Guessing</span>:</strong> تخمين من معلومات الضحية الشخصية (تاريخ ميلاد، اسم حيوان أليف).</div>
                <div class="p-2.5 bg-paper-3 rounded border border-rule-2"><strong>5. <span class="en-inline">Computer Hijacking</span>:</strong> استغلال جهاز مفتوح نساه صاحبه بدون قفل شاشة (<span class="en-inline">Auto-logout</span>).</div>
                <div class="p-2.5 bg-paper-3 rounded border border-rule-2"><strong>6. <span class="en-inline">User Mistakes</span>:</strong> كتابة الباسورد على ورقة أو ترك الـ <span class="en-inline">Defaults</span>.</div>
                <div class="p-2.5 bg-paper-3 rounded border border-rule-2"><strong>7. <span class="en-inline">Credential Stuffing</span>:</strong> إعادة استخدام يوزر وباسورد مسربين من موقع قديم على مواقع تانية.</div>
                <div class="p-2.5 bg-paper-3 rounded border border-rule-2"><strong>8. <span class="en-inline">Eavesdropping</span>:</strong> التنصت على الباسورد على الشبكة (الحل: <span class="en-inline">TLS, OTP, Challenge-Response</span>).</div>
            </div>
            <div class="p-3 bg-ok-soft border border-ok/40 rounded text-xs text-ink-2"><strong class="text-ok"><span class="en-inline">Proactive Checking &amp; Bloom Filter</span>:</strong> بنية بيانات احتمالية سريعة لفحص هل الباسورد المختار موجود ضمن قائمة الباسوردات المخترقة أم لا — وتتميز بـ <strong class="en-inline">Zero False Negatives</strong> (مستحيل تعدي باسورد مخترق).
            </div>
            <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3 mt-4"><figure class="concept-fig">
                    <img src="assets/lec4/l4_offline_dict.webp" alt="Offline Dictionary Attack" loading="lazy" />
                    <figcaption><span>Offline Dictionary</span><span class="font-mono text-cool">Zoom</span></figcaption>
                </figure>
                <figure class="concept-fig">
                    <img src="assets/lec4/l4_bruteforce.webp" alt="Brute-Force Attack" loading="lazy" />
                    <figcaption><span>Brute-Force</span><span class="font-mono text-cool">Zoom</span></figcaption>
                </figure>
                <figure class="concept-fig">
                    <img src="assets/lec4/l4_spraying.webp" alt="Password Spraying" loading="lazy" />
                    <figcaption><span>Password Spraying</span><span class="font-mono text-cool">Zoom</span></figcaption>
                </figure>
                <figure class="concept-fig">
                    <img src="assets/lec4/l4_guessing.webp" alt="Password Guessing" loading="lazy" />
                    <figcaption><span>Guessing (2025 Top)</span><span class="font-mono text-cool">Zoom</span></figcaption>
                </figure>
            </div>
        </div>

        <!-- Section 4: Out-of-Syllabus Scope Clarification -->
        <div class="p-5 rounded-[var(--radius-card)] bg-paper-2 border border-bad/40"><h3 class="text-xl font-bold text-bad mb-2 flex items-center gap-2">4. حدود المنهج في المحاضرة 4 (<span class="en-inline">What is NOT in L4 Slides — مش علينا</span>)
            </h3>
            <p class="text-xs text-ink-2">
                تكتفي سلايدات <span class="en-inline">L4</span> الحالية بالأساسيات (الفرق بين <span class="en-inline">One-way vs. Mutual Authentication</span> في Slide 3، وذكر اسم <span class="en-inline">Challenge-response protocols</span> فقط ضمن حلول <span class="en-inline">Eavesdropping</span> في Slide 26). أما مواضيع المنهج القديم/الامتحانات السابقة مثل <strong class="en-inline text-bad">Kerberos، Suppress-Replay، Needham-Schroeder (KDC)، Time-Variant Parameters (TVPs)، وتحليل البروتوكولات وSequence Numbers</strong> فغير موجودة في سلايدات المحاضرة (<strong class="text-bad">مش علينا</strong>).
            </p>
        </div>

        <!-- Section 5: Tokens & Biometrics -->
        <div class="p-5 rounded-[var(--radius-card)] bg-paper-2 border border-rule"><h3 class="text-xl font-bold text-cool mb-3 flex items-center gap-2">5. التوكنز (<span class="en-inline">TOTP vs. HOTP</span>) والقياسات الحيوية (<span class="en-inline">Biometrics</span>)
            </h3>
            <div class="grid grid-cols-1 md:grid-cols-2 gap-4 text-xs text-ink-2"><div class="p-3 bg-paper-3 rounded border border-rule-2 space-y-1.5"><strong class="text-ink block"><span class="en-inline">TOTP vs. HOTP</span>:</strong>
                    <div>• <strong class="text-cool en-inline">TOTP (RFC 6238):</strong> يعتمد على الوقت (يتغير تلقائياً كل 30–60 ثانية): <span class="en-inline font-mono">HMAC(K, floor(time/interval))</span>.</div>
                    <div>• <strong class="text-cool en-inline">HOTP (RFC 4226):</strong> يعتمد على الحدث/العداد (يتغير لما تدوس زر التوكن): <span class="en-inline font-mono">HMAC(K, counter)</span>.</div>
                </div>
                <div class="p-3 bg-paper-3 rounded border border-rule-2 space-y-1.5"><strong class="text-ink block"><span class="en-inline">Biometrics: FAR, FRR, CER/EER</span>:</strong>
                    <div>• <span class="en-inline">Verification (1:1)</span>: التحقق من هوية مدّعاة vs <span class="en-inline">Identification (1:N)</span>: البحث في قاعدة البيانات كلها.</div>
                    <div>• <strong class="text-bad en-inline">FAR (False Acceptance Rate):</strong> قبول الدخلاء بالخطأ (خطر أمني).</div>
                    <div>• <strong class="text-accent en-inline">FRR (False Rejection Rate):</strong> رفض المستخدم الشرعي بالخطأ (مشكلة إزعاج/Usability).</div>
                    <div>• <strong class="text-cool en-inline">EER / CER:</strong> نقطة التساوي <span class="en-inline">FAR = FRR</span> — كل ما قلت، النظام أدق! (رفع الـ Threshold يقلل <span class="en-inline">FAR</span> ويرفع <span class="en-inline">FRR</span>).</div>
                </div>
            </div>
            <div class="grid grid-cols-1 md:grid-cols-3 gap-3 mt-4"><figure class="concept-fig">
                    <img src="assets/lec4/l4_tokens.webp" alt="Hardware and Software Tokens" loading="lazy" />
                    <figcaption><span>أمثلة Hardware &amp; Software Tokens</span><span class="font-mono text-cool">Zoom</span></figcaption>
                </figure>
                <figure class="concept-fig">
                    <img src="assets/lec4/l4_totp_hotp.webp" alt="TOTP vs HOTP" loading="lazy" />
                    <figcaption><span>الفرق بين TOTP و HOTP</span><span class="font-mono text-cool">Zoom</span></figcaption>
                </figure>
                <figure class="concept-fig">
                    <img src="assets/lec4/l4_biometrics_far_frr.webp" alt="FAR FRR EER Curve" loading="lazy" />
                    <figcaption><span>منحنى FAR و FRR ونقطة EER/CER</span><span class="font-mono text-cool">Zoom</span></figcaption>
                </figure>
            </div>
        </div>
    </div>
    """,
    "memory_aids": [
        {"title": "3 Authentication Factors", "content": "Knowledge (تعرفه: باسورد/PIN) | Possession (معاك: توكن/كارت) | Inherence (فيك: بصمة/صوت)."},
        {"title": "MFA Rule", "content": "لازم عاملين من فئتين مختلفتين! Password + Security Question مش MFA (الاتنين Knowledge)."},
        {"title": "Password Storage (E vs H vs Salt)", "content": "Encryption: مفتاح K بيتخزن مع الداتا × | Hash: Rainbow tables × | Salted Hash: Salt عشوائي لكل يوزر ."},
        {"title": "Spraying vs Stuffing vs Brute Force", "content": "Brute Force: احتمالات كتير على حساب واحد | Spraying: باسوردات شائعة على حسابات كتير (يفلت من Lockout) | Stuffing: تسريبات قديمة على مواقع تانية."},
        {"title": "TOTP vs HOTP", "content": "T = Time (وقت 30-60 ثانية، ساعة) | H = HMAC Counter / Event (دوسة زر، عداد)."},
        {"title": "FAR vs FRR vs EER", "content": "FAR = قبلت حرامي (خطر أمني) | FRR = رفضت صاحب البيت (إزعاج) | EER = نقطة التقاطع FAR = FRR (الأقل أفضل)."},
        {"title": "Weak Password Shortcuts (Slide 10)", "content": "Common words | LeetSpeak (p@55w0rd) | Predictable (123456) | Personal info | Mnemonics (mlcrc)."},
        {"title": "Verification (1:1) vs Identification (1:N)", "content": "Verification (1:1) = هل ده فلان فعلاً؟ Identification (1:N) = بحث في كل القاعدة لمعرفة هوية الشخص."}
    ],
    "memory_drills_html": """
    <div class="p-5 rounded-[var(--radius-card)] bg-paper-2 border border-cool/30 space-y-4 ar-block"><h3 class="text-lg font-bold text-cool flex items-center gap-2">إزاي تحفظ المحاضرة دي بسهولة؟ (<span class="en-inline">Memory Hacks &amp; Drills</span>)
        </h3>
        <div class="grid grid-cols-1 md:grid-cols-2 gap-4 text-xs sm:text-sm text-ink-2"><div class="p-4 rounded-[var(--radius-card)] bg-paper-3 border border-rule space-y-2"><strong class="text-accent block">1. افتكرها بجملة: "الـ Salt بيبوظ الرينبو، والـ Spray بيرش على الكل"</strong>
                <ul class="list-disc list-inside space-y-1">
                    <li><strong><span class="en-inline">Salting</span>:</strong> بيخلّي نفس الباسورد يطلع هاش مختلف عند كل يوزر → الـ <span class="en-inline">Rainbow Table</span> تبقى عديمة الفائدة.</li>
                    <li><strong><span class="en-inline">FAR vs FRR</span>:</strong> حرف <strong>A</strong> = <span class="en-inline">Accept</span> (حرامي دخل)؛ حرف <strong>R</strong> = <span class="en-inline">Reject</span> (صاحب البيت اتطرد).</li>
                </ul>
            </div>
            <div class="p-4 rounded-[var(--radius-card)] bg-paper-3 border border-rule space-y-2"><strong class="text-ok block">2. خطوات عملية في 3 دقايق لتثبيت المحاضرة:</strong>
                <ul class="space-y-1.5">
                    <li>احسب بإيدك: <span class="en-inline">95⁸ × (8 + 64) bytes ÷ 1024⁴ ≈ 434,432 TB</span> (مثال Slide 19) و <span class="en-inline">62⁸ × (8 + 32) bytes ≈ 8.73 PB</span> (فاينال 2025).</li>
                    <li>راجع الـ 8 Password Attacks و <span class="en-inline">Proactive Checking (Bloom Filter)</span> و <span class="en-inline">TOTP/HOTP</span>.</li>
                </ul>
            </div>
        </div>
    </div>
    """,
    "problems_html": r"""
    <div class="space-y-6">
        <div class="p-4 rounded-[var(--radius-card)] bg-cool-soft border border-cool/40 flex flex-col sm:flex-row sm:items-center justify-between gap-2">
            <div>
                <h3 class="text-lg font-bold text-ink">مسائل الفاينال المقررة في المحاضرة 4 خطوة بخطوة (L4 Slide 19 Pattern)</h3>
                <p class="ar-block text-xs text-ink-2">حساب وقت الـ Brute-Force ومساحة Precomputed Tables + تأثير الـ Salt و Rainbow Tables.</p>
            </div>
            <span class="px-3 py-1 rounded-[var(--radius-chip)] bg-cool text-accent-ink text-xs font-bold shrink-0">Slide 19 Exam Pattern</span>
        </div>

        <!-- Problem 1: Precomputed Table Storage & Brute-Force Time -->
        <div class="p-5 rounded-[var(--radius-card)] bg-paper-2 border border-rule space-y-4">
            <div class="flex items-center justify-between flex-wrap gap-2 border-b border-rule pb-3">
                <h4 class="text-base font-bold text-cool">1. مسائل حساب مساحة Precomputed Table ووقت الـ Brute-Force — Final 2025 Q3 &amp; 2024 Q2</h4>
                <span class="text-xs px-2.5 py-0.5 rounded bg-cool-soft text-cool border border-cool/30">10–11 Marks Pattern (L4 Slide 19)</span>
            </div>
            <p class="ar-block text-xs sm:text-sm text-ink-2">
                <strong>القاعدة الذهبية:</strong> عدد الاحتمالات \(K = N^{L}\). وقت الـ Brute-Force \(= \frac{K}{\text{Rate}}\). مساحة الجدول حسب <span class="en-inline">Slide 19</span> \(= K \times (\text{Password bytes} + \text{Hash bytes})\).
            </p>
            <div class="grid grid-cols-1 md:grid-cols-2 gap-4 text-xs sm:text-sm">
                <div class="math-box space-y-2" dir="ltr">
                    <div class="text-cool font-bold">Pattern A (Final 2025 Q3): \(N=62,\; L=8,\; \text{SHA-256}\)</div>
                    <div class="text-ink">$$K = 62^{8} \approx 2.1834 \times 10^{14},\quad \text{Entry} = 8 + 32 = 40\text{ B}$$</div>
                    <div class="text-ok font-bold">$$\text{Total} = 62^{8} \times 40 \approx 8.73\text{ PB } (7{,}943\text{ TB binary})$$</div>
                </div>
                <div class="math-box space-y-2" dir="ltr">
                    <div class="text-accent font-bold">Pattern B (Final 2024 Q2 / L4 Slide 19): \(N=95,\; L=8,\; \text{SHA-512},\; 10^6\text{/s}\)</div>
                    <div class="text-ink">$$\text{Max Time} = \frac{95^{8}}{10^{6}} \approx 6.6342 \times 10^{9}\text{ s} \approx \mathbf{210.37\text{ years}}$$</div>
                    <div class="text-ok font-bold">$$\text{DB Size} = 95^{8} \times (8 + 64) = 95^{8} \times 72 \approx \mathbf{434{,}432\text{ TB}}\; (\text{binary TiB})$$</div>
                    <div class="text-[11px] text-muted">Decimal (72B): 477,663 TB | Hash only (64B): 424,589 TB dec.</div>
                </div>
            </div>
            <div class="p-3 rounded bg-paper-3 border border-rule text-xs text-ink-2 ar-block">
                <strong>تأثير الـ Salt (حتى لو 10-bit أو 120-bit):</strong> يولّد \(2^{s}\) قيمة هاش مختلفة لنفس الباسورد \(\implies\) يجعل الـ Rainbow Table غير مجدية. (طرق الحماية في Slide 17: كلمات مرور أطول، خوارزميات هاش أبطأ Key Stretching، و Salt كبير وفريد).
            </div>
        </div>

        <!-- Note about removed protocol problems -->
        <div class="p-4 rounded-[var(--radius-card)] bg-bad-soft border border-bad/40 text-xs sm:text-sm ar-block space-y-1">
            <strong class="text-bad block">تنبيه: مسائل البروتوكولات في الامتحانات السابقة (مش علينا)</strong>
            <p class="text-ink-2 text-xs">
                مسائل بروتوكولات المصادقة (<span class="en-inline">2025 Q2 Asymmetric Protocol + Sequence Numbers</span>، <span class="en-inline">2024 Q3 Needham-Schroeder KDC</span>، و <span class="en-inline">2023 Q5 Asymmetric Protocol</span>) غير موجودة في سلايدات المحاضرة 4 الحالية (<strong class="text-bad">مش علينا</strong>).
            </p>
        </div>
    </div>
    """,
    "mcqs": [
        {
            "id": 1,
            "q": "User Authentication is described as the first line of defense and forms the basis for which two security functions?",
            "options": [
                "Encryption and Compression",
                "Access Control and Accountability",
                "Threat Detection and Incident Response",
                "Patch Management and Vulnerability Scanning"
            ],
            "ans": "B",
            "explanation": "الـ <span class='en-inline'>Authentication</span> هي الأساس الذي يُبنى عليه الـ <strong class='en-inline'>Access Control</strong> (تحديد الصلاحيات) والـ <strong class='en-inline'>Accountability</strong> (تتبع السجلات)."
        },
        {
            "id": 2,
            "q": "In which authentication scenario does a bank server present a TLS certificate to a customer's browser AND the customer logs in with a password?",
            "options": [
                "Single-Factor Authentication",
                "Role-Based Authentication",
                "Mutual Authentication",
                "Delegation-Based Authentication"
            ],
            "ans": "C",
            "explanation": "لما الطرفين يثبتوا هويتهم لبعض (السيرفر للعميل والعميل للسيرفر) ده اسمه <strong class='en-inline'>Mutual Authentication</strong>."
        },
        {
            "id": 3,
            "q": "A user's fingerprint scan is classified under which authentication factor category?",
            "options": ["Knowledge (Something you know)", "Possession (Something you have)", "Inherence (Something you are)", "Delegation (Something you grant)"],
            "ans": "C",
            "explanation": "البصمة والقياسات الحيوية تقع تحت عامل <strong class='en-inline'>Inherence (Something you are)</strong>."
        },
        {
            "id": 4,
            "q": "Which combination correctly represents true Multi-Factor Authentication (MFA)?",
            "options": [
                "Password + Security Question",
                "PIN + Mother's maiden name",
                "Password (Knowledge) + Hardware OTP Token (Possession)",
                "Fingerprint + Iris scan"
            ],
            "ans": "C",
            "explanation": "الـ <span class='en-inline'>MFA</span> يشترط عاملين من فئتين مختلفتين: باسورد (<span class='en-inline'>Knowledge</span>) + توكن (<span class='en-inline'>Possession</span>)."
        },
        {
            "id": 5,
            "q": "Why is password storage using ENCRYPTION alone considered flawed?",
            "options": [
                "Encrypted passwords cannot be compared against user input.",
                "The secret decryption key must also be stored on the same system, so compromising the system compromises all passwords.",
                "Encryption algorithms are too slow for real-time login verification.",
                "Encrypted passwords are always longer than the original password, wasting storage."
            ],
            "ans": "B",
            "explanation": "لأن مفتاح فك التشفير <span class='en-inline'>K</span> لازم يكون متخزن على السيستم؛ لو المهاجم قرأ قاعدة البيانات غالباً هيوصل لـ <span class='en-inline'>K</span> ويفك كل الباسوردات."
        },
        {
            "id": 6,
            "q": "What problem with simple password hashing (without salting) makes it vulnerable to precomputed database attacks?",
            "options": [
                "Hash functions are reversible by design.",
                "The same password always produces the same hash, enabling rainbow table lookups.",
                "Hash functions are too slow for password verification.",
                "Hash outputs are too short and easily guessable."
            ],
            "ans": "B",
            "explanation": "بدون <span class='en-inline'>Salt</span>، نفس الباسورد دايماً بيطلع نفس الهاش، فالمهاجم يقدر يستخدم <span class='en-inline'>Rainbow Tables</span> جاهزة."
        },
        {
            "id": 7,
            "q": "What is the purpose of adding a 'Salt' to a password before hashing it?",
            "options": [
                "To increase the password length making brute force harder.",
                "To add a symmetric encryption layer on top of the hash.",
                "To append a unique random string per user, ensuring identical passwords produce different hashes and defeating precomputed tables.",
                "To reduce the hash output size for faster lookups."
            ],
            "ans": "C",
            "explanation": "الـ <span class='en-inline'>Salt</span> قيمة عشوائية فريدة لكل مستخدم بتخلي الباسوردات المتطابقة تطلع هاشات مختلفة تماماً، وده بيفشل الـ <span class='en-inline'>Rainbow Tables</span>."
        },
        {
            "id": 8,
            "q": "An attacker steals an organization's password hash database and runs it against a dictionary of millions of words using GPU clusters. This is called:",
            "options": [
                "Password Spraying",
                "Credential Stuffing",
                "Offline Dictionary Attack",
                "Eavesdropping"
            ],
            "ans": "C",
            "explanation": "تجربة قاموس كلمات على ملف هاشات مسروق بعيداً عن السيرفر وقيود الـ Lockout اسمها <strong class='en-inline'>Offline Dictionary Attack</strong>."
        },
        {
            "id": 9,
            "q": "Why does 'Password Spraying' avoid triggering account lockout policies?",
            "options": [
                "It uses zero-day exploits to bypass the lockout mechanism directly.",
                "It uses only encrypted traffic so the server cannot see the password attempts.",
                "It tests only a few common passwords per account, spreading the attack across many accounts to stay under lockout thresholds.",
                "It disables the account lockout service remotely before the attack."
            ],
            "ans": "C",
            "explanation": "<span class='en-inline'>Password Spraying</span> بيجرب باسورد واحد أو اتنين بس على حسابات كتير جداً، فمبيوصلش لحد القفل (<span class='en-inline'>Lockout threshold</span>) لأي حساب."
        },
        {
            "id": 10,
            "q": "An attacker replays username/password pairs obtained from a previous data breach at a different website, exploiting password reuse. This attack is known as:",
            "options": [
                "Brute Force Attack",
                "Guessing Attack",
                "Credential Stuffing",
                "Offline Dictionary Attack"
            ],
            "ans": "C",
            "explanation": "إعادة تجربة يوزر وباسورد مسربين من موقع على مواقع تانية اسمها <strong class='en-inline'>Credential Stuffing</strong>."
        },
        {
            "id": 11,
            "q": "What is a Bloom Filter used for in the context of password security?",
            "options": [
                "Encrypting passwords using a bloom hashing scheme.",
                "An efficient probabilistic check for whether a new password matches known compromised passwords, with zero false negatives.",
                "A salt generation algorithm for password hashing.",
                "A visual CAPTCHA mechanism to prevent automated login attempts."
            ],
            "ans": "B",
            "explanation": "الـ <span class='en-inline'>Bloom Filter</span> بيفحص بكفاءة عالية هل الباسورد موجود في قائمة الباسوردات المسربة، مع <strong class='en-inline'>Zero False Negatives</strong>."
        },
        {
            "id": 12,
            "q": "What distinguishes TOTP from HOTP?",
            "options": [
                "TOTP uses RSA key pairs; HOTP uses symmetric AES keys.",
                "TOTP codes change automatically every 30-60 seconds; HOTP codes change only when triggered by an event (counter increment).",
                "TOTP is used only for server authentication; HOTP is for client authentication.",
                "TOTP stores the OTP in the cloud; HOTP stores it on the device."
            ],
            "ans": "B",
            "explanation": "<span class='en-inline'>TOTP</span> يعتمد على الوقت (يتغير كل 30-60 ثانية)، أما <span class='en-inline'>HOTP</span> فيعتمد على العداد/الحدث (يتغير عند الضغط على الزر)."
        },
        {
            "id": 13,
            "q": "What formula does TOTP use to generate its one-time password?",
            "options": [
                "TOTP = SHA256(UserID + Timestamp)",
                "TOTP = HMAC(K, floor(UnixTime / TimeInterval))",
                "TOTP = AES(PrivateKey, CurrentSecond)",
                "TOTP = MD5(UserPassword + Salt + Counter)"
            ],
            "ans": "B",
            "explanation": "معادلة <span class='en-inline'>TOTP</span> هي <span class='en-inline'>HMAC(K, floor(UnixTime / TimeInterval))</span>."
        },
        {
            "id": 14,
            "q": "What does FAR (False Acceptance Rate) measure in a biometric system?",
            "options": [
                "The percentage of legitimate users incorrectly rejected by the system.",
                "The percentage of impostors who are incorrectly accepted as authentic users.",
                "The speed at which the biometric sensor captures fingerprints.",
                "The number of users that can be enrolled in the biometric database."
            ],
            "ans": "B",
            "explanation": "<span class='en-inline'>FAR</span> يقيس نسبة الدخلاء (<span class='en-inline'>Impostors</span>) اللي النظام قبلهم بالغلط (خطر أمني)."
        },
        {
            "id": 15,
            "q": "What does FRR (False Rejection Rate) measure in a biometric system?",
            "options": [
                "The percentage of impostors incorrectly accepted as genuine.",
                "The percentage of genuine users incorrectly rejected and denied access.",
                "The rate at which biometric templates expire from the database.",
                "The accuracy of the sensor hardware in capturing biometric data."
            ],
            "ans": "B",
            "explanation": "<span class='en-inline'>FRR</span> يقيس نسبة المستخدمين الشرعيين اللي النظام رفضهم بالغلط (مشكلة <span class='en-inline'>Usability</span>)."
        },
        {
            "id": 16,
            "q": "What does the EER (Equal Error Rate) or CER (Crossover Error Rate) represent?",
            "options": [
                "The highest possible FAR value achievable by the system.",
                "The threshold point at which the False Acceptance Rate equals the False Rejection Rate, representing overall accuracy.",
                "The error introduced by clock drift in TOTP systems.",
                "The minimum number of enrollment scans required for a biometric system."
            ],
            "ans": "B",
            "explanation": "<span class='en-inline'>EER/CER</span> هي نقطة التوازن اللي بيتساوى عندها <span class='en-inline'>FAR = FRR</span>، وكل ما كانت أقل كان النظام أدق."
        },
        {
            "id": 17,
            "q": "If a biometric system's threshold is increased (more strict matching required), how does this affect FAR and FRR?",
            "options": [
                "Both FAR and FRR increase.",
                "FAR decreases (more secure) but FRR increases (more legitimate rejections).",
                "FAR increases and FRR decreases.",
                "Both FAR and FRR decrease simultaneously."
            ],
            "ans": "B",
            "explanation": "تشديد الـ <span class='en-inline'>Threshold</span> يقلل دخول الدخلاء (<span class='en-inline'>FAR ↓</span>) لكنه يزود رفض الشرعيين (<span class='en-inline'>FRR ↑</span>)."
        },
        {
            "id": 18,
            "q": "Which biometric modality is classified as 'static physiological'?",
            "options": [
                "Keystroke dynamics",
                "Gait analysis",
                "Voice pattern recognition",
                "Iris pattern scan"
            ],
            "ans": "D",
            "explanation": "قزحية العين (<span class='en-inline'>Iris</span>) وبصمة الإصبع والشبكية خصائص جسدية ثابتة (<span class='en-inline'>Static Physiological</span>)."
        },
        {
            "id": 19,
            "q": "What is the difference between biometric Verification (1:1) and biometric Identification (1:N)?",
            "options": [
                "Verification is used for criminals; Identification is for employees.",
                "Verification compares claimed identity against their own template (1:1). Identification compares against the entire database to find who it is (1:N).",
                "Verification uses fingerprints; Identification uses iris scans.",
                "They are the same process with different terminology."
            ],
            "ans": "B",
            "explanation": "<span class='en-inline'>Verification (1:1)</span> بتأكد هل ده فلان فعلاً؟ أما <span class='en-inline'>Identification (1:N)</span> بتدور في القاعدة كلها عشان تعرف الشخص ده مين."
        },
        {
            "id": 20,
            "q": "Which of the following is a 'dynamic behavioral' biometric?",
            "options": [
                "Retina scan",
                "Fingerprint pattern",
                "Keystroke dynamics",
                "Facial geometry"
            ],
            "ans": "C",
            "explanation": "إيقاع الكتابة (<span class='en-inline'>Keystroke dynamics</span>) والمشية والصوت هي قياسات سلوكية ديناميكية (<span class='en-inline'>Dynamic Behavioral</span>)."
        }
    ]
}
