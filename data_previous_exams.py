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

EXAM_TF_2024 = [
    {
        "id": 1,
        "q": "In case of inference attacks, it is possible to access the detailed confidential information about specific individuals from a sequence of statistical queries.",
        "ans": "True",
        "lecture_ref": "L5",
        "explanation": "صح (<strong class='en-inline'>True</strong>): في هجوم الـ <span class='en-inline'>Inference Attack</span>، المهاجم يقدر يستنتج معلومات سرية عن أفراد محددين عن طريق إرسال سلسلة من الاستعلامات الإحصائية (<span class='en-inline'>Statistical Queries</span>)."
    },
    {
        "id": 2,
        "q": "The main motivation of attribute-based access control is to control the flow of information.",
        "ans": "False",
        "lecture_ref": "L5",
        "explanation": "غلط (<strong class='en-inline'>False</strong>): التصحيح هو <strong class='en-inline'>Mandatory Access Control (MAC)</strong> — التحكم الإجباري (<span class='en-inline'>MAC</span>) هو اللي هدفه الرئيسي التحكم في تدفق المعلومات (<span class='en-inline'>Information Flow Control</span>)، أما <span class='en-inline'>ABAC</span> فيعتمد على سمات المستخدم والمورد والبيئة."
    },
    {
        "id": 3,
        "q": "The *-property rule of Bell-LaPadula Model states that subjects can write to objects with only a matching security level.",
        "ans": "False",
        "lecture_ref": "L5",
        "explanation": "غلط (<strong class='en-inline'>False</strong>): قاعدة <span class='en-inline'>★-property (No Write Down)</span> تسمح بالكتابة في مستوى أمان <strong>مطابق أو أعلى</strong> (<span class='en-inline'>matching or higher security level: Clearance(S) ≤ Class(O)</span>)، وليس المطابق فقط."
    },
    {
        "id": 4,
        "q": "In the capability list, each object is associated with a list that indicates for each subject the access rights that the subject has on this object.",
        "ans": "False",
        "lecture_ref": "L5",
        "explanation": "غلط (<strong class='en-inline'>False</strong>): التصحيح هو <strong class='en-inline'>Access Control List (ACL)</strong>. أما في الـ <span class='en-inline'>Capability List</span> فكل <strong class='en-inline'>Subject</strong> هو اللي بيكون معاه قائمة الـ <span class='en-inline'>Objects</span> وصلاحياته عليها."
    },
    {
        "id": 5,
        "q": "In the blind SQL injection attack, there is no actual transfer of data, but the attacker can reconstruct the information by sending requests and observing the resulting behavior of the database server.",
        "ans": "True",
        "lecture_ref": "L5 / Labs",
        "explanation": "صح (<strong class='en-inline'>True</strong>): في الـ <span class='en-inline'>Blind (Inferential) SQLi</span> لا يتم نقل بيانات مباشرة، بل يستنتج المهاجم المعلومات من مراقبة سلوك السيرفر أو زمن الاستجابة."
    },
    {
        "id": 6,
        "q": "Kerberos relies exclusively on public key encryption.",
        "ans": "False",
        "lecture_ref": "L4",
        "explanation": "غلط (<strong class='en-inline'>False</strong>): التصحيح هو <strong class='en-inline'>Symmetric (Secret) Key Encryption</strong>؛ بروتوكول <span class='en-inline'>Kerberos</span> يعتمد أساساً على التشفير المتماثل بمفاتيح سرية مشتركة مع الـ <span class='en-inline'>KDC / TGS</span>."
    },
    {
        "id": 7,
        "q": "Unilateral authentication protocols enable communicating parties to satisfy themselves mutually about each other's identity and to exchange session keys.",
        "ans": "False",
        "lecture_ref": "L4",
        "explanation": "غلط (<strong class='en-inline'>False</strong>): التصحيح هو <strong class='en-inline'>Mutual (Two-way) Authentication</strong>؛ لأن <span class='en-inline'>Unilateral</span> بتثبت هوية طرف واحد فقط، مش الطرفين مع بعض."
    },
    {
        "id": 8,
        "q": "Inherence-based authentication attempts to authenticate an individual based on unique physical/behavioral characteristics.",
        "ans": "True",
        "lecture_ref": "L4",
        "explanation": "صح (<strong class='en-inline'>True</strong>): المصادقة القائمة على <span class='en-inline'>Inherence</span> (الـ <span class='en-inline'>Biometrics</span>) تعتمد على السمات الجسدية أو السلوكية الفريدة للشخص مثل بصمة الإصبع أو الوجه."
    },
    {
        "id": 9,
        "q": "In offline dictionary attacks, attacker submits password guesses on specific accounts.",
        "ans": "False",
        "lecture_ref": "L4",
        "explanation": "غلط (<strong class='en-inline'>False</strong>): التصحيح هو <strong class='en-inline'>Online Dictionary / Specific Account Attacks</strong>؛ في الهجوم الأونلاين يتم إرسال تخمينات على حسابات محددة، أما <span class='en-inline'>Offline Dictionary Attack</span> فيجرب القاموس محلياً على ملف هاشات مسروق."
    },
    {
        "id": 10,
        "q": "Message authentication provides no timeliness guarantees.",
        "ans": "True",
        "lecture_ref": "L3 / L4",
        "explanation": "صح (<strong class='en-inline'>True</strong>): مصادقة الرسالة (<span class='en-inline'>Message Authentication</span>) تضمن السلامة والمصدر فقط ولا تضمن الحداثة (<span class='en-inline'>Timeliness / Freshness</span>)؛ لضمان الحداثة نحتاج <span class='en-inline'>Nonce</span> أو <span class='en-inline'>Timestamp</span> أو <span class='en-inline'>Sequence Number</span>."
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
        "concept": "L3, Hash Function Security Properties",
        "explanation": (
            "<strong>الإجابة الصحيحة: (B) <span class='en-inline'>second preimage resistant</span></strong><br>"
            "<strong>ليه B صح؟</strong> لما يكون معاك رسالة معينة (<span class='en-inline'>a given message \\(M_1\\)</span>) ومستحيل تلاقي رسالة بديلة (\\(M_2\\)) لها نفس الهاش، دي اسمها <strong class='en-inline'>Second Preimage Resistance</strong>.<br>"
            "<strong>باقي الاختيارات:</strong> <span class='en-inline'>Preimage</span> معناها معاك الهاش وعايز تجيب الأصل؛ <span class='en-inline'>Collision</span> معناها تلاقي <em>أي</em> رسالتين عشوائيتين لهم نفس الهاش."
        )
    },
    {
        "id": "ii",
        "q": "In SHA-512, the maximum message length is ______ bits and the difficulty of producing two messages having the same hash value is on the order of ______ operations.",
        "options": [
            "\\(2^{256},\\ 2^{512}\\)",
            "\\(2^{512},\\ 2^{256}\\)",
            "\\(2^{128},\\ 2^{256}\\)",
            "\\(2^{256},\\ 2^{128}\\)"
        ],
        "ans": "C",
        "concept": "L3, SHA-512 Parameters & Birthday Bound",
        "explanation": (
            "<strong>الإجابة الصحيحة: (C) \\(2^{128},\\ 2^{256}\\)</strong><br>"
            "• في <span class='en-inline'>SHA-512</span>: أقصى طول للرسالة هو \\(2^{128} - 1\\) بت (على رتبة <strong>\\(2^{128}\\)</strong>).<br>"
            "• وصعوبة إيجاد رسالتين بنفس الهاش (<span class='en-inline'>Collision</span>) بـ <span class='en-inline'>Birthday Attack</span> هي \\(2^{n/2} = 2^{512/2} =\\) <strong>\\(2^{256}\\)</strong> عملية."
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
        "concept": "L3, Message Authentication (Integrity + Source)",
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
        "concept": "L4, Kerberos Ticket Granting Ticket (TGT)",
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
        "concept": "L5, Mandatory Access Control (MAC)",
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
        "concept": "L4, Challenge-Response Authentication",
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
        "concept": "L4, Time-Variant Parameters (TVPs)",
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
        "concept": "L3, Digital Signature",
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
        "concept": "L5, Access Control List (ACL)",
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
        "concept": "L5 / Labs, Blind (Inferential) SQL Injection",
        "explanation": (
            "<strong>الإجابة الصحيحة: (D) <span class='en-inline'>Blind</span></strong><br>"
            "في <strong class='en-inline'>Blind (Inferential) SQLi</strong> مفيش بيانات بترجع مباشرة، لكن المهاجم يستنتجها من سلوك الموقع أو زمن استجابة السيرفر."
        )
    }
]


def generate_exams_html():
    """Returns concise bilingual Arabic+English HTML solutions for both Final Exams + BLP bonus."""

    exam2025_header = """
    <div class="p-4 rounded-[var(--radius-card)] bg-cool-soft border border-cool/40 flex items-center justify-between"><div><h3 class="text-xl font-medium text-ink">Paper 1: Final Exam (11/01/2025), 50 Marks</h3>
        </div>
        <span class="px-3 py-1 rounded-[var(--radius-chip)] bg-cool text-accent-ink  text-xs font-bold">4 Questions</span>
    </div>
    """

    # 2025 Q1: 10 T/F
    exam2025_q1 = """
    <div id="exam2025-q1" class="p-6 rounded-[var(--radius-card)] bg-paper-2 border border-rule space-y-4"><div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2 border-b border-rule pb-3"><div><span class="px-2.5 py-0.5 rounded bg-cool-soft border border-cool/40 text-cool  text-xs font-bold">Final 2025, Question 1</span>
                <h4 class="text-lg font-bold text-ink mt-1">10 True / False Questions (Interactive + Arabic Explanation)</h4>
            </div>
            <div class="flex items-center gap-2"><span id="examTF2025ScoreBadge" class="px-3 py-1 rounded-[var(--radius-chip)] bg-ok-soft text-ok border border-ok/40  text-xs font-bold">0 / 10 Solved</span>
                <button onclick="revealAllExamTFSolutions()" class="px-3 py-1 rounded-[var(--radius-pill)] bg-paper-3 hover:bg-rule text-xs  text-cool border border-rule-2">Reveal All</button>
            </div>
        </div>
        <div id="examTF2025Container" class="space-y-3"></div>
    </div>
    """

    # 2025 Q2: Asymmetric Auth Protocol
    exam2025_q2 = """
    <div id="exam2025-q2" class="p-6 rounded-[var(--radius-card)] bg-paper-2 border border-rule space-y-5"><div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2 border-b border-rule pb-3"><div><span class="px-2.5 py-0.5 rounded bg-cool-soft border border-cool/40 text-cool  text-xs font-bold">Final 2025, Question 2 (14 Marks)</span>
                <h4 class="text-lg font-bold text-ink mt-1">Asymmetric Authentication Protocol &amp; Sequence Numbers</h4>
            </div>
            <span class="text-xs  text-cool bg-cool-soft px-3 py-1 rounded-[var(--radius-chip)] border border-cool/30">Topic: L4 Auth Protocols</span>
        </div>

        <div class="p-4 rounded-[var(--radius-card)] bg-paper-3 border border-rule font-mono text-xs text-cool space-y-1"><div class="text-muted text-[11px] mb-1">Given Protocol (N₁, N₂ are Nonces):</div>
            <div>1) A → B : ID_A</div>
            <div>2) B → A : E(PU_A, N₁)</div>
            <div>3) A → B : E(PR_A, N₁) || E(PU_B, N₂)</div>
            <div>4) B → A : E(PR_B, N₂)</div>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-4 text-xs sm:text-sm ar-block"><div class="p-4 rounded-[var(--radius-card)] bg-paper-3 border border-rule space-y-1.5"><strong class="text-cool block">(a) Explain the protocol (3 marks):</strong>
                <p class="text-ink-2">
                    1. <span class="en-inline">A</span> يرسل هويته <span class="en-inline">ID_A</span> لـ <span class="en-inline">B</span> لبدء الاتصال.<br/>
                    2. <span class="en-inline">B</span> يولد رقم عشوائي <span class="en-inline">N₁</span> ويشفره بمفتاح <span class="en-inline">A</span> العام (<span class="en-inline">PU_A</span>) ويرسله لـ <span class="en-inline">A</span>.<br/>
                    3. <span class="en-inline">A</span> يفك <span class="en-inline">N₁</span> بمفتاحه الخاص (<span class="en-inline">PR_A</span>) ويعيد تشفيره بـ <span class="en-inline">PR_A</span> لإثبات هويته، ويرسل معه تحدي جديد <span class="en-inline">N₂</span> مشفر بمفتاح <span class="en-inline">B</span> العام (<span class="en-inline">PU_B</span>).<br/>
                    4. <span class="en-inline">B</span> يتحقق من <span class="en-inline">N₁</span> بـ <span class="en-inline">PU_A</span>، ويفك <span class="en-inline">N₂</span> بـ <span class="en-inline">PR_B</span> ويرسله موقعاً بـ <span class="en-inline">PR_B</span> لإثبات هويته لـ <span class="en-inline">A</span>.
                </p>
            </div>
            <div class="p-4 rounded-[var(--radius-card)] bg-paper-3 border border-rule space-y-1.5"><strong class="text-ok block">(b) Unilateral or Mutual authentication? (3 marks):</strong>
                <p class="text-ink-2">
                    <strong class="text-ok en-inline">Mutual Authentication</strong> (مصادقة متبادلة)، لأن الطرفين أثبتا هويتهما لبعضهما:<br/>
                    <span class="en-inline">A</span> أثبت امتلاكه لـ <span class="en-inline">PR_A</span> بفك وتوقيع <span class="en-inline">N₁</span>.<br/>
                    <span class="en-inline">B</span> أثبت امتلاكه لـ <span class="en-inline">PR_B</span> بفك وتوقيع <span class="en-inline">N₂</span>.
                </p>
            </div>
            <div class="p-4 rounded-[var(--radius-card)] bg-paper-3 border border-bad/40 space-y-1.5"><strong class="text-bad block">(c) Is it secure? Attack &amp; Mitigation (5 marks):</strong>
                <p class="text-ink-2">
                    <strong class="text-bad en-inline">Insecure!</strong> عرضة لهجوم <strong class="en-inline text-accent">Man-in-the-Middle (MITM) / Identity Binding &amp; Reflection / Oracle Attack</strong>:<br/>
                    <strong>السبب:</strong> الرسائل المشفرة لا تحتوي على هويات الطرفين (<span class="en-inline">ID_A, ID_B</span>) بداخلها؛ فالمهاجم يقدر يعترض التحديات ويمررها بين الجلسات أو يستغل <span class="en-inline">A/B</span> كـ <span class="en-inline">Oracle</span> لفك أو توقيع رسائل بدون ما يعرفوا بيكلموا مين.<br/>
                    <strong>الحل (<span class="en-inline">Mitigation</span>):</strong> ربط الهويات داخل التشفير والتوقيع (مثل <span class="en-inline">E(PU_A, N₁ || ID_B)</span> و <span class="en-inline">E(PR_A, H(N₁ || ID_A || ID_B))</span>) + استخدام <span class="en-inline">Digital Certificates (PKI)</span>.
                </p>
            </div>
            <div class="p-4 rounded-[var(--radius-card)] bg-paper-3 border border-accent/40 space-y-1.5"><strong class="text-accent block">(d) Sequence Number Challenges (3 marks):</strong>
                <p class="text-ink-2">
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
    <div id="exam2025-q3" class="p-6 rounded-[var(--radius-card)] bg-paper-2 border border-rule space-y-5"><div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2 border-b border-rule pb-3"><div><span class="px-2.5 py-0.5 rounded bg-cool-soft border border-cool/40 text-cool  text-xs font-bold">Final 2025, Question 3 (11 Marks)</span>
                <h4 class="text-lg font-bold text-ink mt-1">Precomputed Hash Table (62⁸ Passwords, SHA-256) &amp; Rainbow Tables</h4>
            </div>
            <span class="text-xs  text-cool bg-cool-soft px-3 py-1 rounded-[var(--radius-chip)] border border-cool/30">Topic: L4 Password Cracking</span>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-4 text-xs sm:text-sm"><div class="p-4 rounded-[var(--radius-card)] bg-paper-3 border border-rule space-y-2 ar-block"><strong class="text-cool block">(a) Total Storage Space Required (3 marks):</strong>
                <div class="math-box text-xs sm:text-sm text-ink-2 space-y-1.5" dir="ltr">
                    <div>\\(N = 26\\text{ (A–Z)} + 26\\text{ (a–z)} + 10\\text{ (0–9)} = 62\\)</div>
                    <div>\\(K = 62^{8} = 218{,}340{,}105{,}584{,}896 \\approx 2.1834 \\times 10^{14}\\)</div>
                    <div>\\(\\text{Entry size} = 8\\text{ B (password)} + 32\\text{ B (SHA-256)} = 40\\text{ bytes}\\)</div>
                    <div class="text-ok font-semibold pt-1 border-t border-rule">$$\\text{Total} = 62^{8} \\times 40 = 8.7336 \\times 10^{15}\\text{ B} \\approx 8.73\\text{ PB} \\text{ (or } 7.76\\text{ PiB)}$$</div>
                </div>
                <p class="text-[11px] text-muted">ملاحظة: لو افترضت SHA-256 كنص Hex (\\(64\\text{ bytes}\\)) يبقى الإدخال \\(72\\text{ bytes}\\) والإجمالي \\(\\approx 15.72\\text{ PB}\\).</p>
            </div>
            <div class="p-4 rounded-[var(--radius-card)] bg-paper-3 border border-rule space-y-2 ar-block"><strong class="text-cool block">(b) How Attacker Reduces Storage (3 marks):</strong>
                <p class="text-ink-2">
                    باستخدام <strong class="en-inline text-cool">Rainbow Tables (Time-Memory Tradeoff)</strong>:<br/>
                    تكوين سلاسل (<span class="en-inline">Hash Chains</span>) بالتبديل بين دالة الهاش \\(H\\) ودوال اختزال <span class="en-inline">Reduction Functions</span> (\\(R_1, R_2, \\dots, R_m\\)).<br/>
                    تخزين البداية \\(P_0\\) والنهاية \\(P_m\\) فقط ومسح كل الخطوات الوسطى → يوفر المساحة بمعامل \\(m\\) على حساب زيادة وقت الحساب وقت البحث.
                </p>
            </div>
        </div>

        <div class="p-4 rounded-[var(--radius-card)] bg-paper-3 border border-ok/30 text-xs sm:text-sm ar-block space-y-1.5"><strong class="text-ok block">(c) Effective Mitigation Strategies (5 marks):</strong>
            <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-2 text-xs text-ink-2 pt-1"><div class="p-2.5 bg-paper-2 rounded border border-rule"><strong class="text-cool en-inline">1. Unique Random Salt:</strong> إضافة نص عشوائي لكل يوزر قبل الهاش تبطل مفعول الـ Rainbow Table نهائياً.</div>
                <div class="p-2.5 bg-paper-2 rounded border border-rule"><strong class="text-cool en-inline">2. Slow Key-Stretching:</strong> استبدال SHA-256 السريعة بـ <span class="en-inline">Argon2id / bcrypt / PBKDF2</span> لتبطيء الحساب.</div>
                <div class="p-2.5 bg-paper-2 rounded border border-rule"><strong class="text-cool en-inline">3. Secret Pepper + Length + MFA:</strong> مفتاح سري في HSM، وزيادة طول الباسورد (≥12 حرف)، وتفعيل <span class="en-inline">MFA</span>.</div>
            </div>
        </div>
    </div>
    """

    # 2025 Q4: DB Matrix & SQL DCL
    exam2025_q4 = """
    <div id="exam2025-q4" class="p-6 rounded-[var(--radius-card)] bg-paper-2 border border-rule space-y-5"><div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2 border-b border-rule pb-3"><div><span class="px-2.5 py-0.5 rounded bg-cool-soft border border-cool/40 text-cool  text-xs font-bold">Final 2025, Question 4 (15 Marks)</span>
                <h4 class="text-lg font-bold text-ink mt-1">Relational DB Access Control Matrix, ACLs &amp; SQL DCL</h4>
            </div>
            <span class="text-xs  text-cool bg-cool-soft px-3 py-1 rounded-[var(--radius-chip)] border border-cool/30">Topic: L5 DAC &amp; SQL</span>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-4 text-xs sm:text-sm ar-block"><div class="p-4 rounded-[var(--radius-card)] bg-paper-3 border border-rule space-y-1.5"><strong class="text-cool block">(a) Model &amp; Main Drawbacks (3 marks):</strong>
                <p class="text-ink-2">
                    النموذج: <strong class="en-inline text-ink">Discretionary Access Control (DAC)</strong>.<br/>
                    <strong>أهم عيوبه:</strong> 1) عرضة لهجمات <span class="en-inline">Trojan Horse</span> (لأن البرنامج يرث صلاحيات المستخدم). 2) لا يمنع تسريب البيانات بعد قراءتها (<span class="en-inline">No Information Flow Control</span>). 3) صعوبة الإدارة والتدقيق مع كبر حجم المصفوفة.
                </p>
            </div>
            <div class="p-4 rounded-[var(--radius-card)] bg-paper-3 border border-rule space-y-1.5"><strong class="text-ok block">(b) Other Access Control Models (2 marks):</strong>
                <p class="text-ink-2">
                    <strong class="en-inline">MAC</strong> (Mandatory, تصاريح وملصقات أمان)<br/>
                    <strong class="en-inline">RBAC</strong> (Role-Based, حسب الدور الوظيفي)<br/>
                    <strong class="en-inline">ABAC</strong> (Attribute-Based, حسب السمات والوقت والمكان)
                </p>
            </div>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-4 text-xs"><div class="p-4 rounded-[var(--radius-card)] bg-paper-3 border border-rule space-y-1.5 font-mono"><strong class="text-accent block font-sans text-sm">(c) Access Control Lists, ACLs (3 marks):</strong>
                <div class="text-ink-2"><strong>ACL(Table1):</strong> Alice: {Read, Write}, Bob: {Read (col 3)}, Charlie: {Write}</div>
                <div class="text-ink-2"><strong>ACL(Table2):</strong> Alice: {Read}, Charlie: {Read}</div>
                <div class="text-ink-2"><strong>ACL(Table3):</strong> Bob: {Write}, Charlie: {Read}</div>
            </div>
            <div class="p-4 rounded-[var(--radius-card)] bg-paper-3 border border-rule space-y-1.5 font-mono text-cool"><strong class="text-cool block font-sans text-sm">(d) SQL DCL Implementation (5 marks):</strong>
                <div>GRANT SELECT, INSERT, UPDATE, DELETE ON Table1 TO Alice;</div>
                <div>GRANT SELECT ON Table2 TO Alice;</div>
                <div>GRANT SELECT (column3) ON Table1 TO Bob;</div>
                <div>GRANT INSERT, UPDATE, DELETE ON Table3 TO Bob;</div>
                <div>GRANT INSERT, UPDATE, DELETE ON Table1 TO Charlie;</div>
                <div>GRANT SELECT ON Table2, Table3 TO Charlie;</div>
            </div>
        </div>

        <div class="p-4 rounded-[var(--radius-card)] bg-paper-3 border border-rule text-xs sm:text-sm ar-block"><strong class="text-bad block mb-1">(e) CASCADE vs. RESTRICT in REVOKE (2 marks):</strong>
            <p class="text-ink-2">
                <strong class="en-inline text-bad">CASCADE:</strong> سحب متسلسل, يسحب الصلاحية من المستخدم <strong>وكل من أخذها منه</strong> بالتبعية (<span class="en-inline">Recursive</span>).<br/>
                <strong class="en-inline text-accent">RESTRICT:</strong> سحب آمن, يرفض ويفشل أمر الـ <span class="en-inline">REVOKE</span> فوراً إذا وجدت أي صلاحيات تابعة مُنحت لآخرين.
            </p>
        </div>
    </div>
    """

    exam2023_header = """
    <div class="p-4 rounded-[var(--radius-card)] bg-accent-soft border border-accent/40 flex items-center justify-between mt-6"><div><h3 class="text-xl font-medium text-ink">Paper 2: Final Exam (23/01/2023), 50 Marks</h3>
        </div>
        <span class="px-3 py-1 rounded-[var(--radius-chip)] bg-accent text-accent-ink  text-xs font-bold">5 Questions</span>
    </div>
    """

    # 2023 Q1: 10 MCQs
    exam2023_q1 = """
    <div id="exam2023-q1" class="p-6 rounded-[var(--radius-card)] bg-paper-2 border border-rule space-y-5"><div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3 border-b border-rule pb-4"><div><span class="px-2.5 py-0.5 rounded bg-accent-soft border border-accent/40 text-accent  text-xs font-semibold">Final 2023, Question 1 (10 Marks)
                </span>
                <h4 class="text-xl font-bold text-ink mt-1">10 Official MCQs (i to x) with Arabic+English Explanations</h4>
            </div>
            <div class="flex items-center gap-2"><span id="examMCQScoreBadge" class="px-3 py-1 rounded-[var(--radius-chip)] bg-ok-soft text-ok border border-ok/40  text-xs font-bold">0 / 10 Solved
                </span>
                <button onclick="revealAllExamMCQSolutions()" class="px-3 py-1 rounded-[var(--radius-pill)] bg-paper-3 hover:bg-rule text-xs  text-cool border border-rule-2">
                    Reveal All Answers
                </button>
            </div>
        </div>
        <div id="examMCQContainer" class="space-y-4"></div>
    </div>
    """

    # 2023 Q2: RSA Chosen Ciphertext + Decryption (مش علينا)
    exam2023_q2 = """
    <div id="exam2023-q2" class="p-6 rounded-[var(--radius-card)] bg-paper-2 border border-bad/40 space-y-4"><div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2 border-b border-rule pb-3"><div><span class="px-2.5 py-0.5 rounded bg-accent-soft border border-accent/40 text-accent text-xs font-bold">Final 2023, Question 2 (10 Marks)</span>
                <h4 class="text-lg font-bold text-ink mt-1">RSA Chosen Ciphertext Attack &amp; RSA Decryption</h4>
            </div>
            <span class="px-3 py-1 rounded-[var(--radius-chip)] bg-bad-soft text-bad border border-bad/40 text-xs font-bold">مش علينا (L3 Math)</span>
        </div>
        <div class="p-4 rounded-[var(--radius-card)] bg-paper-3 border border-rule text-xs sm:text-sm ar-block text-ink-2">
            <strong class="text-bad">مش علينا:</strong> مسائل حسابات ومعادلات التشفير وفك التشفير (<span class="en-inline">RSA Encryption / Decryption &amp; Chosen Ciphertext</span>) من المحاضرة 3 غير مقررة.
        </div>
    </div>
    """

    # 2023 Q3: Diffie-Hellman (مش علينا)
    exam2023_q3 = """
    <div id="exam2023-q3" class="p-6 rounded-[var(--radius-card)] bg-paper-2 border border-bad/40 space-y-4"><div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2 border-b border-rule pb-3"><div><span class="px-2.5 py-0.5 rounded bg-accent-soft border border-accent/40 text-accent text-xs font-bold">Final 2023, Question 3 (10 Marks)</span>
                <h4 class="text-lg font-bold text-ink mt-1">Diffie-Hellman Key Exchange (q = 11, α = 2)</h4>
            </div>
            <span class="px-3 py-1 rounded-[var(--radius-chip)] bg-bad-soft text-bad border border-bad/40 text-xs font-bold">مش علينا (L3 Math)</span>
        </div>
        <div class="p-4 rounded-[var(--radius-card)] bg-paper-3 border border-rule text-xs sm:text-sm ar-block text-ink-2">
            <strong class="text-bad">مش علينا:</strong> مسائل حسابات ومعادلات تبادل المفاتيح (<span class="en-inline">Diffie-Hellman Key Exchange</span>) من المحاضرة 3 غير مقررة.
        </div>
    </div>
    """

    # 2023 Q4: Relational Schema SQL DCL
    exam2023_q4 = """
    <div id="exam2023-q4" class="p-6 rounded-[var(--radius-card)] bg-paper-2 border border-rule space-y-5"><div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2 border-b border-rule pb-3"><div><span class="px-2.5 py-0.5 rounded bg-cool-soft border border-cool/40 text-cool  text-xs font-bold">Final 2023, Question 4 (15 Marks)</span>
                <h4 class="text-lg font-bold text-ink mt-1">Relational DB Schema SQL DCL (User X → A, B, C, D)</h4>
            </div>
            <span class="text-xs  text-cool bg-cool-soft px-3 py-1 rounded-[var(--radius-chip)] border border-cool/30">Topic: L5 SQL DCL &amp; Roles</span>
        </div>

        <div class="p-3 rounded-[var(--radius-card)] bg-paper-3 border border-rule text-xs sm:text-sm ar-block"><strong class="text-cool">النموذج والمستوى:</strong> النموذج المستخدم هو <strong class="en-inline text-ink">Discretionary Access Control (DAC)</strong> (بالإضافة لـ <span class="en-inline">RBAC</span> في نقطة c). الصلاحيات (a to e) على مستوى العلاقات (<strong class="en-inline">Relation level</strong>)، بينما (f) لتعديل هيكل الجداول على مستوى الحساب/المخطط (<strong class="en-inline">Account / Relation-DDL level</strong>).
        </div>

        <div class="p-4 rounded-[var(--radius-card)] bg-paper-3 border border-rule font-mono text-xs text-cool space-y-2.5 overflow-x-auto"><div><span class="text-accent font-bold">-- a) Account A retrieves/deletes any relation except WORK_ON + WITH GRANT OPTION (Relation Level)</span><br/>
            GRANT SELECT, DELETE ON EMPLOYEE, DEPARTMENT, PROJECT TO A WITH GRANT OPTION;</div>

            <div><span class="text-accent font-bold">-- b) Account A propagates DELETE on PROJECT to Account C (Relation Level)</span><br/>
            GRANT DELETE ON PROJECT TO C; <span class="text-muted">-- (executed by Account A)</span></div>

            <div><span class="text-accent font-bold">-- c) B &amp; C members of <code>HR</code> role modifying only Mgr_ssn of DEPARTMENT (RBAC + Column Level)</span><br/>
            CREATE ROLE HR;<br/>
            GRANT UPDATE (Mgr_ssn) ON DEPARTMENT TO HR;<br/>
            GRANT HR TO B, C;</div>

            <div><span class="text-accent font-bold">-- d) Account D retrieves WORK_ON only for EMPLOYEE tuples with Salary &lt;= 3000 (Row-Level via View)</span><br/>
            CREATE VIEW WORK_ON_LOW_SAL AS<br/>
            SELECT W.* FROM WORK_ON W JOIN EMPLOYEE E ON W.Essn = E.SSN WHERE E.Salary &lt;= 3000;<br/>
            GRANT SELECT ON WORK_ON_LOW_SAL TO D;</div>

            <div><span class="text-accent font-bold">-- e) DBA cancels deletion privilege of Account A (CASCADE also revokes C’s propagated DELETE)</span><br/>
            REVOKE DELETE ON EMPLOYEE, DEPARTMENT, PROJECT FROM A CASCADE;</div>

            <div><span class="text-accent font-bold">-- f) DBA allows Account B to add, modify or delete attributes of any table (Account / ALTER Level)</span><br/>
            GRANT ALTER ON EMPLOYEE, DEPARTMENT, PROJECT, WORK_ON TO B;</div>
        </div>
    </div>
    """

    # 2023 Q5: Asymmetric Auth Protocol
    exam2023_q5 = """
    <div id="exam2023-q5" class="p-6 rounded-[var(--radius-card)] bg-paper-2 border border-rule space-y-4"><div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2 border-b border-rule pb-3"><div><span class="px-2.5 py-0.5 rounded bg-accent-soft border border-accent/40 text-accent  text-xs font-bold">Final 2023, Question 5 (5 Marks)</span>
                <h4 class="text-lg font-bold text-ink mt-1">Asymmetric Challenge-Response Protocol</h4>
            </div>
            <span class="text-xs  text-accent bg-accent-soft px-3 py-1 rounded-[var(--radius-chip)] border border-accent/30">Topic: L4 Auth Protocols</span>
        </div>

        <div class="p-3 rounded-[var(--radius-card)] bg-paper-3 border border-rule font-mono text-xs text-cool">1) A → B : ID_A &nbsp;|&nbsp; 2) B → A : R₁ &nbsp;|&nbsp; 3) A → B : E(PR_A, R₁)
        </div>

        <div class="grid grid-cols-1 md:grid-cols-3 gap-4 text-xs sm:text-sm ar-block"><div class="p-4 rounded-[var(--radius-card)] bg-paper-3 border border-rule"><strong class="text-cool block mb-1">a) Explain the protocol:</strong>
                <p class="text-ink-2"><span class="en-inline">A</span> يطلب المصادقة بإرسال <span class="en-inline">ID_A</span>. <span class="en-inline">B</span> يرسل تحدي عشوائي <span class="en-inline">R₁</span> في العلن. <span class="en-inline">A</span> يوقعه بمفتاحه الخاص <span class="en-inline">PR_A</span> ويرجعه، و<span class="en-inline">B</span> يتحقق منه بمفتاح <span class="en-inline">A</span> العام <span class="en-inline">PU_A</span>.</p>
            </div>
            <div class="p-4 rounded-[var(--radius-card)] bg-paper-3 border border-rule"><strong class="text-accent block mb-1">b) Unilateral or Mutual?</strong>
                <p class="text-ink-2"><strong class="text-accent en-inline">Unilateral Authentication</strong> (أحادية الاتجاه): لأن <span class="en-inline">A</span> فقط هو اللي أثبت هويته لـ <span class="en-inline">B</span>، بينما <span class="en-inline">B</span> لم يثبت هويته لـ <span class="en-inline">A</span>.</p>
            </div>
            <div class="p-4 rounded-[var(--radius-card)] bg-paper-3 border border-bad/40"><strong class="text-bad block mb-1">c) Is it secure? Attack?</strong>
                <p class="text-ink-2"><strong class="text-bad en-inline">Insecure!</strong> 1) عرضة لانتحال شخصية <span class="en-inline">B / MITM</span> لعدم مصادقة <span class="en-inline">B</span>. 2) عرضة لهجوم <strong class="en-inline">Chosen-Plaintext / Signing Oracle Attack</strong> لأن أي حد يقدر يبعت لـ <span class="en-inline">A</span> رسالة على إنها <span class="en-inline">R₁</span> وياخد توقيع <span class="en-inline">A</span> (<span class="en-inline">E(PR_A, R₁)</span>) عليها!</p>
            </div>
        </div>
    </div>
    """

    # Bonus BLP Matrix Section
    blp_html = """
    <div id="exam-sec-blp" class="p-6 rounded-[var(--radius-card)] bg-paper-2 border border-ok/40 space-y-5 mt-6"><div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2 border-b border-rule pb-3"><div><span class="px-2.5 py-0.5 rounded bg-ok-soft border border-ok/40 text-ok  text-xs font-bold">Past Paper Bonus, Bell-LaPadula (MAC)</span>
                <h4 class="text-lg font-bold text-ink mt-1">University File System Access Control &amp; 8-Row BLP Table</h4>
            </div>
            <span class="text-xs  text-ok bg-ok-soft px-3 py-1 rounded-[var(--radius-chip)] border border-ok/30">Topic: L5 WURD Rules</span>
        </div>

        <p class="ar-block text-xs sm:text-sm text-ink-2">
            <strong>القاعدة (<span class="en-inline">WURD</span>):</strong>
            <strong class="en-inline text-cool">No Read Up:</strong> القراءة مسموحة لو <span class="en-inline">Clearance(S) ≥ Class(O)</span> ·
            <strong class="en-inline text-cool">No Write Down:</strong> الكتابة مسموحة لو <span class="en-inline">Clearance(S) ≤ Class(O)</span>.
            <br/>ترتيب المستويات: <span class="en-inline font-mono text-accent">TS &gt; S &gt; C &gt; U</span>
        </p>

        <div class="overflow-x-auto"><table class="w-full text-xs  border-collapse border border-rule-2 text-left">
                <thead>
                    <tr class="bg-paper-3 text-cool">
                        <th class="p-2 border border-rule-2">User (Clearance)</th>
                        <th class="p-2 border border-rule-2">File (Class.)</th>
                        <th class="p-2 border border-rule-2">READ</th>
                        <th class="p-2 border border-rule-2">WRITE</th>
                        <th class="p-2 border border-rule-2">السبب بالعربي (BLP)</th>
                    </tr>
                </thead>
                <tbody class="divide-y divide-slate-800">
                    <tr><td class="p-2 text-ink font-bold">Prof. Smith (TS)</td><td class="p-2">FileA (S)</td><td class="p-2 text-ok font-bold">Allowed</td><td class="p-2 text-bad font-bold">Denied</td><td class="p-2 ar-block text-ink-2 font-sans">TS ≥ S يقرأ، لكن ممنوع Write Down</td></tr>
                    <tr class="bg-paper-3"><td class="p-2 text-ink font-bold">Prof. Smith (TS)</td><td class="p-2">FileB (C)</td><td class="p-2 text-ok font-bold">Allowed</td><td class="p-2 text-bad font-bold">Denied</td><td class="p-2 ar-block text-ink-2 font-sans">TS ≥ C يقرأ، لكن ممنوع Write Down</td></tr>
                    <tr><td class="p-2 text-ink font-bold">TA1 (S)</td><td class="p-2">FileA (S)</td><td class="p-2 text-ok font-bold">Allowed</td><td class="p-2 text-ok font-bold">Allowed</td><td class="p-2 ar-block text-ink-2 font-sans">نفس المستوى (S = S) يسمح بالاثنين</td></tr>
                    <tr class="bg-paper-3"><td class="p-2 text-ink font-bold">TA1 (S)</td><td class="p-2">FileB (C)</td><td class="p-2 text-ok font-bold">Allowed</td><td class="p-2 text-bad font-bold">Denied</td><td class="p-2 ar-block text-ink-2 font-sans">S ≥ C يقرأ، وممنوع يكتب لتحت</td></tr>
                    <tr><td class="p-2 text-ink font-bold">Student1 (C)</td><td class="p-2">FileA (S)</td><td class="p-2 text-bad font-bold">Denied</td><td class="p-2 text-ok font-bold">Allowed</td><td class="p-2 ar-block text-ink-2 font-sans">ممنوع Read Up، مسموح Write Up (Blind write)</td></tr>
                    <tr class="bg-paper-3"><td class="p-2 text-ink font-bold">Student1 (C)</td><td class="p-2">FileB (C)</td><td class="p-2 text-ok font-bold">Allowed</td><td class="p-2 text-ok font-bold">Allowed</td><td class="p-2 ar-block text-ink-2 font-sans">نفس المستوى (C = C) يسمح بالاثنين</td></tr>
                    <tr><td class="p-2 text-ink font-bold">Student2 (U)</td><td class="p-2">FileA (S)</td><td class="p-2 text-bad font-bold">Denied</td><td class="p-2 text-ok font-bold">Allowed</td><td class="p-2 ar-block text-ink-2 font-sans">U &lt; S ممنوع قراءة، U ≤ S يكتب لفوق</td></tr>
                    <tr class="bg-paper-3"><td class="p-2 text-ink font-bold">Student2 (U)</td><td class="p-2">FileB (C)</td><td class="p-2 text-bad font-bold">Denied</td><td class="p-2 text-ok font-bold">Allowed</td><td class="p-2 ar-block text-ink-2 font-sans">U &lt; C ممنوع قراءة، U ≤ C يكتب لفوق</td></tr>
                </tbody>
            </table>
        </div>
    </div>
    """

    exam2024_header = """
    <div class="p-4 rounded-[var(--radius-card)] bg-cool-soft border border-cool/40 flex items-center justify-between mt-6"><div><h3 class="text-xl font-medium text-ink">Paper 3: Final Exam (04/01/2024), 50 Marks</h3>
        </div>
        <span class="px-3 py-1 rounded-[var(--radius-chip)] bg-cool text-accent-ink text-xs font-bold">4 Questions</span>
    </div>
    """

    # 2024 Q1: 10 T/F
    exam2024_q1 = """
    <div id="exam2024-q1" class="p-6 rounded-[var(--radius-card)] bg-paper-2 border border-rule space-y-4"><div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2 border-b border-rule pb-3"><div><span class="px-2.5 py-0.5 rounded bg-cool-soft border border-cool/40 text-cool text-xs font-bold">Final 2024, Question 1 (15 Marks)</span>
                <h4 class="text-lg font-bold text-ink mt-1">10 Official True/False &amp; Correct Statements (Interactive)</h4>
            </div>
            <div class="flex items-center gap-2"><span id="examTF2024ScoreBadge" class="px-3 py-1 rounded-[var(--radius-chip)] bg-ok-soft text-ok border border-ok/40 text-xs font-bold">0 / 10 Solved</span>
                <button onclick="revealAllExamTF2024Solutions()" class="px-3 py-1 rounded-[var(--radius-pill)] bg-paper-3 hover:bg-rule text-xs text-cool border border-rule-2">Reveal All Answers</button>
            </div>
        </div>
        <div id="examTF2024Container" class="space-y-3"></div>
    </div>
    """

    # 2024 Q2: 95^8 SHA-512 Brute-force + DB Storage + 10-bit Salt
    exam2024_q2 = r"""
    <div id="exam2024-q2" class="p-6 rounded-[var(--radius-card)] bg-paper-2 border border-rule space-y-5"><div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2 border-b border-rule pb-3"><div><span class="px-2.5 py-0.5 rounded bg-cool-soft border border-cool/40 text-cool text-xs font-bold">Final 2024, Question 2 (10 Marks)</span>
                <h4 class="text-lg font-bold text-ink mt-1">Password Brute-Force Time, SHA-512 Hash DB Size &amp; 10-Bit Salt</h4>
            </div>
            <span class="text-xs text-cool bg-cool-soft px-3 py-1 rounded-[var(--radius-chip)] border border-cool/30">Topic: L4 Password Cracking</span>
        </div>

        <p class="ar-block text-xs sm:text-sm text-ink-2">
            <strong>المعطيات:</strong> كلمات مرور من \(95\) حرف ASCII مطبوع، بطول \(L = 8\) حروف، ومعمول لها هاش بـ <span class="en-inline">SHA-512</span> (\(512\text{ bits} = 64\text{ bytes}\)).
        </p>

        <div class="grid grid-cols-1 md:grid-cols-3 gap-4 text-xs sm:text-sm"><div class="p-4 rounded-[var(--radius-card)] bg-paper-3 border border-rule space-y-2 ar-block"><strong class="text-cool block">(1) Max Brute-Force Time at \(10^6\text{ /sec}\) (3 marks):</strong>
                <div class="math-box text-xs text-ink-2 space-y-1.5" dir="ltr">
                    <div>$$K = 95^{8} = 6{,}634{,}204{,}312{,}890{,}625 \approx 6.6342 \times 10^{15}$$</div>
                    <div>$$\text{Max Time} = \frac{95^{8}}{10^{6}} \approx 6.6342 \times 10^{9}\text{ seconds}$$</div>
                    <div class="text-ok font-bold pt-1 border-t border-rule">$$\approx \frac{6.6342 \times 10^{9}}{60 \times 60 \times 24 \times 365} \approx \mathbf{210.37\text{ years}}$$</div>
                </div>
            </div>

            <div class="p-4 rounded-[var(--radius-card)] bg-paper-3 border border-rule space-y-2 ar-block"><strong class="text-accent block">(2) Hash Database Size (3 marks):</strong>
                <div class="math-box text-xs text-ink-2 space-y-1.5" dir="ltr">
                    <div>$$\text{SHA-512 Hash} = \frac{512}{8} = 64\text{ bytes}$$</div>
                    <div class="text-ok font-bold">$$\text{DB Size} = 95^{8} \times 64 \approx 4.2459 \times 10^{17}\text{ B} \approx \mathbf{424{,}589\text{ TB}}\; (\approx 424.59\text{ PB})$$</div>
                    <div class="text-[11px] text-muted pt-1 border-t border-rule">If storing (8 B password + 64 B hash = 72 B): \(95^{8} \times 72 \approx 477{,}663\text{ TB}\).</div>
                </div>
            </div>

            <div class="p-4 rounded-[var(--radius-card)] bg-paper-3 border border-rule space-y-2 ar-block"><strong class="text-ok block">(3) 10-bit Salt + Rainbow Table? (4 marks):</strong>
                <p class="text-ink-2 text-xs">
                    <strong class="text-bad en-inline">No!</strong> لا يمكن الاستفادة بفعالية من <span class="en-inline">Rainbow Table</span>:<br/>
                    لأن إضافة <span class="en-inline">10-bit Salt</span> يولّد \(2^{10} = 1{,}024\) قيمة هاش مختلفة لكل باسورد، مما يضاعف حجم الجدول المطلوب \(1{,}024\times\) ويدمر ميزة تقليل المساحة (<span class="en-inline">Time-Memory Tradeoff</span>).
                </p>
            </div>
        </div>
    </div>
    """

    # 2024 Q3: Needham-Schroeder Protocol
    exam2024_q3 = r"""
    <div id="exam2024-q3" class="p-6 rounded-[var(--radius-card)] bg-paper-2 border border-rule space-y-5"><div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2 border-b border-rule pb-3"><div><span class="px-2.5 py-0.5 rounded bg-cool-soft border border-cool/40 text-cool text-xs font-bold">Final 2024, Question 3 (10 Marks)</span>
                <h4 class="text-lg font-bold text-ink mt-1">Needham-Schroeder KDC Symmetric Authentication Protocol</h4>
            </div>
            <span class="text-xs text-cool bg-cool-soft px-3 py-1 rounded-[var(--radius-chip)] border border-cool/30">Topic: L4 Auth Protocols</span>
        </div>

        <div class="p-4 rounded-[var(--radius-card)] bg-paper-3 border border-rule font-mono text-xs text-cool space-y-1" dir="ltr">
            <div class="text-muted text-[11px] mb-1">Protocol Steps (with missing parts (a)–(e) filled in):</div>
            <div>(1) A → KDC : ID_A || <strong class="text-accent">[ (a) = ID_B ]</strong> || N₁</div>
            <div>(2) KDC → A : E(K_a, [ <strong class="text-accent">(b) = K_s</strong> || ID_A || ID_B || N₁ ]) || E(<strong class="text-accent">(c) = K_b</strong>, [ K_s || ID_A ])</div>
            <div>(3) A → B   : E(K_b, [ K_s || ID_A ])</div>
            <div>(4) B → A   : <strong class="text-accent">[ (d) = E(K_s, N₂) ]</strong></div>
            <div>(5) A → B   : E(<strong class="text-accent">(e) = K_s</strong>, f(N₂))</div>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-3 gap-4 text-xs sm:text-sm ar-block">
            <div class="p-4 rounded-[var(--radius-card)] bg-paper-3 border border-rule space-y-1.5">
                <strong class="text-accent block">Missing Values (a)–(e) (5 marks):</strong>
                <div class="font-mono text-xs text-ink-2 space-y-0.5" dir="ltr">
                    <div><strong>(a)</strong> \(ID_B\) (Responder ID)</div>
                    <div><strong>(b)</strong> \(K_s\) (New Session Key)</div>
                    <div><strong>(c)</strong> \(K_b\) (B's Master Key with KDC)</div>
                    <div><strong>(d)</strong> \(E(K_s, N_2)\) (B's Nonce Challenge)</div>
                    <div><strong>(e)</strong> \(K_s\) (Session Key)</div>
                </div>
            </div>
            <div class="p-4 rounded-[var(--radius-card)] bg-paper-3 border border-rule space-y-1.5">
                <strong class="text-cool block">1. Keys known by KDC initially (2 marks):</strong>
                <p class="text-ink-2 text-xs">
                    قبل بدء البروتوكول، الـ <span class="en-inline">KDC</span> يعرف المفاتيح السرية الدائمة المشتركة مع كل طرف فقط:<br/>
                    <span class="en-inline font-mono text-cool">K_a</span> (بين KDC و A) و <span class="en-inline font-mono text-cool">K_b</span> (بين KDC و B).
                </p>
            </div>
            <div class="p-4 rounded-[var(--radius-card)] bg-paper-3 border border-bad/40 space-y-1.5">
                <strong class="text-bad block">2. Is it secure? (3 marks):</strong>
                <p class="text-ink-2 text-xs">
                    <strong class="text-bad en-inline">Insecure!</strong> عرضة لهجوم <strong class="en-inline text-accent">Replay Attack (Denning-Sacco)</strong>:<br/>
                    لأن التذكرة \(E(K_b, [K_s \parallel ID_A])\) في الخطوة (3) لا تحتوي على <span class="en-inline">Timestamp</span>. لو مهاجم سرق مفتاح جلسة قديم \(K_s\)، يقدر يعيد إرسال الخطوة (3) لـ <span class="en-inline">B</span> وينتحل شخصية <span class="en-inline">A</span> ويكمل الخطوتين (4) و(5)!
                </p>
            </div>
        </div>
    </div>
    """

    # 2024 Q4: SQL DCL + RBAC Role Hierarchy
    exam2024_q4 = """
    <div id="exam2024-q4" class="p-6 rounded-[var(--radius-card)] bg-paper-2 border border-rule space-y-5"><div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2 border-b border-rule pb-3"><div><span class="px-2.5 py-0.5 rounded bg-cool-soft border border-cool/40 text-cool text-xs font-bold">Final 2024, Question 4 (15 Marks)</span>
                <h4 class="text-lg font-bold text-ink mt-1">University Schema SQL DCL &amp; RBAC Role Hierarchy (Student / Course / Instructor / Enrollment)</h4>
            </div>
            <span class="text-xs text-cool bg-cool-soft px-3 py-1 rounded-[var(--radius-chip)] border border-cool/30">Topic: L5 SQL DCL &amp; RBAC</span>
        </div>

        <div class="p-4 rounded-[var(--radius-card)] bg-paper-3 border border-rule font-mono text-xs text-cool space-y-3 overflow-x-auto" dir="ltr">
            <div><span class="text-accent font-bold">-- a) Account A retrieves/modifies any relation except Instructor + WITH GRANT OPTION (Relation Level)</span><br/>
            GRANT SELECT, INSERT, UPDATE, DELETE ON Student, Course, Enrollment TO A WITH GRANT OPTION;</div>

            <div><span class="text-accent font-bold">-- b) Account D retrieves Course details only for instructor "John Edward" (Row Level via VIEW + Relation Level)</span><br/>
            CREATE VIEW JohnEdward_Courses AS<br/>
            SELECT C.* FROM Course C JOIN Instructor I ON C.InstructorID = I.InstructorID<br/>
            WHERE I.Iname = 'John Edward';<br/>
            GRANT SELECT ON JohnEdward_Courses TO D;</div>

            <div><span class="text-accent font-bold">-- c) DBA cancels retrieving privilege of Account A &amp; all users who got it solely from A (Relation Level)</span><br/>
            REVOKE SELECT ON Student, Course, Enrollment FROM A CASCADE;</div>

            <div><span class="text-accent font-bold">-- d) DBA allows Account B to modify the structure of any table in the schema (Account / DDL ALTER Level)</span><br/>
            GRANT ALTER ON Student, Course, Instructor, Enrollment TO B;</div>

            <div><span class="text-accent font-bold">-- e) RBAC Role Hierarchy (DepartmentHead inherits Advisor &amp; TeachingStaff) + User Assignments</span><br/>
            CREATE ROLE DepartmentHead;<br/>
            CREATE ROLE Advisor;<br/>
            CREATE ROLE TeachingStaff;<br/><br/>
            GRANT INSERT, UPDATE, DELETE ON Instructor TO DepartmentHead;<br/>
            GRANT INSERT, UPDATE, DELETE ON Enrollment TO Advisor;<br/>
            GRANT SELECT ON Course TO Advisor;<br/>
            GRANT SELECT ON Enrollment TO TeachingStaff;<br/>
            GRANT UPDATE (Cdescription) ON Course TO TeachingStaff;<br/><br/>
            GRANT Advisor TO DepartmentHead;<br/>
            GRANT TeachingStaff TO DepartmentHead;<br/><br/>
            GRANT DepartmentHead TO B;<br/>
            GRANT Advisor TO C;<br/>
            GRANT TeachingStaff TO D;</div>
        </div>

        <div class="p-4 rounded-[var(--radius-card)] bg-paper-3 border border-ok/30 text-xs sm:text-sm ar-block space-y-1.5">
            <strong class="text-ok block">قائمة كل الصلاحيات الممنوحة للحساب B (List of Privileges for Account B):</strong>
            <ul class="list-disc list-inside text-ink-2 text-xs space-y-1">
                <li><strong>مباشرة من <span class="en-inline">DepartmentHead</span>:</strong> <span class="en-inline">Modify (INSERT, UPDATE, DELETE)</span> على جدول <span class="en-inline">Instructor</span>.</li>
                <li><strong>موروثة من <span class="en-inline">Advisor</span>:</strong> <span class="en-inline">Modify (INSERT, UPDATE, DELETE)</span> على <span class="en-inline">Enrollment</span>، و <span class="en-inline">Read (SELECT)</span> على <span class="en-inline">Course</span>.</li>
                <li><strong>موروثة من <span class="en-inline">TeachingStaff</span>:</strong> <span class="en-inline">Read (SELECT)</span> على <span class="en-inline">Enrollment</span>، و <span class="en-inline">Modify (UPDATE)</span> على عمود <span class="en-inline">Course(Cdescription)</span>.</li>
                <li><strong>من نقطة (d):</strong> <span class="en-inline">ALTER</span> على كل الجداول (<span class="en-inline">Student, Course, Instructor, Enrollment</span>).</li>
            </ul>
        </div>
    </div>
    """

    return "\n".join([
        exam2025_header, exam2025_q1, exam2025_q2, exam2025_q3, exam2025_q4,
        exam2023_header, exam2023_q1, exam2023_q2, exam2023_q3, exam2023_q4, exam2023_q5,
        exam2024_header, exam2024_q1, exam2024_q2, exam2024_q3, exam2024_q4,
        blp_html
    ])
