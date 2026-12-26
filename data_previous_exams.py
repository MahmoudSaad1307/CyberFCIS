# -*- coding: utf-8 -*-
"""
Previous Exams Solved Data & HTML Generator Module
Solves both attached official FCIS Ain Shams University Final Exams concisely with Arabic+English explanations:
1) Final Exam (11/01/2025) - Prof. Walaa Khaled & Dr. Alshaimaa Abo-alian (Q1–Q4)
2) Final Exam (23/01/2023) - Dr. Tamer Mostafa & Dr. Alshaimaa Abo-alian (Q1–Q5)
3) Bonus Past Paper: University File System & Bell-LaPadula (BLP) Matrix
"""

EXAM_TF_2025 = [
    {
        "id": 1,
        "q": "Inferential SQL injection is a type of attack where the attacker receives no direct feedback from the database.",
        "ans": "True",
        "lecture_ref": "L5 / Labs",
        "explanation": "صح (<strong class='en-inline'>True</strong>): في الـ <span class='en-inline'>Inferential (Blind) SQL Injection</span> المهاجم مبياخدش بيانات أو أخطاء مباشرة من قاعدة البيانات، لكنه بيستنتج المعلومات من سلوك الصفحة أو زمن الرد."
    },
    {
        "id": 2,
        "q": "In the server-level auditing, any changes to user and role privileges are recorded.",
        "ans": "True",
        "lecture_ref": "L5 / Labs",
        "explanation": "صح (<strong class='en-inline'>True</strong>): الـ <span class='en-inline'>Server-level Auditing</span> بيسجل الأحداث على مستوى السيرفر كله، ومنها أي تعديل في صلاحيات المستخدمين والـ <span class='en-inline'>Roles</span>."
    },
    {
        "id": 3,
        "q": "A common use of a DMZ is to host public-facing servers like web and email servers.",
        "ans": "True",
        "lecture_ref": "L10",
        "explanation": "صح (<strong class='en-inline'>True</strong>): الـ <span class='en-inline'>DMZ</span> منطقة عازلة تُستخدم أساساً لاستضافة السيرفرات المكشوفة للإنترنت مثل <span class='en-inline'>Web, Email, DNS Servers</span>."
    },
    {
        "id": 4,
        "q": "Defense in Depth is the practice of using a single layer of security to protect an asset.",
        "ans": "False",
        "lecture_ref": "L10",
        "explanation": "غلط (<strong class='en-inline'>False</strong>): الـ <span class='en-inline'>Defense in Depth</span> معناه استخدام <strong>طبقات متعددة متداخلة</strong> (<span class='en-inline'>Multiple overlapping layers</span>) وليس طبقة واحدة."
    },
    {
        "id": 5,
        "q": "All malware payloads are designed to steal data.",
        "ans": "False",
        "lecture_ref": "L8",
        "explanation": "غلط (<strong class='en-inline'>False</strong>): مش كل الـ <span class='en-inline'>Payloads</span> لسرقة البيانات؛ في أنواع لتدمير النظام (<span class='en-inline'>System Corruption</span>)، الفدية (<span class='en-inline'>Ransomware</span>)، استغلال الموارد (<span class='en-inline'>Botnets / Cryptojacking</span>)، والتخفي (<span class='en-inline'>Stealthing</span>)."
    },
    {
        "id": 6,
        "q": "Promiscuous mode requires the sensor to be positioned physically between the source and destination of network traffic.",
        "ans": "False",
        "lecture_ref": "L10 / Labs",
        "explanation": "غلط (<strong class='en-inline'>False</strong>): الـ <span class='en-inline'>Promiscuous Mode</span> بيخلي السنسور يلتقط نسخة الترافيك بشكل سلبي (<span class='en-inline'>SPAN / Mirror port</span>). الوضع اللي بيتطلب وضعه في المسار الفيزيائي المباشر هو الـ <strong class='en-inline'>Inline Mode</strong> (زي الـ IPS)."
    },
    {
        "id": 7,
        "q": "An IPS actively blocks attacks in real time.",
        "ans": "True",
        "lecture_ref": "L10 / Labs",
        "explanation": "صح (<strong class='en-inline'>True</strong>): الـ <span class='en-inline'>IPS (Intrusion Prevention System)</span> بيتحط <span class='en-inline'>Inline</span> وبيوقف ويحظر الهجمات تلقائياً في الوقت الحقيقي (<span class='en-inline'>Real time</span>)."
    },
    {
        "id": 8,
        "q": "Signature-based IDS is effective at detecting zero-day attacks.",
        "ans": "False",
        "lecture_ref": "L8 / L10",
        "explanation": "غلط (<strong class='en-inline'>False</strong>): الـ <span class='en-inline'>Signature-based IDS</span> بيدور على بصمات لهجمات معروفة مسبقاً، فبيفشل أمام الـ <span class='en-inline'>Zero-day attacks</span> الجديدة اللي ملهاش بصمة."
    },
    {
        "id": 9,
        "q": "A honeypot should contain sensitive or critical production data to make it attractive to attackers.",
        "ans": "False",
        "lecture_ref": "L10 / Labs",
        "explanation": "غلط (<strong class='en-inline'>False</strong>): الـ <span class='en-inline'>Honeypot</span> مصيدة لازم تحتوي على <strong>بيانات وهمية (<span class='en-inline'>Decoy/Fake data</span>)</strong> فقط، وممنوع تحتوي على بيانات حقيقية حساسة عشان متتسرقش!"
    },
    {
        "id": 10,
        "q": "Ingress monitoring can prevent unauthorized outbound traffic.",
        "ans": "False",
        "lecture_ref": "L10 / Labs",
        "explanation": "غلط (<strong class='en-inline'>False</strong>): <span class='en-inline'>Ingress monitoring</span> بتراقب الترافيك <strong>الداخل</strong> للشبكة؛ اللي بيراقب ويمنع الترافيك الخارج (<span class='en-inline'>Outbound</span>) هو <strong class='en-inline'>Egress monitoring</strong>."
    }
]

EXAM_MCQS = [
    {
        "id": "i",
        "q": "The cryptographic hash function requirement that guarantees that it is impossible to find an alternative message with the same hash value as a given message is:",
        "options": [
            "collision resistant",
            "second preimage resistant",
            "preimage resistant",
            "pseudorandomness"
        ],
        "ans": "B",
        "concept": "L3 — Hash Function Security Properties",
        "explanation": (
            "<strong>الإجابة الصحيحة: (B) <span class='en-inline'>second preimage resistant</span></strong><br>"
            "• <strong>ليه B صح؟</strong> لما يكون معاك رسالة معينة (<span class='en-inline'>a given message M₁</span>) ومستحيل تلاقي رسالة بديلة (<span class='en-inline'>M₂</span>) لها نفس الهاش، دي اسمها <strong class='en-inline'>Second Preimage Resistance</strong>.<br>"
            "• <strong>باقي الاختيارات:</strong> <span class='en-inline'>Preimage</span> معناها معاك الهاش وعايز تجيب الأصل؛ <span class='en-inline'>Collision</span> معناها تلاقي <em>أي</em> رسالتين عشوائيتين لهم نفس الهاش."
        )
    },
    {
        "id": "ii",
        "q": "In SHA-512, the maximum message length is ______ bits and the difficulty of producing two messages having the same hash value is on the order of ______ operations.",
        "options": [
            "2^256, 2^512",
            "2^512, 2^256",
            "2^128, 2^256",
            "2^256, 2^128"
        ],
        "ans": "C",
        "concept": "L3 — SHA-512 Parameters & Birthday Bound",
        "explanation": (
            "<strong>الإجابة الصحيحة: (C) <span class='en-inline'>2^128, 2^256</span></strong><br>"
            "• في <span class='en-inline'>SHA-512</span>: أقصى طول للرسالة هو <span class='en-inline'>2^128 - 1</span> بت (على رتبة <strong class='en-inline'>2^128</strong>).<br>"
            "• وصعوبة إيجاد رسالتين بنفس الهاش (<span class='en-inline'>Collision</span>) بـ <span class='en-inline'>Birthday Attack</span> هي <span class='en-inline'>2^(n/2) = 2^(512/2) =</span> <strong class='en-inline'>2^256</strong> عملية."
        )
    },
    {
        "id": "iii",
        "q": "______ is a procedure that allows communicating parties to verify that the contents of a received message have not been altered and that the source is authentic.",
        "options": [
            "Access control",
            "User authentication",
            "Auditing",
            "Message authentication"
        ],
        "ans": "D",
        "concept": "L3 — Message Authentication (Integrity + Source)",
        "explanation": (
            "<strong>الإجابة الصحيحة: (D) <span class='en-inline'>Message authentication</span></strong><br>"
            "لأنها بتتحقق من حاجتين للرسالة المستقبَلة: إنها متغيرتش (<span class='en-inline'>Not altered / Integrity</span>) وإن مصدرها حقيقي (<span class='en-inline'>Source is authentic</span>)."
        )
    },
    {
        "id": "iv",
        "q": "In the Kerberos protocol, A ticket is encrypted with a secret key known only to the Authentication Server (AS) and the ______.",
        "options": [
            "Host/Application Server (V)",
            "Ticket Granting Server (TGS)",
            "Client (C)",
            "None of the above"
        ],
        "ans": "B",
        "concept": "L4 — Kerberos Ticket Granting Ticket (TGT)",
        "explanation": (
            "<strong>الإجابة الصحيحة: (B) <span class='en-inline'>Ticket Granting Server (TGS)</span></strong><br>"
            "الـ <span class='en-inline'>AS</span> بيصدر التذكرة (<span class='en-inline'>TGT</span>) مشفرة بمفتاح سري مشترك بين الـ <span class='en-inline'>AS</span> والـ <strong class='en-inline'>TGS</strong> فقط عشان العميل ميقدرش يزورها."
        )
    },
    {
        "id": "v",
        "q": "In the ______ access control model, the information flows are authorized based on comparing the security clearance of the subjects and the security classification of the objects.",
        "options": [
            "Discretionary",
            "Mandatory",
            "Role-based",
            "Attribute-based"
        ],
        "ans": "B",
        "concept": "L5 — Mandatory Access Control (MAC)",
        "explanation": (
            "<strong>الإجابة الصحيحة: (B) <span class='en-inline'>Mandatory</span></strong><br>"
            "نموذج <span class='en-inline'>MAC</span> (مثل <span class='en-inline'>Bell-LaPadula</span>) هو اللي بيقارن <span class='en-inline'>Security Clearance</span> للمستخدم مع <span class='en-inline'>Security Classification</span> للملف."
        )
    },
    {
        "id": "vi",
        "q": "In the ______ authentication, one entity (prover) authenticates to the other entity (verifier) proving the knowledge of a secret without revealing the secret itself to the verifier.",
        "options": [
            "Challenge-response",
            "Biometrics-based",
            "Knowledge-based",
            "Multifactor"
        ],
        "ans": "A",
        "concept": "L4 — Challenge-Response Authentication",
        "explanation": (
            "<strong>الإجابة الصحيحة: (A) <span class='en-inline'>Challenge-response</span></strong><br>"
            "الـ <span class='en-inline'>Prover</span> بيثبت إنه عارف السر من خلال حل تحدي (<span class='en-inline'>Challenge/Nonce</span>) بدون ما يبعت الباسورد أو المفتاح السري نفسه على الشبكة."
        )
    },
    {
        "id": "vii",
        "q": "Which of the following can be considered a time-variant parameter (TVP) that is used to prevent replay attacks and provides timeliness guarantee?",
        "options": [
            "Sequence number",
            "Nonce",
            "Timestamp",
            "All of the above"
        ],
        "ans": "D",
        "concept": "L4 — Time-Variant Parameters (TVPs)",
        "explanation": (
            "<strong>الإجابة الصحيحة: (D) <span class='en-inline'>All of the above</span></strong><br>"
            "كل من الـ <span class='en-inline'>Sequence number</span> والـ <span class='en-inline'>Nonce</span> والـ <span class='en-inline'>Timestamp</span> تعتبر <span class='en-inline'>TVPs</span> لمنع الـ <span class='en-inline'>Replay attacks</span> وضمان الحداثة (<span class='en-inline'>Timeliness</span>)."
        )
    },
    {
        "id": "viii",
        "q": "Using ______, the hash value of a message is encrypted with a user's private key and anyone who knows the user's public key can verify the integrity of the message and its source.",
        "options": [
            "Message authentication",
            "Pseudorandom Number Generator",
            "Digital signature",
            "Intrusion detection"
        ],
        "ans": "C",
        "concept": "L3 — Digital Signature",
        "explanation": (
            "<strong>الإجابة الصحيحة: (C) <span class='en-inline'>Digital signature</span></strong><br>"
            "تشفير هاش الرسالة بالـ <span class='en-inline'>Private Key</span> للمرسل والتحقق منه بالـ <span class='en-inline'>Public Key</span> هو تعريف الـ <strong class='en-inline'>Digital Signature</strong>."
        )
    },
    {
        "id": "ix",
        "q": "In which of the following access control structures, each object is associated with a list that indicates for each subject the access rights that the subject have on this object?",
        "options": [
            "Access matrix",
            "Access Control List (ACL)",
            "Capability list",
            "Access control triples"
        ],
        "ans": "B",
        "concept": "L5 — Access Control List (ACL)",
        "explanation": (
            "<strong>الإجابة الصحيحة: (B) <span class='en-inline'>Access Control List (ACL)</span></strong><br>"
            "لما القائمة تكون مرتبطة بكل <strong class='en-inline'>Object</strong> وتحدد حقوق كل <span class='en-inline'>Subject</span> عليه، ده تعريف الـ <span class='en-inline'>ACL</span> (عمود من المصفوفة). أما <span class='en-inline'>Capability list</span> فبتكون مع الـ <span class='en-inline'>Subject</span>."
        )
    },
    {
        "id": "x",
        "q": "In the ______ SQL injection attack, there is no actual transfer of data but the attacker can reconstruct the information by sending requests and observing the resulting behavior of the website/database server.",
        "options": [
            "Out-of-band",
            "Error-based",
            "Union-based",
            "Blind"
        ],
        "ans": "D",
        "concept": "L5 / Labs — Blind (Inferential) SQL Injection",
        "explanation": (
            "<strong>الإجابة الصحيحة: (D) <span class='en-inline'>Blind</span></strong><br>"
            "في <strong class='en-inline'>Blind (Inferential) SQLi</strong> مفيش بيانات بترجع مباشرة، لكن المهاجم يستنتجها من سلوك الموقع أو زمن استجابة السيرفر."
        )
    }
]


def generate_exams_html():
    """Returns concise bilingual Arabic+English HTML solutions for both Final Exams + BLP bonus."""

    exam2025_header = """
    <div class="p-4 rounded-xl bg-cyan-950/40 border border-cyan-500/40 flex items-center justify-between">
        <div>
            <span class="text-xs font-mono text-cyan-300 font-bold uppercase">Exam Paper #1</span>
            <h3 class="text-xl font-extrabold text-white">Final Exam (11/01/2025) — Academic Year 2024–2025 (50 Marks)</h3>
            <p class="text-xs font-mono text-slate-400">Examiners: Prof. Walaa Khaled &amp; Dr. Alshaimaa Abo-alian</p>
        </div>
        <span class="px-3 py-1 rounded-full bg-cyan-500 text-slate-950 font-mono text-xs font-bold">4 Questions</span>
    </div>
    """

    # 2025 Q1: 10 T/F
    exam2025_q1 = """
    <div id="exam2025-q1" class="p-6 rounded-2xl bg-slate-900/90 border border-slate-800 glow-border-cyan space-y-4">
        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2 border-b border-slate-800 pb-3">
            <div>
                <span class="px-2.5 py-0.5 rounded bg-cyan-950 border border-cyan-500/40 text-cyan-300 font-mono text-xs font-bold">Final 2025 · Question 1</span>
                <h4 class="text-lg font-bold text-white mt-1">10 True / False Questions (Interactive + Arabic Explanation)</h4>
            </div>
            <div class="flex items-center gap-2">
                <span id="examTF2025ScoreBadge" class="px-3 py-1 rounded-full bg-emerald-950/80 text-emerald-300 border border-emerald-500/40 font-mono text-xs font-bold">0 / 10 Solved</span>
                <button onclick="revealAllExamTFSolutions()" class="px-3 py-1 rounded-lg bg-slate-800 hover:bg-slate-700 text-xs font-mono text-cyan-300 border border-slate-700">👀 Reveal All</button>
            </div>
        </div>
        <div id="examTF2025Container" class="space-y-3"></div>
    </div>
    """

    # 2025 Q2: Asymmetric Auth Protocol
    exam2025_q2 = """
    <div id="exam2025-q2" class="p-6 rounded-2xl bg-slate-900/90 border border-slate-800 glow-border-cyan space-y-5">
        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2 border-b border-slate-800 pb-3">
            <div>
                <span class="px-2.5 py-0.5 rounded bg-cyan-950 border border-cyan-500/40 text-cyan-300 font-mono text-xs font-bold">Final 2025 · Question 2 (14 Marks)</span>
                <h4 class="text-lg font-bold text-white mt-1">Asymmetric Authentication Protocol &amp; Sequence Numbers</h4>
            </div>
            <span class="text-xs font-mono text-cyan-300 bg-cyan-950/50 px-3 py-1 rounded-full border border-cyan-500/30">Topic: L4 Auth Protocols</span>
        </div>

        <div class="p-4 rounded-xl bg-slate-950 border border-slate-800 font-mono text-xs text-cyan-300 space-y-1">
            <div class="text-slate-400 uppercase text-[11px] mb-1">Given Protocol (N₁, N₂ are Nonces):</div>
            <div>1) A → B : ID_A</div>
            <div>2) B → A : E(PU_A, N₁)</div>
            <div>3) A → B : E(PR_A, N₁) || E(PU_B, N₂)</div>
            <div>4) B → A : E(PR_B, N₂)</div>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-4 text-xs sm:text-sm ar-block">
            <div class="p-4 rounded-xl bg-slate-950/90 border border-slate-800 space-y-1.5">
                <strong class="text-cyan-300 block">(a) Explain the protocol (3 marks):</strong>
                <p class="text-slate-200">
                    1. <span class="en-inline">A</span> يرسل هويته <span class="en-inline">ID_A</span> لـ <span class="en-inline">B</span> لبدء الاتصال.<br/>
                    2. <span class="en-inline">B</span> يولد رقم عشوائي <span class="en-inline">N₁</span> ويشفره بمفتاح <span class="en-inline">A</span> العام (<span class="en-inline">PU_A</span>) ويرسله لـ <span class="en-inline">A</span>.<br/>
                    3. <span class="en-inline">A</span> يفك <span class="en-inline">N₁</span> بمفتاحه الخاص (<span class="en-inline">PR_A</span>) ويعيد تشفيره بـ <span class="en-inline">PR_A</span> لإثبات هويته، ويرسل معه تحدي جديد <span class="en-inline">N₂</span> مشفر بمفتاح <span class="en-inline">B</span> العام (<span class="en-inline">PU_B</span>).<br/>
                    4. <span class="en-inline">B</span> يتحقق من <span class="en-inline">N₁</span> بـ <span class="en-inline">PU_A</span>، ويفك <span class="en-inline">N₂</span> بـ <span class="en-inline">PR_B</span> ويرسله موقعاً بـ <span class="en-inline">PR_B</span> لإثبات هويته لـ <span class="en-inline">A</span>.
                </p>
            </div>
            <div class="p-4 rounded-xl bg-slate-950/90 border border-slate-800 space-y-1.5">
                <strong class="text-emerald-300 block">(b) Unilateral or Mutual authentication? (3 marks):</strong>
                <p class="text-slate-200">
                    <strong class="text-emerald-400 en-inline">Mutual Authentication</strong> (مصادقة متبادلة)، لأن الطرفين أثبتا هويتهما لبعضهما:<br/>
                    • <span class="en-inline">A</span> أثبت امتلاكه لـ <span class="en-inline">PR_A</span> بفك وتوقيع <span class="en-inline">N₁</span>.<br/>
                    • <span class="en-inline">B</span> أثبت امتلاكه لـ <span class="en-inline">PR_B</span> بفك وتوقيع <span class="en-inline">N₂</span>.
                </p>
            </div>
            <div class="p-4 rounded-xl bg-slate-950/90 border border-rose-500/40 space-y-1.5">
                <strong class="text-rose-300 block">(c) Is it secure? Attack &amp; Mitigation (5 marks):</strong>
                <p class="text-slate-200">
                    <strong class="text-rose-400 en-inline">Insecure!</strong> عرضة لهجوم <strong class="en-inline text-amber-300">Man-in-the-Middle (MITM) / Identity Binding &amp; Reflection / Oracle Attack</strong>:<br/>
                    • <strong>السبب:</strong> الرسائل المشفرة لا تحتوي على هويات الطرفين (<span class="en-inline">ID_A, ID_B</span>) بداخلها؛ فالمهاجم يقدر يعترض التحديات ويمررها بين الجلسات أو يستغل <span class="en-inline">A/B</span> كـ <span class="en-inline">Oracle</span> لفك أو توقيع رسائل بدون ما يعرفوا بيكلموا مين.<br/>
                    • <strong>الحل (<span class="en-inline">Mitigation</span>):</strong> ربط الهويات داخل التشفير والتوقيع (مثل <span class="en-inline">E(PU_A, N₁ || ID_B)</span> و <span class="en-inline">E(PR_A, H(N₁ || ID_A || ID_B))</span>) + استخدام <span class="en-inline">Digital Certificates (PKI)</span>.
                </p>
            </div>
            <div class="p-4 rounded-xl bg-slate-950/90 border border-amber-500/40 space-y-1.5">
                <strong class="text-amber-300 block">(d) Sequence Number Challenges (3 marks):</strong>
                <p class="text-slate-200">
                    1. <strong class="en-inline">Synchronization (Sync):</strong> لازم الطرفين يفضلوا متزامنين بدقة؛ لو باكت ضاع أو الشبكة اتفصلت الترتيب يبوظ.<br/>
                    2. <strong class="en-inline">State Storage:</strong> السيرفر مضطر يخزن آخر <span class="en-inline">Sequence number</span> لكل مستخدم.<br/>
                    3. <strong class="en-inline">Wrap-around / Reset:</strong> لو العداد وصل للحد الأقصى أو اتصفر عند إعادة التشغيل ممكن يحصل <span class="en-inline">Replay</span> لو المفتاح متغيرش.
                </p>
            </div>
        </div>
    </div>
    """

    # 2025 Q3: Precomputed 62^8 SHA-256
    exam2025_q3 = """
    <div id="exam2025-q3" class="p-6 rounded-2xl bg-slate-900/90 border border-slate-800 glow-border-cyan space-y-5">
        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2 border-b border-slate-800 pb-3">
            <div>
                <span class="px-2.5 py-0.5 rounded bg-cyan-950 border border-cyan-500/40 text-cyan-300 font-mono text-xs font-bold">Final 2025 · Question 3 (11 Marks)</span>
                <h4 class="text-lg font-bold text-white mt-1">Precomputed Hash Table (62⁸ Passwords, SHA-256) &amp; Rainbow Tables</h4>
            </div>
            <span class="text-xs font-mono text-cyan-300 bg-cyan-950/50 px-3 py-1 rounded-full border border-cyan-500/30">Topic: L4 Password Cracking</span>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-4 text-xs sm:text-sm">
            <div class="p-4 rounded-xl bg-slate-950 border border-slate-800 space-y-2 ar-block">
                <strong class="text-cyan-300 block">(a) Total Storage Space Required (3 marks):</strong>
                <ul class="space-y-1 text-slate-200 font-mono text-xs" dir="ltr">
                    <li>• Charset N = 26 (A-Z) + 26 (a-z) + 10 (0-9) = <strong>62</strong></li>
                    <li>• Passwords K = 62⁸ = <strong>218,340,105,584,896</strong> (≈ 2.1834 × 10¹⁴)</li>
                    <li>• Entry size = 8 bytes (password) + 32 bytes (SHA-256 binary) = <strong>40 bytes</strong></li>
                    <li class="text-emerald-400 font-bold">• Total = 62⁸ × 40 = 8.7336 × 10¹⁵ bytes ≈ 8.73 PB (decimal) or 7.76 PiB / 7,943 TB (binary)</li>
                </ul>
                <p class="text-[11px] text-slate-400">ملاحظة: لو افترضت SHA-256 كنص Hex (64 bytes) يبقى الإدخال 72 bytes والإجمالي ~15.72 PB.</p>
            </div>
            <div class="p-4 rounded-xl bg-slate-950 border border-slate-800 space-y-2 ar-block">
                <strong class="text-purple-300 block">(b) How Attacker Reduces Storage (3 marks):</strong>
                <p class="text-slate-200">
                    باستخدام <strong class="en-inline text-cyan-300">Rainbow Tables (Time-Memory Tradeoff)</strong>:<br/>
                    • تكوين سلاسل (<span class="en-inline">Hash Chains</span>) بالتبديل بين دالة الهاش <span class="en-inline">H</span> ودوال اختزال <span class="en-inline">Reduction Functions (R₁, R₂, ..., Rₘ)</span>.<br/>
                    • تخزين البداية <span class="en-inline">P₀</span> والنهاية <span class="en-inline">Pₘ</span> فقط ومسح كل الخطوات الوسطى ➔ يوفر المساحة بمعامل <span class="en-inline">m</span> على حساب زيادة وقت الحساب وقت البحث.
                </p>
            </div>
        </div>

        <div class="p-4 rounded-xl bg-slate-950 border border-emerald-500/30 text-xs sm:text-sm ar-block space-y-1.5">
            <strong class="text-emerald-300 block">(c) Effective Mitigation Strategies (5 marks):</strong>
            <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-2 text-xs text-slate-200 pt-1">
                <div class="p-2.5 bg-slate-900 rounded border border-slate-800"><strong class="text-cyan-300 en-inline">1. Unique Random Salt:</strong> إضافة نص عشوائي لكل يوزر قبل الهاش تبطل مفعول الـ Rainbow Table نهائياً.</div>
                <div class="p-2.5 bg-slate-900 rounded border border-slate-800"><strong class="text-cyan-300 en-inline">2. Slow Key-Stretching:</strong> استبدال SHA-256 السريعة بـ <span class="en-inline">Argon2id / bcrypt / PBKDF2</span> لتبطيء الحساب.</div>
                <div class="p-2.5 bg-slate-900 rounded border border-slate-800"><strong class="text-cyan-300 en-inline">3. Secret Pepper + Length + MFA:</strong> مفتاح سري في HSM، وزيادة طول الباسورد (≥12 حرف)، وتفعيل <span class="en-inline">MFA</span>.</div>
            </div>
        </div>
    </div>
    """

    # 2025 Q4: DB Matrix & SQL DCL
    exam2025_q4 = """
    <div id="exam2025-q4" class="p-6 rounded-2xl bg-slate-900/90 border border-slate-800 glow-border-cyan space-y-5">
        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2 border-b border-slate-800 pb-3">
            <div>
                <span class="px-2.5 py-0.5 rounded bg-purple-950 border border-purple-500/40 text-purple-300 font-mono text-xs font-bold">Final 2025 · Question 4 (15 Marks)</span>
                <h4 class="text-lg font-bold text-white mt-1">Relational DB Access Control Matrix, ACLs &amp; SQL DCL</h4>
            </div>
            <span class="text-xs font-mono text-purple-300 bg-purple-950/50 px-3 py-1 rounded-full border border-purple-500/30">Topic: L5 DAC &amp; SQL</span>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-4 text-xs sm:text-sm ar-block">
            <div class="p-4 rounded-xl bg-slate-950 border border-slate-800 space-y-1.5">
                <strong class="text-cyan-300 block">(a) Model &amp; Main Drawbacks (3 marks):</strong>
                <p class="text-slate-200">
                    النموذج: <strong class="en-inline text-white">Discretionary Access Control (DAC)</strong>.<br/>
                    <strong>أهم عيوبه:</strong> 1) عرضة لهجمات <span class="en-inline">Trojan Horse</span> (لأن البرنامج يرث صلاحيات المستخدم). 2) لا يمنع تسريب البيانات بعد قراءتها (<span class="en-inline">No Information Flow Control</span>). 3) صعوبة الإدارة والتدقيق مع كبر حجم المصفوفة.
                </p>
            </div>
            <div class="p-4 rounded-xl bg-slate-950 border border-slate-800 space-y-1.5">
                <strong class="text-emerald-300 block">(b) Other Access Control Models (2 marks):</strong>
                <p class="text-slate-200">
                    • <strong class="en-inline">MAC</strong> (Mandatory — تصاريح وملصقات أمان)<br/>
                    • <strong class="en-inline">RBAC</strong> (Role-Based — حسب الدور الوظيفي)<br/>
                    • <strong class="en-inline">ABAC</strong> (Attribute-Based — حسب السمات والوقت والمكان)
                </p>
            </div>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-4 text-xs">
            <div class="p-4 rounded-xl bg-slate-950 border border-slate-800 space-y-1.5 font-mono">
                <strong class="text-amber-300 block font-sans text-sm">(c) Access Control Lists — ACLs (3 marks):</strong>
                <div class="text-slate-200">• <strong>ACL(Table1):</strong> Alice: {Read, Write}, Bob: {Read (col 3)}, Charlie: {Write}</div>
                <div class="text-slate-200">• <strong>ACL(Table2):</strong> Alice: {Read}, Charlie: {Read}</div>
                <div class="text-slate-200">• <strong>ACL(Table3):</strong> Bob: {Write}, Charlie: {Read}</div>
            </div>
            <div class="p-4 rounded-xl bg-slate-950 border border-slate-800 space-y-1.5 font-mono text-cyan-300">
                <strong class="text-cyan-400 block font-sans text-sm">(d) SQL DCL Implementation (5 marks):</strong>
                <div>GRANT SELECT, INSERT, UPDATE, DELETE ON Table1 TO Alice;</div>
                <div>GRANT SELECT ON Table2 TO Alice;</div>
                <div>GRANT SELECT (column3) ON Table1 TO Bob;</div>
                <div>GRANT INSERT, UPDATE, DELETE ON Table3 TO Bob;</div>
                <div>GRANT INSERT, UPDATE, DELETE ON Table1 TO Charlie;</div>
                <div>GRANT SELECT ON Table2, Table3 TO Charlie;</div>
            </div>
        </div>

        <div class="p-4 rounded-xl bg-slate-950 border border-slate-800 text-xs sm:text-sm ar-block">
            <strong class="text-rose-300 block mb-1">(e) CASCADE vs. RESTRICT in REVOKE (2 marks):</strong>
            <p class="text-slate-200">
                • <strong class="en-inline text-rose-400">CASCADE:</strong> سحب متسلسل — يسحب الصلاحية من المستخدم <strong>وكل من أخذها منه</strong> بالتبعية (<span class="en-inline">Recursive</span>).<br/>
                • <strong class="en-inline text-amber-300">RESTRICT:</strong> سحب آمن — يرفض ويفشل أمر الـ <span class="en-inline">REVOKE</span> فوراً إذا وجدت أي صلاحيات تابعة مُنحت لآخرين.
            </p>
        </div>
    </div>
    """

    exam2023_header = """
    <div class="p-4 rounded-xl bg-amber-950/40 border border-amber-500/40 flex items-center justify-between mt-6">
        <div>
            <span class="text-xs font-mono text-amber-300 font-bold uppercase">Exam Paper #2</span>
            <h3 class="text-xl font-extrabold text-white">Final Exam (23/01/2023) — Academic Year 2022–2023 (50 Marks)</h3>
            <p class="text-xs font-mono text-slate-400">Instructors: Dr. Tamer Mostafa &amp; Dr. Alshaimaa Abo-alian</p>
        </div>
        <span class="px-3 py-1 rounded-full bg-amber-500 text-slate-950 font-mono text-xs font-bold">5 Questions</span>
    </div>
    """

    # 2023 Q1: 10 MCQs
    exam2023_q1 = """
    <div id="exam2023-q1" class="p-6 rounded-2xl bg-slate-900/90 border border-slate-800 glow-border-cyan space-y-5">
        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3 border-b border-slate-800 pb-4">
            <div>
                <span class="px-2.5 py-0.5 rounded bg-amber-950/80 border border-amber-500/40 text-amber-300 font-mono text-xs font-semibold">
                    Final 2023 · Question 1 (10 Marks)
                </span>
                <h4 class="text-xl font-bold text-white mt-1">10 Official MCQs (i–x) with Arabic+English Explanations</h4>
            </div>
            <div class="flex items-center gap-2">
                <span id="examMCQScoreBadge" class="px-3 py-1 rounded-full bg-emerald-950/80 text-emerald-300 border border-emerald-500/40 font-mono text-xs font-bold">
                    0 / 10 Solved
                </span>
                <button onclick="revealAllExamMCQSolutions()" class="px-3 py-1 rounded-lg bg-slate-800 hover:bg-slate-700 text-xs font-mono text-cyan-300 border border-slate-700">
                    👀 Reveal All Answers
                </button>
            </div>
        </div>
        <div id="examMCQContainer" class="space-y-4"></div>
    </div>
    """

    # 2023 Q2: RSA Chosen Ciphertext + Decryption
    exam2023_q2 = """
    <div id="exam2023-q2" class="p-6 rounded-2xl bg-slate-900/90 border border-slate-800 glow-border-cyan space-y-5">
        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2 border-b border-slate-800 pb-3">
            <div>
                <span class="px-2.5 py-0.5 rounded bg-amber-950 border border-amber-500/40 text-amber-300 font-mono text-xs font-bold">Final 2023 · Question 2 (10 Marks)</span>
                <h4 class="text-lg font-bold text-white mt-1">RSA Chosen Ciphertext Attack &amp; RSA Decryption</h4>
            </div>
            <span class="text-xs font-mono text-amber-300 bg-amber-950/50 px-3 py-1 rounded-full border border-amber-500/30">Topic: L3 RSA Math</span>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-4 text-xs sm:text-sm">
            <div class="p-4 rounded-xl bg-slate-950 border border-slate-800 space-y-2 ar-block">
                <strong class="text-cyan-300 block">(a) Chosen Ciphertext Attack on RSA (5 marks):</strong>
                <p class="text-slate-300">بوب معاه <span class="en-inline">Z = rᵉ mod n</span>، <span class="en-inline">X = Z·C mod n</span>، <span class="en-inline">t = r⁻¹ mod n</span>، وأليس وقّعت <span class="en-inline">X</span> ورجّعت <span class="en-inline">Y = Xᵈ mod n</span>. إزاي يجيب <span class="en-inline">M</span>؟</p>
                <div class="p-3 rounded bg-slate-900 border border-slate-800 font-mono text-xs text-emerald-300 space-y-1" dir="ltr">
                    <div>Y = Xᵈ mod n = (Z · C)ᵈ mod n = (rᵉ · C)ᵈ mod n</div>
                    <div>Y ≡ r^(e·d) · Cᵈ ≡ r · M (mod n)  [since r^(ed)≡r, Cᵈ≡M]</div>
                    <div class="text-amber-300 font-bold">Multiply by t = r⁻¹ mod n:</div>
                    <div class="text-cyan-300 font-bold">M = (Y · t) mod n = (r · M · r⁻¹) mod n</div>
                </div>
                <p class="text-slate-300">النتيجة: بوب يضرب <span class="en-inline">Y × t mod n</span> فيحصل على الرسالة الأصلية <span class="en-inline">M</span>!</p>
            </div>

            <div class="p-4 rounded-xl bg-slate-950 border border-slate-800 space-y-2 ar-block">
                <strong class="text-amber-300 block">(b) RSA Decryption: C=10, e=5, n=35, φ(35)=24 (5 marks):</strong>
                <div class="p-3 rounded bg-slate-900 border border-slate-800 font-mono text-xs text-slate-200 space-y-1" dir="ltr">
                    <div>1) Find d: e × d ≡ 1 (mod φ(n)) → 5 × d ≡ 1 (mod 24)</div>
                    <div class="text-emerald-300">   Since 5 × 5 = 25 ≡ 1 (mod 24) ⇒ <strong>d = 5</strong></div>
                    <div>2) Compute M = Cᵈ mod n = 10⁵ mod 35:</div>
                    <div>   10² = 100 ≡ 30 ≡ -5 (mod 35)</div>
                    <div>   10⁴ ≡ (-5)² = 25 (mod 35)</div>
                    <div>   10⁵ ≡ 25 × 10 = 250 ≡ 250 - (35×7) = 250 - 245 = <strong>5</strong></div>
                    <div class="text-cyan-300 font-bold pt-1">Answer: Plaintext M = 5</div>
                </div>
            </div>
        </div>
    </div>
    """

    # 2023 Q3: Diffie-Hellman
    exam2023_q3 = """
    <div id="exam2023-q3" class="p-6 rounded-2xl bg-slate-900/90 border border-slate-800 glow-border-cyan space-y-5">
        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2 border-b border-slate-800 pb-3">
            <div>
                <span class="px-2.5 py-0.5 rounded bg-amber-950 border border-amber-500/40 text-amber-300 font-mono text-xs font-bold">Final 2023 · Question 3 (10 Marks)</span>
                <h4 class="text-lg font-bold text-white mt-1">Diffie-Hellman Key Exchange (q = 11, α = 2)</h4>
            </div>
            <span class="text-xs font-mono text-amber-300 bg-amber-950/50 px-3 py-1 rounded-full border border-amber-500/30">Topic: L3 Key Exchange</span>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-3 gap-4 text-xs sm:text-sm">
            <div class="p-4 rounded-xl bg-slate-950 border border-slate-800 space-y-2 ar-block">
                <strong class="text-cyan-300 block">i) Why 2 is a primitive root of 11? (2 marks):</strong>
                <p class="text-slate-200">لأن قوى العدد 2 باقي قسمتها على 11 (<span class="en-inline">2¹ ... 2¹⁰ mod 11</span>) بتطلع <strong>كل الأرقام من 1 لـ 10 بدون تكرار</strong>:</p>
                <div class="font-mono text-[11px] text-emerald-300 bg-slate-900 p-2 rounded" dir="ltr">
                    2¹=2, 2²=4, 2³=8, 2⁴=5, 2⁵=10,<br/>
                    2⁶=9, 2⁷=7, 2⁸=3, 2⁹=6, 2¹⁰=1
                </div>
            </div>
            <div class="p-4 rounded-xl bg-slate-950 border border-slate-800 space-y-2 ar-block">
                <strong class="text-amber-300 block">ii) If Y_A = 9, what is X_A? (4 marks):</strong>
                <div class="font-mono text-xs text-slate-200 bg-slate-900 p-2.5 rounded space-y-1" dir="ltr">
                    <div>Y_A = α^(X_A) mod q</div>
                    <div>9 = 2^(X_A) mod 11</div>
                    <div>From powers above: 2⁶ = 64 ≡ 9 (mod 11)</div>
                    <div class="text-cyan-300 font-bold">⇒ X_A = 6</div>
                </div>
            </div>
            <div class="p-4 rounded-xl bg-slate-950 border border-slate-800 space-y-2 ar-block">
                <strong class="text-emerald-300 block">iii) If Y_B = 3, shared key K? (4 marks):</strong>
                <div class="font-mono text-xs text-slate-200 bg-slate-900 p-2.5 rounded space-y-1" dir="ltr">
                    <div>K = (Y_B)^(X_A) mod q = 3⁶ mod 11</div>
                    <div>3² = 9, 3³ = 27 ≡ 5 (mod 11)</div>
                    <div>3⁶ = (3³)² ≡ 5² = 25 ≡ 3 (mod 11)</div>
                    <div class="text-emerald-400 font-bold">⇒ Shared Secret Key K = 3</div>
                </div>
            </div>
        </div>
    </div>
    """

    # 2023 Q4: Relational Schema SQL DCL
    exam2023_q4 = """
    <div id="exam2023-q4" class="p-6 rounded-2xl bg-slate-900/90 border border-slate-800 glow-border-cyan space-y-5">
        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2 border-b border-slate-800 pb-3">
            <div>
                <span class="px-2.5 py-0.5 rounded bg-purple-950 border border-purple-500/40 text-purple-300 font-mono text-xs font-bold">Final 2023 · Question 4 (15 Marks)</span>
                <h4 class="text-lg font-bold text-white mt-1">Relational DB Schema SQL DCL (User X → A, B, C, D)</h4>
            </div>
            <span class="text-xs font-mono text-purple-300 bg-purple-950/50 px-3 py-1 rounded-full border border-purple-500/30">Topic: L5 SQL DCL &amp; Roles</span>
        </div>

        <div class="p-3 rounded-xl bg-slate-950 border border-slate-800 text-xs sm:text-sm ar-block">
            <strong class="text-cyan-300">النموذج والمستوى:</strong> النموذج المستخدم هو <strong class="en-inline text-white">Discretionary Access Control (DAC)</strong> (بالإضافة لـ <span class="en-inline">RBAC</span> في نقطة c). الصلاحيات (a–e) على مستوى العلاقات (<strong class="en-inline">Relation level</strong>)، بينما (f) لتعديل هيكل الجداول على مستوى الحساب/المخطط (<strong class="en-inline">Account / Relation-DDL level</strong>).
        </div>

        <div class="p-4 rounded-xl bg-slate-950 border border-slate-800 font-mono text-xs text-cyan-300 space-y-2.5 overflow-x-auto">
            <div><span class="text-amber-300 font-bold">-- a) Account A retrieves/deletes any relation except WORK_ON + WITH GRANT OPTION (Relation Level)</span><br/>
            GRANT SELECT, DELETE ON EMPLOYEE, DEPARTMENT, PROJECT TO A WITH GRANT OPTION;</div>

            <div><span class="text-amber-300 font-bold">-- b) Account A propagates DELETE on PROJECT to Account C (Relation Level)</span><br/>
            GRANT DELETE ON PROJECT TO C; <span class="text-slate-400">-- (executed by Account A)</span></div>

            <div><span class="text-amber-300 font-bold">-- c) B &amp; C members of "HR" role modifying only Mgr_ssn of DEPARTMENT (RBAC + Column Level)</span><br/>
            CREATE ROLE HR;<br/>
            GRANT UPDATE (Mgr_ssn) ON DEPARTMENT TO HR;<br/>
            GRANT HR TO B, C;</div>

            <div><span class="text-amber-300 font-bold">-- d) Account D retrieves WORK_ON only for EMPLOYEE tuples with Salary &lt;= 3000 (Row-Level via View)</span><br/>
            CREATE VIEW WORK_ON_LOW_SAL AS<br/>
            SELECT W.* FROM WORK_ON W JOIN EMPLOYEE E ON W.Essn = E.SSN WHERE E.Salary &lt;= 3000;<br/>
            GRANT SELECT ON WORK_ON_LOW_SAL TO D;</div>

            <div><span class="text-amber-300 font-bold">-- e) DBA cancels deletion privilege of Account A (CASCADE also revokes C's propagated DELETE)</span><br/>
            REVOKE DELETE ON EMPLOYEE, DEPARTMENT, PROJECT FROM A CASCADE;</div>

            <div><span class="text-amber-300 font-bold">-- f) DBA allows Account B to add, modify or delete attributes of any table (Account / ALTER Level)</span><br/>
            GRANT ALTER ON EMPLOYEE, DEPARTMENT, PROJECT, WORK_ON TO B;</div>
        </div>
    </div>
    """

    # 2023 Q5: Asymmetric Auth Protocol
    exam2023_q5 = """
    <div id="exam2023-q5" class="p-6 rounded-2xl bg-slate-900/90 border border-slate-800 glow-border-cyan space-y-4">
        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2 border-b border-slate-800 pb-3">
            <div>
                <span class="px-2.5 py-0.5 rounded bg-amber-950 border border-amber-500/40 text-amber-300 font-mono text-xs font-bold">Final 2023 · Question 5 (5 Marks)</span>
                <h4 class="text-lg font-bold text-white mt-1">Asymmetric Challenge-Response Protocol</h4>
            </div>
            <span class="text-xs font-mono text-amber-300 bg-amber-950/50 px-3 py-1 rounded-full border border-amber-500/30">Topic: L4 Auth Protocols</span>
        </div>

        <div class="p-3 rounded-xl bg-slate-950 border border-slate-800 font-mono text-xs text-cyan-300">
            1) A → B : ID_A &nbsp;|&nbsp; 2) B → A : R₁ &nbsp;|&nbsp; 3) A → B : E(PR_A, R₁)
        </div>

        <div class="grid grid-cols-1 md:grid-cols-3 gap-4 text-xs sm:text-sm ar-block">
            <div class="p-4 rounded-xl bg-slate-950 border border-slate-800">
                <strong class="text-cyan-300 block mb-1">a) Explain the protocol:</strong>
                <p class="text-slate-200"><span class="en-inline">A</span> يطلب المصادقة بإرسال <span class="en-inline">ID_A</span>. <span class="en-inline">B</span> يرسل تحدي عشوائي <span class="en-inline">R₁</span> في العلن. <span class="en-inline">A</span> يوقعه بمفتاحه الخاص <span class="en-inline">PR_A</span> ويرجعه، و<span class="en-inline">B</span> يتحقق منه بمفتاح <span class="en-inline">A</span> العام <span class="en-inline">PU_A</span>.</p>
            </div>
            <div class="p-4 rounded-xl bg-slate-950 border border-slate-800">
                <strong class="text-amber-300 block mb-1">b) Unilateral or Mutual?</strong>
                <p class="text-slate-200"><strong class="text-amber-400 en-inline">Unilateral Authentication</strong> (أحادية الاتجاه): لأن <span class="en-inline">A</span> فقط هو اللي أثبت هويته لـ <span class="en-inline">B</span>، بينما <span class="en-inline">B</span> لم يثبت هويته لـ <span class="en-inline">A</span>.</p>
            </div>
            <div class="p-4 rounded-xl bg-slate-950 border border-rose-500/40">
                <strong class="text-rose-300 block mb-1">c) Is it secure? Attack?</strong>
                <p class="text-slate-200"><strong class="text-rose-400 en-inline">Insecure!</strong> 1) عرضة لانتحال شخصية <span class="en-inline">B / MITM</span> لعدم مصادقة <span class="en-inline">B</span>. 2) عرضة لهجوم <strong class="en-inline">Chosen-Plaintext / Signing Oracle Attack</strong> لأن أي حد يقدر يبعت لـ <span class="en-inline">A</span> رسالة على إنها <span class="en-inline">R₁</span> وياخد توقيع <span class="en-inline">A</span> (<span class="en-inline">E(PR_A, R₁)</span>) عليها!</p>
            </div>
        </div>
    </div>
    """

    # Bonus BLP Matrix Section
    blp_html = """
    <div id="exam-sec-blp" class="p-6 rounded-2xl bg-slate-900/90 border border-emerald-500/40 space-y-5 mt-6">
        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2 border-b border-slate-800 pb-3">
            <div>
                <span class="px-2.5 py-0.5 rounded bg-emerald-950 border border-emerald-500/40 text-emerald-300 font-mono text-xs font-bold">Past Paper Bonus · Bell-LaPadula (MAC)</span>
                <h4 class="text-lg font-bold text-white mt-1">University File System Access Control &amp; 8-Row BLP Table</h4>
            </div>
            <span class="text-xs font-mono text-emerald-300 bg-emerald-950/50 px-3 py-1 rounded-full border border-emerald-500/30">Topic: L5 WURD Rules</span>
        </div>

        <p class="ar-block text-xs sm:text-sm text-slate-300">
            <strong>القاعدة (<span class="en-inline">WURD</span>):</strong>
            • <strong class="en-inline text-cyan-300">No Read Up:</strong> القراءة مسموحة لو <span class="en-inline">Clearance(S) ≥ Class(O)</span> ·
            • <strong class="en-inline text-purple-300">No Write Down:</strong> الكتابة مسموحة لو <span class="en-inline">Clearance(S) ≤ Class(O)</span>.
            <br/>ترتيب المستويات: <span class="en-inline font-mono text-amber-300">TS &gt; S &gt; C &gt; U</span>
        </p>

        <div class="overflow-x-auto">
            <table class="w-full text-xs font-mono border-collapse border border-slate-700 text-left">
                <thead>
                    <tr class="bg-slate-800 text-cyan-300">
                        <th class="p-2 border border-slate-700">User (Clearance)</th>
                        <th class="p-2 border border-slate-700">File (Class.)</th>
                        <th class="p-2 border border-slate-700">READ</th>
                        <th class="p-2 border border-slate-700">WRITE</th>
                        <th class="p-2 border border-slate-700">السبب بالعربي (BLP)</th>
                    </tr>
                </thead>
                <tbody class="divide-y divide-slate-800">
                    <tr><td class="p-2 text-white font-bold">Prof. Smith (TS)</td><td class="p-2">FileA (S)</td><td class="p-2 text-emerald-400 font-bold">Allowed</td><td class="p-2 text-rose-400 font-bold">Denied</td><td class="p-2 ar-block text-slate-300 font-sans">TS ≥ S يقرأ، لكن ممنوع Write Down</td></tr>
                    <tr class="bg-slate-900/40"><td class="p-2 text-white font-bold">Prof. Smith (TS)</td><td class="p-2">FileB (C)</td><td class="p-2 text-emerald-400 font-bold">Allowed</td><td class="p-2 text-rose-400 font-bold">Denied</td><td class="p-2 ar-block text-slate-300 font-sans">TS ≥ C يقرأ، لكن ممنوع Write Down</td></tr>
                    <tr><td class="p-2 text-white font-bold">TA1 (S)</td><td class="p-2">FileA (S)</td><td class="p-2 text-emerald-400 font-bold">Allowed</td><td class="p-2 text-emerald-400 font-bold">Allowed</td><td class="p-2 ar-block text-slate-300 font-sans">نفس المستوى (S = S) يسمح بالاثنين</td></tr>
                    <tr class="bg-slate-900/40"><td class="p-2 text-white font-bold">TA1 (S)</td><td class="p-2">FileB (C)</td><td class="p-2 text-emerald-400 font-bold">Allowed</td><td class="p-2 text-rose-400 font-bold">Denied</td><td class="p-2 ar-block text-slate-300 font-sans">S ≥ C يقرأ، وممنوع يكتب لتحت</td></tr>
                    <tr><td class="p-2 text-white font-bold">Student1 (C)</td><td class="p-2">FileA (S)</td><td class="p-2 text-rose-400 font-bold">Denied</td><td class="p-2 text-emerald-400 font-bold">Allowed</td><td class="p-2 ar-block text-slate-300 font-sans">ممنوع Read Up، مسموح Write Up (Blind write)</td></tr>
                    <tr class="bg-slate-900/40"><td class="p-2 text-white font-bold">Student1 (C)</td><td class="p-2">FileB (C)</td><td class="p-2 text-emerald-400 font-bold">Allowed</td><td class="p-2 text-emerald-400 font-bold">Allowed</td><td class="p-2 ar-block text-slate-300 font-sans">نفس المستوى (C = C) يسمح بالاثنين</td></tr>
                    <tr><td class="p-2 text-white font-bold">Student2 (U)</td><td class="p-2">FileA (S)</td><td class="p-2 text-rose-400 font-bold">Denied</td><td class="p-2 text-emerald-400 font-bold">Allowed</td><td class="p-2 ar-block text-slate-300 font-sans">U &lt; S ممنوع قراءة، U ≤ S يكتب لفوق</td></tr>
                    <tr class="bg-slate-900/40"><td class="p-2 text-white font-bold">Student2 (U)</td><td class="p-2">FileB (C)</td><td class="p-2 text-rose-400 font-bold">Denied</td><td class="p-2 text-emerald-400 font-bold">Allowed</td><td class="p-2 ar-block text-slate-300 font-sans">U &lt; C ممنوع قراءة، U ≤ C يكتب لفوق</td></tr>
                </tbody>
            </table>
        </div>
    </div>
    """

    return "\n".join([
        exam2025_header, exam2025_q1, exam2025_q2, exam2025_q3, exam2025_q4,
        exam2023_header, exam2023_q1, exam2023_q2, exam2023_q3, exam2023_q4, exam2023_q5,
        blp_html
    ])
