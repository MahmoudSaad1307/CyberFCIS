# -*- coding: utf-8 -*-

LEC3_DATA = {
    "id": "lec3",
    "number": 3,
    "short_label": "Crypto",
    "title": "Fundamentals of Cryptography",
    "instructor": "Dr. Alshaimaa Abo-alian",
    "faculty": "Faculty of Computer & Information Sciences, Ain Shams University",
    "badge": "L3: Crypto Concepts & Algorithms",
    "summary_html": """
    <div class="space-y-6 ar-block"><!-- Exam Hotspots Banner -->
        <div class="p-5 rounded-[var(--radius-card)] bg-paper-2 border border-accent/50"><h3 class="text-lg font-bold text-accent mb-2 flex items-center gap-2">توقعات الامتحان ونقاط التركيز (<span class="en-inline">Exam Hotspots — L3</span>)
            </h3>
            <ul class="list-disc list-inside space-y-1.5 text-xs sm:text-sm text-ink-2">
                <li><strong>التوقيع الرقمي (<span class="en-inline">Digital Signature</span>) و <span class="en-inline">HMAC / Message Authentication</span> (امتحان 2023 Q1.iii &amp; Q1.viii — Slides 23–25, 30–31):</strong> التوقيع الرقمي يشفر الهاش بـ <span class="en-inline">Private Key</span> المرسل، و<span class="en-inline">HMAC</span> يدمج الهاش مع مفتاح سري مشترك لضمان <span class="en-inline">Data Integrity + Origin Authentication</span>.</li>
                <li><strong>استخدامات المفاتيح (<span class="en-inline">Asymmetric Key Table — Slide 32</span>):</strong> للسرية تشفّر بمفتاح المستلم العام وتفك بمفتاحه الخاص؛ وللتوقيع توقّع بمفتاح المرسل الخاص ويتحقق المستلم بمفتاح المرسل العام.</li>
                <li><strong>المقارنات الأساسية:</strong> <span class="en-inline">Steganography vs Cryptography</span> (Slide 7)، <span class="en-inline">Block Cipher (AES/DES — Files/DB) vs Stream Cipher (ChaCha20/RC4 — Real-time)</span>، وشروط <span class="en-inline">One-Time Pad (OTP)</span>.</li>
                <li><strong>تنبيه هام (مش علينا):</strong> مسائل حسابات معادلات التشفير وفك التشفير (<span class="en-inline">RSA / Diffie-Hellman</span> — 2023 Q2 &amp; Q3) وكذلك خصائص <span class="en-inline">Preimage / Second Preimage</span> وأرقام طول رسالة <span class="en-inline">SHA-512</span> (<span class="en-inline">2¹²⁸ / 2²⁵⁶</span>) غير موجودة في سلايدات <span class="en-inline">L3</span> الحالية (<strong class="text-bad">مش علينا</strong>).</li>
            </ul>
        </div>

        <!-- Section 1: Services & Definitions -->
        <div class="p-5 rounded-[var(--radius-card)] bg-paper-2 border border-rule"><h3 class="text-xl font-bold text-cool mb-3 flex items-center gap-2">1. خدمات التشفير والفرق بين المصطلحات الأساسية
            </h3>
            <p class="text-xs sm:text-sm text-ink-2 mb-3">
                التشفير (<span class="en-inline">Cryptography</span>) بيحقق 4 خدمات أساسية:
                <strong class="text-cool en-inline">Data Confidentiality</strong> (السرية)،
                <strong class="text-cool en-inline">Data Integrity</strong> (سلامة البيانات)،
                <strong class="text-cool en-inline">Origin Authentication</strong> (التأكد من المصدر)،
                و<strong class="text-cool en-inline">Non-Repudiation</strong> (عدم الإنكار).
            </p>
            <div class="grid grid-cols-1 md:grid-cols-2 gap-3 text-xs text-ink-2"><div class="p-3 bg-paper-3 rounded border border-rule-2"><strong class="text-cool block mb-1"><span class="en-inline">Cryptography</span> vs <span class="en-inline">Steganography</span></strong>
                    • <span class="en-inline">Cryptography</span>: بيخفي <strong>معنى</strong> الرسالة (يحولها لكلام غير مفهوم).<br/>
                    • <span class="en-inline">Steganography</span>: بيخفي <strong>وجود</strong> الرسالة أصلاً (يحطها جوه صورة أو صوت).
                </div>
                <div class="p-3 bg-paper-3 rounded border border-rule-2"><strong class="text-cool block mb-1"><span class="en-inline">Cryptanalysis</span> vs <span class="en-inline">Cryptology</span></strong>
                    • <span class="en-inline">Cryptanalysis</span>: فن وعلم كسر التشفير واسترجاع الـ <span class="en-inline">Plaintext</span>.<br/>
                    • <span class="en-inline">Cryptology</span>: العلم الشامل اللي بيجمع <span class="en-inline">Cryptography + Cryptanalysis</span>.
                </div>
            </div>
            <div class="grid grid-cols-1 md:grid-cols-2 gap-3 mt-4"><figure class="concept-fig">
                    <img src="assets/lec3/l3_stego_vs_crypto.webp" alt="Steganography vs Cryptography" loading="lazy" />
                    <figcaption><span>الفرق البصري بين Steganography و Cryptography</span><span class="font-mono text-cool">Zoom</span></figcaption>
                </figure>
                <figure class="concept-fig">
                    <img src="assets/lec3/l3_taxonomy.webp" alt="Taxonomy of Cryptographic Algorithms" loading="lazy" />
                    <figcaption><span>شجرة تصنيف خوارزميات التشفير</span><span class="font-mono text-cool">Zoom</span></figcaption>
                </figure>
            </div>
        </div>

        <!-- Section 2: Hash Functions & HMAC -->
        <div class="p-5 rounded-[var(--radius-card)] bg-paper-2 border border-rule"><h3 class="text-xl font-bold text-cool mb-3 flex items-center gap-2"><span></span> 2. دوال الهاش (<span class="en-inline">Hash Functions</span>) و <span class="en-inline">CSPRNG</span> و <span class="en-inline">HMAC</span>
            </h3>
            <div class="grid grid-cols-1 md:grid-cols-2 gap-4 text-xs text-ink-2"><div class="space-y-2"><p>دالة الهاش بتاخد مدخل بأي طول وتطلع بصمة ثابتة (<span class="en-inline">Fixed-length digest</span>) في اتجاه واحد (<span class="en-inline">One-way / Irreversible</span>).</p>
                    <div class="p-3 bg-paper-3 rounded border border-cool/30 space-y-1"><strong class="text-cool block">خصائص دالة الهاش في السلايدات (Slides 13–14):</strong>
                        <div>1. <strong class="text-ink en-inline">Variable Input → Fixed Digest:</strong> تأخذ بيانات بأي طول وتُنتج بصمة ثابتة الطول.</div>
                        <div>2. <strong class="text-ink en-inline">One-way Function:</strong> سهلة الحساب جداً، لكن من المستحيل عملياً عكسها (<span class="en-inline">Irreversible</span>).</div>
                        <div>3. <strong class="text-ink en-inline">Collision-Free Property:</strong> من غير الممكن حسابياً أن ينتج مدخلان مختلفان نفس ناتج الهاش.</div>
                        <div>4. <strong class="text-ink en-inline">Avalanche / Integrity:</strong> أي تغيير بسيط في البيانات يغيّر قيمة الهاش بالكامل.</div>
                    </div>
                    <div class="p-2.5 bg-paper-3 rounded border border-rule-2 font-mono text-[11px]" dir="ltr">MD5 = 128-bit (Legacy) | SHA-1 = 160-bit<br/>
                        SHA-2 = SHA-256 / SHA-384 / SHA-512 | SHA-3 (Next-gen)
                    </div>
                </div>
                <div class="space-y-2"><div class="p-3 bg-paper-3 rounded border border-rule-2"><strong class="text-ink block mb-1"><span class="en-inline">PRNG</span> vs <span class="en-inline">CSPRNG</span></strong>
                        <p>الـ <span class="en-inline">CSPRNG</span> مناسب لتوليد مفاتيح التشفير لأنه يحقق: <span class="en-inline">Unpredictability</span> (عدم التنبؤ)، <span class="en-inline">Backtracking Resistance</span>، و<span class="en-inline">Forward Security</span>.</p>
                    </div>
                    <div class="p-3 bg-paper-3 rounded border border-ok/40"><strong class="text-ok block mb-1"><span class="en-inline">HMAC (Keyed-Hash MAC)</span></strong>
                        <p>الهاش لوحده مبيمنعش الـ <span class="en-inline">MITM</span> لأنه بدون مفتاح. الـ <span class="en-inline">HMAC</span> بيدمج الهاش مع مفتاح سري مشترك <span class="en-inline">K</span> فيضمن مع بعض: <strong class="text-ink en-inline">Data Integrity + Origin Authentication</strong>.</p>
                    </div>
                </div>
            </div>
            <div class="grid grid-cols-1 md:grid-cols-2 gap-3 mt-4"><figure class="concept-fig">
                    <img src="assets/lec3/l3_hash.webp" alt="Cryptographic Hash Function" loading="lazy" />
                    <figcaption><span>آلية عمل دالة الـ Hash (أي مدخل → بصمة ثابتة)</span><span class="font-mono text-cool">Zoom</span></figcaption>
                </figure>
                <figure class="concept-fig">
                    <img src="assets/lec3/l3_hmac.webp" alt="HMAC Diagram" loading="lazy" />
                    <figcaption><span>آلية عمل HMAC (Hash + Secret Key)</span><span class="font-mono text-cool">Zoom</span></figcaption>
                </figure>
            </div>
        </div>

        <!-- Section 3: Symmetric vs Asymmetric & OTP -->
        <div class="p-5 rounded-[var(--radius-card)] bg-paper-2 border border-rule"><h3 class="text-xl font-bold text-cool mb-3 flex items-center gap-2">3. التشفير المتماثل (<span class="en-inline">Symmetric</span>) واللامتماثل (<span class="en-inline">Asymmetric</span>)
            </h3>
            <div class="grid grid-cols-1 md:grid-cols-2 gap-4 text-xs text-ink-2 mb-4"><div class="p-4 bg-cool-soft border border-cool/40 rounded-[var(--radius-pill)]"><h4 class="text-cool font-bold mb-1.5"><span class="en-inline">Single-Key (Symmetric)</span></h4>
                    <p class="mb-1.5">نفس المفتاح السري للتشفير وفك التشفير — سريع ومناسب للبيانات الكبيرة:</p>
                    <ul class="space-y-1 list-disc list-inside">
                        <li><strong class="en-inline">Block Cipher:</strong> يشفر في بلوكات ثابتة (<span class="en-inline">AES 128-bit blocks, DES 64-bit, 3DES</span>) — ممتاز للملفات وقواعد البيانات.</li>
                        <li><strong class="en-inline">Stream Cipher:</strong> يشفر بت/بايت ببايت بـ <span class="en-inline">XOR</span> (<span class="en-inline">RC4, ChaCha20</span>) — ممتاز للبث المباشر <span class="en-inline">Real-time</span>.</li>
                        <li><strong class="en-inline">One-Time Pad (OTP):</strong> أمان مطلق (<span class="en-inline">Perfect Secrecy</span>) بشرط: مفتاح عشوائي حقيقي، طوله ≥ الرسالة، يُستخدم مرة واحدة فقط، ويظل سرياً. عيبه العملي: صعوبة توليد وتوزيع مفاتيح بهذا الحجم.</li>
                    </ul>
                </div>
                <div class="p-4 bg-cool-soft border border-cool/40 rounded-[var(--radius-pill)]"><h4 class="text-cool font-bold mb-1.5"><span class="en-inline">Two-Key (Asymmetric: RSA, DH, DSA)</span></h4>
                    <p class="mb-2">مفتاحين مرتبطين رياضياً (<span class="en-inline">Public Key &amp; Private Key</span>) لحل مشكلة توزيع المفاتيح:</p>
                    <div class="space-y-1.5"><div class="p-2 bg-paper-2 rounded border border-rule-2"><strong class="text-cool">للسرية (<span class="en-inline">Confidentiality</span>):</strong>
                            شفر بـ <span class="en-inline text-ink">Recipient's Public Key</span> → يفك بـ <span class="en-inline text-ok">Recipient's Private Key</span>.
                        </div>
                        <div class="p-2 bg-paper-2 rounded border border-rule-2"><strong class="text-bad">للتوقيع والمصادقة (<span class="en-inline">Digital Signature</span>):</strong>
                            وقّع بـ <span class="en-inline text-ink">Sender's Private Key</span> → يتحقق بـ <span class="en-inline text-accent">Sender's Public Key</span> (يحقق <span class="en-inline">Integrity + Authentication + Non-repudiation</span>).
                        </div>
                    </div>
                </div>
            </div>

            <!-- RSA & Diffie-Hellman (Out-of-Syllabus Note) -->
            <div class="p-4 bg-paper-3 border border-bad/40 rounded-[var(--radius-card)] text-xs text-ink-2 space-y-2"><strong class="text-bad text-sm block">تنبيه مهم: مسائل <span class="en-inline">RSA</span> و <span class="en-inline">Diffie-Hellman</span> الحسابية (<span class="en-inline">مش علينا</span>)</strong>
                <p>معادلات وحسابات <span class="en-inline">RSA (M = Cᵈ mod n)</span> و <span class="en-inline">Diffie-Hellman (Y = αˣ mod q)</span> من المنهج القديم غير موجودة في سلايدات <span class="en-inline">L3</span> الحالية (<strong class="text-bad">مش علينا</strong> في الامتحانات).</p>
            </div>
            <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-5 gap-3 mt-4"><figure class="concept-fig">
                    <img src="assets/lec3/l3_symmetric.webp" alt="Symmetric Encryption" loading="lazy" />
                    <figcaption><span>Symmetric</span><span class="font-mono text-cool">Zoom</span></figcaption>
                </figure>
                <figure class="concept-fig">
                    <img src="assets/lec3/l3_block_cipher.webp" alt="Block Cipher" loading="lazy" />
                    <figcaption><span>Block Cipher</span><span class="font-mono text-cool">Zoom</span></figcaption>
                </figure>
                <figure class="concept-fig">
                    <img src="assets/lec3/l3_stream_cipher.webp" alt="Stream Cipher" loading="lazy" />
                    <figcaption><span>Stream Cipher</span><span class="font-mono text-cool">Zoom</span></figcaption>
                </figure>
                <figure class="concept-fig">
                    <img src="assets/lec3/l3_asym_conf.webp" alt="Asymmetric Confidentiality" loading="lazy" />
                    <figcaption><span>Confidentiality</span><span class="font-mono text-cool">Zoom</span></figcaption>
                </figure>
                <figure class="concept-fig">
                    <img src="assets/lec3/l3_asym_auth.webp" alt="Digital Signature" loading="lazy" />
                    <figcaption><span>Digital Sig</span><span class="font-mono text-cool">Zoom</span></figcaption>
                </figure>
            </div>
        </div>

        <!-- Section 4: Attacks & Evaluation -->
        <div class="p-5 rounded-[var(--radius-card)] bg-paper-2 border border-rule"><h3 class="text-xl font-bold text-cool mb-3 flex items-center gap-2">4. الهجمات على التشفير ومعايير تقييم الخوارزميات
            </h3>
            <div class="grid grid-cols-1 md:grid-cols-2 gap-4 text-xs text-ink-2"><div class="p-3 bg-paper-3 rounded border border-rule-2"><strong class="text-bad block mb-1"><span class="en-inline">Brute-Force vs Cryptanalysis</span></strong>
                    • <span class="en-inline">Brute-Force</span>: تجربة كل المفاتيح الممكنة (الحل: زيادة طول المفتاح <span class="en-inline">Key Length</span>).<br/>
                    • <span class="en-inline">Cryptanalysis</span>: استغلال ثغرات رياضية أو أنماط إحصائية في الخوارزمية نفسها.
                </div>
                <div class="p-3 bg-paper-3 rounded border border-rule-2"><strong class="text-cool block mb-1">معايير التقييم الـ 4 (<span class="en-inline">Evaluation Criteria</span>):</strong>
                    1. <span class="en-inline">Level of Security</span> (مقاومة الهجمات) · 2. <span class="en-inline">Functionality</span> · 3. <span class="en-inline">Performance</span> (السرعة والذاكرة) · 4. <span class="en-inline">Ease of Implementation</span>.
                </div>
            </div>
        </div>
    </div>
    """,
    "memory_aids": [
        {"title": "Crypto vs Stego", "content": "Cryptography = تخفي المعنى (تشفير). Steganography = تخفي الوجود نفسه (جوه صورة أو ملف صوت)."},
        {"title": "Hash Properties (Slide 14)", "content": "Variable Input → Fixed Digest | One-way (مستحيل عكسه) | Collision-free (مستحيل مدخلين مختلفين بنفس الهاش)."},
        {"title": "Asymmetric Key Cheat Rule", "content": "السرية: بمفتاح المستقبل (Public للتشفير، Private للفك). التوقيع: بمفتاح المرسل (Private للتوقيع، Public للتحقق)."},
        {"title": "Block vs Stream Cipher", "content": "Block = ملفات و DB (AES, DES, 3DES). Stream = بث مباشر Real-time (ChaCha20, RC4) بـ XOR."},
        {"title": "OTP 4 Conditions", "content": "1. عشوائي حقيقي 2. طوله ≥ الرسالة 3. يستخدم مرة واحدة فقط 4. سري تماماً."},
        {"title": "HMAC Magic", "content": "الهاش لوحده = Integrity فقط. لما تضيفله مفتاح سري = HMAC = Integrity + Origin Authentication."},
        {"title": "Hash Families (Slide 15)", "content": "MD5 = 128-bit (Legacy) · SHA-1 = 160-bit · SHA-2 (256 / 384 / 512) · SHA-3 (Next-gen)."},
        {"title": "4 Evaluation Criteria", "content": "تقييم أي خوارزمية: Level of Security | Functionality | Performance | Ease of Implementation."}
    ],
    "memory_drills_html": """
    <div class="p-5 rounded-[var(--radius-card)] bg-paper-2 border border-cool/30 space-y-4 ar-block"><h3 class="text-lg font-bold text-cool flex items-center gap-2">إزاي تحفظ المحاضرة دي بسهولة؟ (<span class="en-inline">Memory Hacks &amp; Drills</span>)
        </h3>
        <div class="grid grid-cols-1 md:grid-cols-2 gap-4 text-xs sm:text-sm text-ink-2"><div class="p-4 rounded-[var(--radius-card)] bg-paper-3 border border-rule space-y-2"><strong class="text-accent block">1. قاعدة يدك لمفاتيح الـ <span class="en-inline">Asymmetric</span> (عمرك ما هتتلخبط!):</strong>
                <p>اسأل: <strong>إنت عايز تحفظ سر ولا تمضي؟</strong></p>
                <ul class="list-disc list-inside space-y-1">
                    <li>لو تحط سر في صندوق بريد صاحبتك: بتقفله بقفلها العام (<span class="en-inline">Recipient Public</span>) وهي تفتحه بمفتاحها (<span class="en-inline">Recipient Private</span>).</li>
                    <li>لو هتمضي شيك: بتمضي بقلمك الخاص (<span class="en-inline">Sender Private</span>) وأي حد يطابق الإمضا (<span class="en-inline">Sender Public</span>).</li>
                </ul>
            </div>
            <div class="p-4 rounded-[var(--radius-card)] bg-paper-3 border border-rule space-y-2"><strong class="text-ok block">2. خطوات عملية في 3 دقايق لتثبيت المحاضرة:</strong>
                <ul class="space-y-1.5">
                    <li>احفظ عائلات الهاش في <span class="en-inline">Slide 15</span>: <span class="en-inline">MD5(128) · SHA-1(160) · SHA-2 (256/384/512) · SHA-3</span>.</li>
                    <li>فرّق بين <span class="en-inline">Hash</span> (سلامة فقط) و <span class="en-inline">HMAC</span> (سلامة + مصدر بمفتاح سري) و <span class="en-inline">Digital Signature</span> (تشفير بالـ Private Key).</li>
                </ul>
            </div>
        </div>
    </div>
    """,
    "mcqs": [
        {
            "id": 1,
            "q": "What is the fundamental difference between Cryptography and Steganography?",
            "options": [
                "Cryptography is used offline; Steganography is used online only.",
                "Cryptography hides the meaning of a message; Steganography hides the existence of a message.",
                "Cryptography uses images; Steganography uses text.",
                "Steganography is a form of encryption while Cryptography is decryption."
            ],
            "ans": "B",
            "explanation": "<span class='en-inline'>Cryptography</span> بتخفي معنى الرسالة بالتشفير، بينما <span class='en-inline'>Steganography</span> بتخفي وجود الرسالة نفسها جوه ملف تاني."
        },
        {
            "id": 2,
            "q": "What is 'Cryptology'?",
            "options": [
                "A synonym for encryption algorithms only.",
                "The practice of hiding messages inside image metadata.",
                "The combined scientific study of both Cryptography and Cryptanalysis.",
                "A key management protocol used in TLS."
            ],
            "ans": "C",
            "explanation": "<span class='en-inline'>Cryptology</span> هو العلم الشامل اللي بيضم الـ <span class='en-inline'>Cryptography</span> (التأمين) والـ <span class='en-inline'>Cryptanalysis</span> (كسر التشفير)."
        },
        {
            "id": 3,
            "q": "Which of the four core security services provided by cryptography guarantees the sender cannot deny having transmitted a message?",
            "options": ["Data Integrity", "Origin Authentication", "Data Confidentiality", "Data Non-Repudiation"],
            "ans": "D",
            "explanation": "<span class='en-inline'>Non-Repudiation</span> (عدم الإنكار) تضمن إن المرسل ميقدرش ينكر إرساله للرسالة."
        },
        {
            "id": 4,
            "q": "Which cryptographic property describes the phenomenon where a single bit change in input produces a drastically different output hash?",
            "options": ["Pre-image resistance", "Collision resistance", "Avalanche Effect", "Key diffusion"],
            "ans": "C",
            "explanation": "<strong class='en-inline'>Avalanche Effect</strong> معناه إن تغيير بت واحد في المدخل بيغير ناتج الهاش كله بشكل جذري."
        },
        {
            "id": 5,
            "q": "What is the output (digest) size of the SHA-256 algorithm?",
            "options": ["128 bits", "160 bits", "256 bits", "512 bits"],
            "ans": "C",
            "explanation": "خوارزمية <span class='en-inline'>SHA-256</span> بتطلع هاش بطول ثابت <strong class='en-inline'>256 bits</strong> (32 bytes)."
        },
        {
            "id": 6,
            "q": "Which hash algorithm is considered broken and should only be used for legacy / non-security purposes?",
            "options": ["SHA-512", "SHA-3", "SHA-256", "MD5"],
            "ans": "D",
            "explanation": "<span class='en-inline'>MD5</span> (128-bit) مكسورة أمنياً ولا تُستخدم إلا لأغراض غير أمنية أو قديمة."
        },
        {
            "id": 7,
            "q": "Which additional requirement distinguishes a CSPRNG from a standard PRNG?",
            "options": [
                "It must use only 32-bit seed values.",
                "It must provide unpredictability, backtracking resistance, and forward security.",
                "It must produce the same output given the same seed every time.",
                "It must be seeded exclusively with timestamps."
            ],
            "ans": "B",
            "explanation": "<span class='en-inline'>CSPRNG</span> لازم يضمن عدم التنبؤ (<span class='en-inline'>Unpredictability</span>)، مقاومة الرجوع للماضي (<span class='en-inline'>Backtracking</span>)، والأمان المستقبلي (<span class='en-inline'>Forward security</span>)."
        },
        {
            "id": 8,
            "q": "What security services does HMAC provide?",
            "options": [
                "Data Confidentiality only.",
                "Non-repudiation and Availability.",
                "Data Integrity and Origin Authentication simultaneously.",
                "Data Compression and Encryption."
            ],
            "ans": "C",
            "explanation": "<span class='en-inline'>HMAC</span> بيدمج الهاش مع مفتاح سري مشترك، فبيحقق <strong class='en-inline'>Integrity + Origin Authentication</strong> معاً."
        },
        {
            "id": 9,
            "q": "In a block cipher system, what block size does AES (Advanced Encryption Standard) use?",
            "options": ["56 bits", "64 bits", "128 bits", "256 bits"],
            "ans": "C",
            "explanation": "الـ <span class='en-inline'>AES</span> حجم البلوك فيها دايماً ثابت <strong class='en-inline'>128 bits</strong> (بينما المفتاح 128 أو 192 أو 256)."
        },
        {
            "id": 10,
            "q": "How does a stream cipher process data?",
            "options": [
                "In fixed-size 128-bit blocks with S-box substitutions.",
                "By encrypting data bit-by-bit or byte-by-byte using XOR with a generated keystream.",
                "By using public and private key pairs for each byte.",
                "By compressing data before applying a hash function."
            ],
            "ans": "B",
            "explanation": "<span class='en-inline'>Stream cipher</span> بتشفر البيانات بت ببت أو بايت ببايت بعملية <span class='en-inline'>XOR</span> مع الـ <span class='en-inline'>Keystream</span>."
        },
        {
            "id": 11,
            "q": "What conditions must ALL be met for a One-Time Pad to achieve perfect (unconditional) secrecy?",
            "options": [
                "Key must be a 256-bit AES key, used for every session.",
                "Key must be truly random, at least as long as the plaintext, used only once, and kept completely secret.",
                "Key must be shared over a TLS-protected channel and stored hashed.",
                "Key must be a reusable passphrase derived from PBKDF2."
            ],
            "ans": "B",
            "explanation": "شروط الـ <span class='en-inline'>OTP</span> الـ 4: مفتاح عشوائي حقيقي، طوله ≥ النص الأصلي، يُستخدم مرة واحدة، وسري بالكامل."
        },
        {
            "id": 12,
            "q": "Alice wants to send Bob a confidential message. Using asymmetric encryption, what key does she use to encrypt?",
            "options": [
                "Alice's private key.",
                "Alice's public key.",
                "Bob's public key.",
                "Bob's private key."
            ],
            "ans": "C",
            "explanation": "علشان السرية (<span class='en-inline'>Confidentiality</span>)، أليس بتشفر بمفتاح المستلم العام (<strong class='en-inline'>Bob's public key</strong>) عشان بوب بس اللي يقدر يفكه بمفتاحه الخاص."
        },
        {
            "id": 13,
            "q": "To create a digital signature for authentication purposes, what key does the sender use?",
            "options": [
                "Receiver's public key.",
                "Receiver's private key.",
                "Sender's public key.",
                "Sender's private key."
            ],
            "ans": "D",
            "explanation": "التوقيع الرقمي (<span class='en-inline'>Digital Signature</span>) بيتعمل بمفتاح المرسل الخاص (<strong class='en-inline'>Sender's private key</strong>)."
        },
        {
            "id": 14,
            "q": "Which cryptographic algorithm type is best suited for encrypting large files or bulk data efficiently?",
            "options": [
                "Asymmetric algorithms like RSA.",
                "One-time pads.",
                "Symmetric algorithms like AES.",
                "Hash functions like SHA-512."
            ],
            "ans": "C",
            "explanation": "<span class='en-inline'>Symmetric algorithms</span> زي <span class='en-inline'>AES</span> أسرع بكتير فمناسبة لتشفير الملفات والبيانات الضخمة."
        },
        {
            "id": 15,
            "q": "What is the primary countermeasure against a brute-force cryptographic attack?",
            "options": [
                "Using a longer, complex password on the encryption tool.",
                "Switching to a stream cipher from a block cipher.",
                "Increasing the key length to exponentially expand the key search space.",
                "Storing the encrypted file in a hidden directory."
            ],
            "ans": "C",
            "explanation": "مقاومة الـ <span class='en-inline'>Brute-force</span> الأساسية هي زيادة طول المفتاح (<span class='en-inline'>Key Length</span>) لتوسيع فضاء الاحتمالات أُسّياً."
        },
        {
            "id": 16,
            "q": "Which hash algorithm is part of the SHA-2 family and produces a 384-bit output?",
            "options": ["SHA-1", "SHA-256", "SHA-384", "SHA-3"],
            "ans": "C",
            "explanation": "<span class='en-inline'>SHA-384</span> تابعة لعائلة <span class='en-inline'>SHA-2</span> وتُخرج <span class='en-inline'>384-bit</span>."
        },
        {
            "id": 17,
            "q": "What type of cryptographic algorithm is used in HTTPS/TLS for symmetric session key exchange?",
            "options": [
                "Hash function only.",
                "Asymmetric algorithm (e.g., RSA or ECDH) for key exchange, then symmetric for bulk data encryption.",
                "Only symmetric block ciphers for everything.",
                "Stream ciphers for key exchange, block ciphers for data integrity."
            ],
            "ans": "B",
            "explanation": "<span class='en-inline'>TLS/HTTPS</span> بيستخدم تشفير هجين: <span class='en-inline'>Asymmetric</span> لتبادل مفتاح الجلسة، ثم <span class='en-inline'>Symmetric</span> لتشفير البيانات بسرعة."
        },
        {
            "id": 18,
            "q": "RC4 is an example of which type of encryption algorithm?",
            "options": ["Block cipher", "Asymmetric cipher", "Stream cipher", "Hash function"],
            "ans": "C",
            "explanation": "<span class='en-inline'>RC4</span> من أشهر أمثلة الـ <strong class='en-inline'>Stream ciphers</strong> (وأصبح مهملاً الآن لوجود ثغرات فيه)."
        },
        {
            "id": 19,
            "q": "What is the main practical limitation preventing widespread adoption of One-Time Pads (OTP)?",
            "options": [
                "They can only encrypt messages shorter than 64 characters.",
                "Modern computers can break OTP encryption in under 1 second.",
                "The key must be as long as the message and can never be reused, creating massive key distribution overhead.",
                "OTP is only compatible with symmetric key infrastructure."
            ],
            "ans": "C",
            "explanation": "العائق العملي في <span class='en-inline'>OTP</span> هو إن المفتاح لازم يكون بطول الرسالة وميتكررش وتوزيعه بأمان شبه مستحيل."
        },
        {
            "id": 20,
            "q": "According to the lecture, which is NOT a valid evaluation criterion for a cryptographic algorithm?",
            "options": [
                "Level of security (resistance to attacks).",
                "Performance (speed, memory, storage).",
                "Color of the user interface displaying encrypted data.",
                "Ease of implementation in hardware and software."
            ],
            "ans": "C",
            "explanation": "معايير التقييم الـ 4 هي: <span class='en-inline'>Security, Functionality, Performance, Ease of Implementation</span>."
        }
    ]
}
