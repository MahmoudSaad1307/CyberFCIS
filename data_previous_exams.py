# -*- coding: utf-8 -*-
"""
Previous Exams Solved Data & HTML Generator Module
Solves 2026, 2025, 2024, and 2023 Final Exams concisely with Arabic+English explanations
and Lecture 5 slide-accurate visual diagrams (Access Matrix, ACL, Capability List, BLP, RBAC).
"""
from html import escape


def render_linked_list_svg(rows, accent="#6ea8fe", head_fill="#1e2d40"):
    """Render Stallings/Lec5-style 3-compartment linked-list diagram for ACL or Capability List."""
    label_w = 108
    start_x = 136
    node_w = 94
    gap_x = 30
    head_h = 22
    ptr_h = 18
    row_gap = 20

    max_nodes = max((len(nodes) for _, nodes in rows), default=1)
    total_w = start_x + max_nodes * node_w + max(0, max_nodes - 1) * gap_x + 16

    parts = []
    cur_y = 12
    marker_id = f"arr_{abs(hash((accent, len(rows)))) % 100000}"

    for head_label, nodes in rows:
        max_perms = max((len(perms) for _, perms in nodes), default=1)
        mid_h = max(36, 10 + 13 * max_perms)
        nh = head_h + mid_h + ptr_h

        # Row head label + arrow to first node
        parts.append(
            f'<text x="{label_w - 6}" y="{cur_y + 15}" text-anchor="end" '
            f'fill="#e6edf3" font-size="11.5" font-weight="700" font-family="ui-sans-serif, system-ui, sans-serif">'
            f'{escape(head_label)}</text>'
        )
        parts.append(
            f'<line x1="{label_w}" y1="{cur_y + 11}" x2="{start_x - 3}" y2="{cur_y + 11}" '
            f'stroke="{accent}" stroke-width="1.6" marker-end="url(#{marker_id})"/>'
        )

        for idx, (node_title, perms) in enumerate(nodes):
            nx = start_x + idx * (node_w + gap_x)
            ny = cur_y

            # Outer node box + compartment dividers
            parts.append(
                f'<rect x="{nx}" y="{ny}" width="{node_w}" height="{nh}" rx="3" '
                f'fill="#161b22" stroke="{accent}" stroke-width="1.3"/>'
            )
            parts.append(
                f'<rect x="{nx}" y="{ny}" width="{node_w}" height="{head_h}" rx="2" '
                f'fill="{head_fill}" stroke="{accent}" stroke-width="1.3"/>'
            )
            parts.append(
                f'<line x1="{nx}" y1="{ny + head_h + mid_h}" x2="{nx + node_w}" y2="{ny + head_h + mid_h}" '
                f'stroke="{accent}" stroke-width="1.1"/>'
            )
            # Node title (Subject in ACL, Object in Capability List)
            parts.append(
                f'<text x="{nx + node_w / 2}" y="{ny + 15}" text-anchor="middle" '
                f'fill="#f0f6fc" font-size="11" font-weight="700" font-family="ui-sans-serif, system-ui, sans-serif">'
                f'{escape(node_title)}</text>'
            )
            # Stacked permissions
            perm_start_y = ny + head_h + (mid_h - (len(perms) - 1) * 13) / 2 + 4
            for p_i, perm in enumerate(perms):
                parts.append(
                    f'<text x="{nx + node_w / 2}" y="{perm_start_y + p_i * 13}" text-anchor="middle" '
                    f'fill="#c9d1d9" font-size="10.5" font-weight="600" font-family="ui-monospace, monospace">'
                    f'{escape(perm)}</text>'
                )

            # Pointer compartment: dot + elbow arrow OR diagonal NULL slash
            if idx < len(nodes) - 1:
                dot_x = nx + node_w / 2
                dot_y = ny + head_h + mid_h + ptr_h / 2
                elbow_x = nx + node_w + 13
                next_top_y = ny + 11
                next_x = nx + node_w + gap_x - 3
                parts.append(f'<circle cx="{dot_x}" cy="{dot_y}" r="2.8" fill="{accent}"/>')
                parts.append(
                    f'<polyline points="{dot_x},{dot_y} {elbow_x},{dot_y} {elbow_x},{next_top_y} {next_x},{next_top_y}" '
                    f'fill="none" stroke="{accent}" stroke-width="1.5" marker-end="url(#{marker_id})"/>'
                )
            else:
                parts.append(
                    f'<line x1="{nx}" y1="{ny + nh}" x2="{nx + node_w}" y2="{ny + head_h + mid_h}" '
                    f'stroke="{accent}" stroke-width="1.2"/>'
                )

        cur_y += nh + row_gap

    total_h = cur_y - row_gap + 10
    svg = (
        f'<svg viewBox="0 0 {total_w} {total_h}" width="{total_w}" height="{total_h}" '
        f'class="max-w-full h-auto block" role="img" aria-label="Access Control Linked List Diagram">'
        f'<defs><marker id="{marker_id}" viewBox="0 0 10 10" refX="8" refY="5" '
        f'markerWidth="6" markerHeight="6" orient="auto-start-reverse">'
        f'<path d="M 0 1.5 L 9 5 L 0 8.5 z" fill="{accent}"/></marker></defs>'
        + "".join(parts)
        + '</svg>'
    )
    return f'<div class="overflow-x-auto p-3 rounded bg-paper-2 border border-rule" dir="ltr">{svg}</div>'


def render_blp_svg():
    """Render Slide 27 Bell-LaPadula vertical hierarchy diagram with No Read Up / No Write Down arrows."""
    return """<div class="overflow-x-auto p-3 rounded bg-paper-2 border border-rule flex justify-center" dir="ltr">
    <svg viewBox="0 0 360 195" width="360" height="195" class="max-w-full h-auto block" role="img" aria-label="Bell-LaPadula WURD Diagram">
        <defs>
            <marker id="blp_up" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
                <path d="M 0 1.5 L 9 5 L 0 8.5 z" fill="#f87171"/>
            </marker>
            <marker id="blp_down" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
                <path d="M 0 1.5 L 9 5 L 0 8.5 z" fill="#fbbf24"/>
            </marker>
        </defs>
        <!-- Left arrow: No read up (upward) -->
        <line x1="78" y1="168" x2="78" y2="20" stroke="#f87171" stroke-width="2" marker-end="url(#blp_up)"/>
        <text x="68" y="96" text-anchor="middle" transform="rotate(-90 68 96)" fill="#fca5a5" font-size="11.5" font-weight="700" font-family="ui-sans-serif, system-ui, sans-serif">No read up (Read Down)</text>
        <!-- Security Level Stack -->
        <rect x="108" y="14" width="144" height="32" rx="5" fill="#4c1d24" stroke="#f87171" stroke-width="1.5"/>
        <text x="180" y="34" text-anchor="middle" fill="#fecaca" font-size="12" font-weight="700" font-family="ui-sans-serif, system-ui, sans-serif">Top Secret (TS)</text>

        <rect x="108" y="56" width="144" height="32" rx="5" fill="#422a14" stroke="#fbbf24" stroke-width="1.5"/>
        <text x="180" y="76" text-anchor="middle" fill="#fde68a" font-size="12" font-weight="700" font-family="ui-sans-serif, system-ui, sans-serif">Secret (S)</text>

        <rect x="108" y="98" width="144" height="32" rx="5" fill="#17332a" stroke="#34d399" stroke-width="1.5"/>
        <text x="180" y="118" text-anchor="middle" fill="#a7f3d0" font-size="12" font-weight="700" font-family="ui-sans-serif, system-ui, sans-serif">Confidential (C)</text>

        <rect x="108" y="140" width="144" height="32" rx="5" fill="#1b2b42" stroke="#60a5fa" stroke-width="1.5"/>
        <text x="180" y="160" text-anchor="middle" fill="#bfdbfe" font-size="12" font-weight="700" font-family="ui-sans-serif, system-ui, sans-serif">Unclassified (U)</text>

        <!-- Right arrow: No write down (downward) -->
        <line x1="282" y1="20" x2="282" y2="168" stroke="#fbbf24" stroke-width="2" marker-end="url(#blp_down)"/>
        <text x="296" y="96" text-anchor="middle" transform="rotate(-90 296 96)" fill="#fde68a" font-size="11.5" font-weight="700" font-family="ui-sans-serif, system-ui, sans-serif">No write down (Write Up)</text>
    </svg>
    </div>"""


def render_rbac_hierarchy_svg():
    """Render Slide 32-style Hierarchical RBAC diagram for Final 2024 Q4(e)."""
    return """<div class="overflow-x-auto p-3 rounded bg-paper-2 border border-rule flex justify-center" dir="ltr">
    <svg viewBox="0 0 430 160" width="430" height="160" class="max-w-full h-auto block" role="img" aria-label="Hierarchical RBAC Diagram">
        <defs>
            <marker id="rbac_inh" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
                <path d="M 0 1.5 L 9 5 L 0 8.5 z" fill="#34d399"/>
            </marker>
        </defs>
        <!-- Top Role: DepartmentHead -->
        <rect x="130" y="10" width="170" height="44" rx="6" fill="#17332a" stroke="#34d399" stroke-width="1.5"/>
        <text x="215" y="29" text-anchor="middle" fill="#a7f3d0" font-size="12" font-weight="700" font-family="ui-sans-serif, system-ui, sans-serif">DepartmentHead (User B)</text>
        <text x="215" y="44" text-anchor="middle" fill="#d1fae5" font-size="10" font-family="ui-monospace, monospace">Modify(Instructor)</text>

        <!-- Inheritance lines (Junior -> Senior inheritance direction) -->
        <line x1="115" y1="98" x2="180" y2="57" stroke="#34d399" stroke-width="1.5" marker-end="url(#rbac_inh)"/>
        <line x1="315" y1="98" x2="250" y2="57" stroke="#34d399" stroke-width="1.5" marker-end="url(#rbac_inh)"/>
        <text x="215" y="82" text-anchor="middle" fill="#8b949e" font-size="9.5" font-family="ui-sans-serif, system-ui, sans-serif">inherits all rights</text>

        <!-- Junior Role 1: Advisor -->
        <rect x="14" y="100" width="186" height="48" rx="6" fill="#1b2b42" stroke="#60a5fa" stroke-width="1.5"/>
        <text x="107" y="118" text-anchor="middle" fill="#bfdbfe" font-size="11.5" font-weight="700" font-family="ui-sans-serif, system-ui, sans-serif">Advisor (User C)</text>
        <text x="107" y="133" text-anchor="middle" fill="#c9d1d9" font-size="9.5" font-family="ui-monospace, monospace">Modify(Enrollment) · Read(Course)</text>

        <!-- Junior Role 2: TeachingStaff -->
        <rect x="224" y="100" width="196" height="48" rx="6" fill="#2d2314" stroke="#fbbf24" stroke-width="1.5"/>
        <text x="322" y="118" text-anchor="middle" fill="#fde68a" font-size="11.5" font-weight="700" font-family="ui-sans-serif, system-ui, sans-serif">TeachingStaff (User D)</text>
        <text x="322" y="133" text-anchor="middle" fill="#c9d1d9" font-size="9.5" font-family="ui-monospace, monospace">Read(Enrollment) · Mod(Course.Cdesc)</text>
    </svg>
    </div>"""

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

EXAM_MCQS_2026 = [
    {
        "id": "1",
        "q": "After a ransomware attack, the IT team wipes the infected servers and restores data from a clean offline backup. This action describes which type of control?",
        "options": [
            "Compensating Controls",
            "Detective Controls",
            "Corrective Controls",
            "Preventative Controls"
        ],
        "ans": "C",
        "concept": "L1, Security Control Functions",
        "explanation": (
            "<strong>الإجابة الصحيحة: (C) <span class='en-inline'>Corrective Controls</span></strong><br>"
            "الضوابط التصحيحية (<span class='en-inline'>Corrective Controls</span>) بتشتغل <strong>بعد</strong> وقوع الحادث لاستعادة النظام والبيانات للوضع الطبيعي (مثل مسح السيرفرات المصابة واسترجاع نسخة <span class='en-inline'>Backup</span> نظيفة)."
        )
    },
    {
        "id": "2",
        "q": "Firewalls and IDS/IPS are considered:",
        "options": [
            "Physical controls",
            "Operational controls",
            "Managerial controls",
            "Technical Controls"
        ],
        "ans": "D",
        "concept": "L1, Security Control Categories",
        "explanation": (
            "<strong>الإجابة الصحيحة: (D) <span class='en-inline'>Technical Controls</span></strong><br>"
            "الـ <span class='en-inline'>Firewalls</span> والـ <span class='en-inline'>IDS/IPS</span> والتشفير هي ضوابط تقنية (<span class='en-inline'>Technical / Logical Controls</span>) تُطبق عبر الهاردوير أو السوفتوير."
        )
    },
    {
        "id": "3",
        "q": "Compliance risk occurs when:",
        "options": [
            "Customers are dissatisfied",
            "An organization breaks legal or regulatory requirements",
            "Operations are slowed down",
            "Strategic goals are not met"
        ],
        "ans": "B",
        "concept": "L1 / L2, Risk Categories",
        "explanation": (
            "<strong>الإجابة الصحيحة: (B) <span class='en-inline'>An organization breaks legal or regulatory requirements</span></strong><br>"
            "<span class='en-inline'>Compliance Risk</span> معناه مخاطر مخالفة القوانين أو اللوائح التنظيمية (مثل <span class='en-inline'>GDPR, HIPAA, PCI-DSS</span>)."
        )
    },
    {
        "id": "4",
        "q": "Which type of virus creates copies during replication that are functionally the same but have different bit patterns to evade detection?",
        "options": [
            "Macro virus",
            "Encrypted virus",
            "Polymorphic virus",
            "Metamorphic virus"
        ],
        "ans": "C",
        "concept": "L7, Virus Concealment Strategies",
        "explanation": (
            "<strong>الإجابة الصحيحة: (C) <span class='en-inline'>Polymorphic virus</span></strong><br>"
            "الـ <span class='en-inline'>Polymorphic Virus</span> يغيّر شكل الكود (<span class='en-inline'>bit patterns</span>) في كل نسخة لتجنب الـ <span class='en-inline'>Signature</span> مع بقاء الوظيفة كما هي، بينما <span class='en-inline'>Metamorphic</span> يعيد كتابة هيكلة الكود نفسه في كل جيل."
        )
    },
    {
        "id": "5",
        "q": "Password spraying targets:",
        "options": [
            "One user",
            "All users with one password",
            "Only admin accounts",
            "Many users; using many random passwords"
        ],
        "ans": "B",
        "concept": "L4, Password Attacks",
        "explanation": (
            "<strong>الإجابة الصحيحة: (B) <span class='en-inline'>All users with one password</span></strong><br>"
            "هجوم <span class='en-inline'>Password Spraying</span> يجرب باسورد واحد (أو عدد قليل من الباسوردات الشائعة) على <strong>كل الحسابات</strong> لتفادي قفل الحساب (<span class='en-inline'>Account Lockout</span>)."
        )
    },
    {
        "id": "6",
        "q": "Remote user authentication is more complex because of:",
        "options": [
            "Higher computational costs",
            "Higher communication costs",
            "Specialized hardware",
            "Additional threats like eavesdropping and replay"
        ],
        "ans": "D",
        "concept": "L4, Remote User Authentication",
        "explanation": (
            "<strong>الإجابة الصحيحة: (D) <span class='en-inline'>Additional threats like eavesdropping and replay</span></strong><br>"
            "المصادقة عن بُعد عبر الشبكة تضيف مخاطر التنصت (<span class='en-inline'>Eavesdropping</span>) وإعادة الإرسال (<span class='en-inline'>Replay Attacks</span>) والـ <span class='en-inline'>MITM</span>."
        )
    },
    {
        "id": "7",
        "q": "A suppress-replay attack occurs when:",
        "options": [
            "Nonce is predictable",
            "Timestamp becomes valid at a later time",
            "Ticket expires",
            "Sequence number resets"
        ],
        "ans": "B",
        "concept": "L4, Suppress-Replay Attack",
        "explanation": (
            "<strong>الإجابة الصحيحة: (B) <span class='en-inline'>Timestamp becomes valid at a later time</span></strong><br>"
            "في هجوم <span class='en-inline'>Suppress-Replay</span>، إذا كانت ساعة المرسل متقدمة عن ساعة المستقبل، يلتقط المهاجم رسالة/تذكرة بـ <span class='en-inline'>Timestamp</span> مستقبلي ويعيد إرسالها لاحقاً عندما يصبح هذا الوقت صالحاً."
        )
    },
    {
        "id": "8",
        "q": "In Kerberos, Ticket-Granting Ticket (TGT) is issued by:",
        "options": [
            "Authentication Server (AS)",
            "Client",
            "Application Server",
            "Ticket Granting Server (TGS)"
        ],
        "ans": "A",
        "concept": "L4, Kerberos Architecture",
        "explanation": (
            "<strong>الإجابة الصحيحة: (A) <span class='en-inline'>Authentication Server (AS)</span></strong><br>"
            "الـ <span class='en-inline'>Authentication Server (AS)</span> هو اللي بيصدر الـ <strong class='en-inline'>TGT</strong>، وبعدها العميل يقدمه للـ <span class='en-inline'>TGS</span> عشان ياخد <span class='en-inline'>Service Ticket</span>."
        )
    },
    {
        "id": "9",
        "q": "Which term describes the malicious act of displaying unwanted advertisements on a user's device, often bundled with free software?",
        "options": [
            "Adware",
            "Bloatware",
            "Malvertising",
            "Ransomware"
        ],
        "ans": "A",
        "concept": "L7, Malware Types (Adware vs Malvertising)",
        "explanation": (
            "<strong>الإجابة الصحيحة: (A) <span class='en-inline'>Adware</span></strong><br>"
            "الـ <span class='en-inline'>Adware</span> برنامج يعرض إعلانات مزعجة على جهاز المستخدم وغالباً ينزل مدمجاً مع البرامج المجانية (<span class='en-inline'>Freeware</span>). أما <span class='en-inline'>Malvertising</span> فهو حقن إعلانات خبيثة داخل مواقع ويب شرعية."
        )
    },
    {
        "id": "10",
        "q": "Which social engineering attack involves an attacker leveraging a made-up scenario to extract credentials or cause an action?",
        "options": [
            "Pharming",
            "Whaling",
            "Pretexting",
            "Watering Hole"
        ],
        "ans": "C",
        "concept": "L6, Social Engineering (Pretexting)",
        "explanation": (
            "<strong>الإجابة الصحيحة: (C) <span class='en-inline'>Pretexting</span></strong><br>"
            "الـ <span class='en-inline'>Pretexting</span> معناه تأليف قصة أو سيناريو وهمي (<span class='en-inline'>made-up scenario</span>) لإقناع الضحية بإعطاء معلومات سرية أو تنفيذ إجراء."
        )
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
    """Returns concise bilingual Arabic+English HTML solutions for 2026, 2025, 2024, and 2023 Final Exams."""

    acl_2026_svg = render_linked_list_svg([
        ("FileA", [("Prof. Smith", ["Own", "R", "W"]), ("TA1", ["R", "W"]), ("Student1", ["R"])]),
        ("FileB", [("Student2", ["Own", "R", "W"]), ("Prof. Smith", ["R"])]),
    ], accent="#fbbf24", head_fill="#332614")

    cap_2026_svg = render_linked_list_svg([
        ("Prof. Smith", [("FileA", ["Own", "R", "W"]), ("FileB", ["R"])]),
        ("TA1", [("FileA", ["R", "W"])]),
        ("Student1", [("FileA", ["R"])]),
        ("Student2", [("FileB", ["Own", "R", "W"])]),
    ], accent="#34d399", head_fill="#163026")

    blp_svg = render_blp_svg()

    acl_2025_svg = render_linked_list_svg([
        ("Table1", [("Alice", ["Read", "Write"]), ("Bob", ["Read (col 3)"]), ("Charlie", ["Write"])]),
        ("Table2", [("Alice", ["Read"]), ("Charlie", ["Read"])]),
        ("Table3", [("Bob", ["Write"]), ("Charlie", ["Read"])]),
    ], accent="#60a5fa", head_fill="#1b2b42")

    rbac_2024_svg = render_rbac_hierarchy_svg()

    exam2026_header = """
    <div class="p-4 rounded-[var(--radius-card)] bg-ok-soft border border-ok/40 flex items-center justify-between"><div><h3 class="text-xl font-medium text-ink">Final Exam (10/01/2026), 50 Marks</h3>
        </div>
        <span class="px-3 py-1 rounded-[var(--radius-chip)] bg-ok text-accent-ink text-xs font-bold">4 Questions</span>
    </div>
    """

    # 2026 Q1: 10 MCQs
    exam2026_q1 = """
    <div id="exam2026-q1" class="p-6 rounded-[var(--radius-card)] bg-paper-2 border border-rule space-y-5"><div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3 border-b border-rule pb-4"><div><span class="px-2.5 py-0.5 rounded bg-ok-soft border border-ok/40 text-ok text-xs font-semibold">Final 2026, Question 1 (10 Marks)</span>
                <h4 class="text-xl font-bold text-ink mt-1">10 Official MCQs (1 to 10) with Arabic+English Explanations</h4>
            </div>
            <div class="flex items-center gap-2"><span id="examMCQ2026ScoreBadge" class="px-3 py-1 rounded-[var(--radius-chip)] bg-ok-soft text-ok border border-ok/40 text-xs font-bold">0 / 10 Solved</span>
                <button onclick="revealAllExamMCQ2026Solutions()" class="px-3 py-1 rounded-[var(--radius-pill)] bg-paper-3 hover:bg-rule text-xs text-cool border border-rule-2">Reveal All Answers</button>
            </div>
        </div>
        <div id="examMCQ2026Container" class="space-y-4"></div>
    </div>
    """

    # 2026 Q2: Network & Wireless Incidents + DDoS + Zero Trust
    exam2026_q2 = """
    <div id="exam2026-q2" class="p-6 rounded-[var(--radius-card)] bg-paper-2 border border-rule space-y-5"><div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2 border-b border-rule pb-3"><div><span class="px-2.5 py-0.5 rounded bg-ok-soft border border-ok/40 text-ok text-xs font-bold">Final 2026, Question 2 (13 Marks)</span>
                <h4 class="text-lg font-bold text-ink mt-1">Network/Wireless Incidents, DDoS Comparison &amp; Zero-Trust Architecture</h4>
            </div>
            <span class="text-xs text-ok bg-ok-soft px-3 py-1 rounded-[var(--radius-chip)] border border-ok/30">Topic: L9 &amp; L10 Network Security</span>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-4 text-xs sm:text-sm ar-block">
            <div class="p-4 rounded-[var(--radius-card)] bg-paper-3 border border-rule space-y-2">
                <strong class="text-cool block">I-A) Identify Incidents A, B, and C (3 marks):</strong>
                <ul class="space-y-1.5 text-ink-2">
                    <li>• <strong class="text-accent en-inline">Incident A:</strong> <span class="en-inline">Deauthentication Attack (Wireless DoS)</span> — إرسال إطارات فصل مزورة.</li>
                    <li>• <strong class="text-accent en-inline">Incident B:</strong> <span class="en-inline">DNS Cache Poisoning (DNS Spoofing)</span> — تلويث ذاكرة الـ DNS لتحويل المستخدمين لموقع مزيف.</li>
                    <li>• <strong class="text-accent en-inline">Incident C:</strong> <span class="en-inline">MAC Flooding (CAM Table Overflow)</span> — إغراق جدول الـ Switch لتحويله إلى Hub.</li>
                </ul>
            </div>

            <div class="p-4 rounded-[var(--radius-card)] bg-paper-3 border border-rule space-y-2">
                <strong class="text-accent block">I-B) How Incidents A &amp; C work &amp; Why Dangerous (4 marks):</strong>
                <p class="text-ink-2 text-xs">
                    <strong class="text-cool en-inline">Incident A (Deauth Attack):</strong> إطارات الإدارة في Wi-Fi غير موثقة (بدون <span class="en-inline">802.11w/PMF</span>)، فالمهاجم ينتحل MAC الـ AP ويرسل <span class="en-inline">Deauth frames</span> لفصل الموظفين. <strong>خطورتها:</strong> تعطيل العمل (<span class="en-inline">DoS</span>)، وغالباً تُستخدم كخطوة أولى لهجوم <strong class="en-inline text-bad">Evil Twin</strong> لإجبار الضحية على الاتصال بشبكة مزيفة وسرقة بياناته.<br/><br/>
                    <strong class="text-cool en-inline">Incident C (MAC Flooding):</strong> يغمر المهاجم الـ Switch بآلاف الإطارات بعناوين <span class="en-inline">Source MAC</span> وهمية حتى يمتلئ جدول الـ <span class="en-inline">CAM Table</span>، فيتحول الـ Switch لـ <span class="en-inline">Hub Mode (Fail-open)</span> ويبث كل الترافيك لكل المنافذ. <strong>خطورتها:</strong> تمكين المهاجم من <strong class="en-inline text-bad">Sniffing</strong> كل بيانات قسم المحاسبة الحساسة بسهولة.
                </p>
            </div>
        </div>

        <div class="p-4 rounded-[var(--radius-card)] bg-paper-3 border border-rule space-y-2 text-xs sm:text-sm ar-block">
            <strong class="text-cool block">II) Comparison of DDoS Attacks (3 marks):</strong>
            <div class="overflow-x-auto">
                <table class="w-full text-xs border-collapse border border-rule-2 text-left" dir="ltr">
                    <thead>
                        <tr class="bg-paper-2 text-cool">
                            <th class="p-2 border border-rule-2">Attack</th>
                            <th class="p-2 border border-rule-2">Mechanism</th>
                            <th class="p-2 border border-rule-2">Target</th>
                            <th class="p-2 border border-rule-2">Impact on Victim</th>
                        </tr>
                    </thead>
                    <tbody class="text-ink-2">
                        <tr>
                            <td class="p-2 border border-rule-2 font-bold text-ink">SYN Flood</td>
                            <td class="p-2 border border-rule-2">Sends massive spoofed TCP <code class="text-cool">SYN</code> packets without completing the 3-way handshake (<code class="text-cool">ACK</code>).</td>
                            <td class="p-2 border border-rule-2">Layer 4 (Transport) / Server TCP backlog queue.</td>
                            <td class="p-2 border border-rule-2">Exhausts half-open connection table; legitimate users cannot connect.</td>
                        </tr>
                        <tr class="bg-paper-2">
                            <td class="p-2 border border-rule-2 font-bold text-ink">DNS Amplification</td>
                            <td class="p-2 border border-rule-2">Sends small spoofed DNS queries (victim IP as source) to open resolvers, reflecting huge responses.</td>
                            <td class="p-2 border border-rule-2">Network Bandwidth / Link capacity (Layers 3–4/7 reflectors).</td>
                            <td class="p-2 border border-rule-2">Massive volumetric traffic saturates and chokes victim's incoming bandwidth.</td>
                        </tr>
                        <tr>
                            <td class="p-2 border border-rule-2 font-bold text-ink">HTTP Flood</td>
                            <td class="p-2 border border-rule-2">Botnet sends high-rate valid-looking <code class="text-cool">HTTP GET/POST</code> requests.</td>
                            <td class="p-2 border border-rule-2">Layer 7 (Application) / Web &amp; DB servers.</td>
                            <td class="p-2 border border-rule-2">Exhausts server CPU, worker threads, and database connections.</td>
                        </tr>
                    </tbody>
                </table>
            </div>
        </div>

        <div class="p-4 rounded-[var(--radius-card)] bg-paper-3 border border-ok/30 text-xs sm:text-sm ar-block space-y-1.5">
            <strong class="text-ok block">III) Zero-Trust Architecture (ZTA) vs. Traditional Perimeter Security (3 marks):</strong>
            <p class="text-ink-2 text-xs">
                • <strong class="en-inline text-cool">Zero-Trust Architecture:</strong> يقوم على مبدأ <strong class="en-inline">"Never trust, always verify"</strong> + <span class="en-inline">Least Privilege</span> + <span class="en-inline">Micro-segmentation</span>. كل مستخدم وجهاز وطلب (حتى من داخل الشبكة) لازم يتم التحقق من هويته وحالته وصلاحيته في كل مرة.<br/>
                • <strong class="en-inline text-accent">Difference from Perimeter Security:</strong> الأمان التقليدي ("القلعة والخندق") بيثق تلقائياً في أي جهاز داخل الـ <span class="en-inline">Firewall/VPN</span>، فلو اخترق المهاجم جهازاً واحداً يقدر يتحرك أفقياً (<span class="en-inline">Lateral Movement</span>). أما <span class="en-inline">ZTA</span> فيلغي الثقة المبنية على الموقع الشبكي تماماً.
            </p>
        </div>
    </div>
    """

    # 2026 Q3: IDS Confusion Matrix + Inline vs Out-of-band + Attack ID
    exam2026_q3 = r"""
    <div id="exam2026-q3" class="p-6 rounded-[var(--radius-card)] bg-paper-2 border border-rule space-y-5"><div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2 border-b border-rule pb-3"><div><span class="px-2.5 py-0.5 rounded bg-ok-soft border border-ok/40 text-ok text-xs font-bold">Final 2026, Question 3 (15 Marks)</span>
                <h4 class="text-lg font-bold text-ink mt-1">IDS Evaluation Metrics (Confusion Matrix), Deployment Modes &amp; Attack Identification</h4>
            </div>
            <span class="text-xs text-ok bg-ok-soft px-3 py-1 rounded-[var(--radius-chip)] border border-ok/30">Topic: L6, L7 &amp; L10 IDS</span>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-4 text-xs sm:text-sm">
            <div class="p-4 rounded-[var(--radius-card)] bg-paper-3 border border-rule space-y-2 ar-block">
                <strong class="text-cool block">I-A) Metrics &amp; Formulas (4 marks):</strong>
                <div class="text-xs text-ink-2">من الجدول: \(TP = 380,\; FN = 20,\; FP = 4{,}500,\; TN = 495{,}100,\; N = 500{,}000\)</div>
                <div class="math-box text-xs text-ink space-y-1.5" dir="ltr">
                    <div>$$\text{Accuracy} = \frac{TP + TN}{TP + TN + FP + FN} = \frac{380 + 495{,}100}{500{,}000} = \mathbf{99.10\%}$$</div>
                    <div class="text-bad">$$\text{Precision} = \frac{TP}{TP + FP} = \frac{380}{380 + 4{,}500} = \frac{380}{4{,}880} \approx \mathbf{7.79\%}$$</div>
                    <div class="text-ok">$$\text{Recall (TPR)} = \frac{TP}{TP + FN} = \frac{380}{380 + 20} = \frac{380}{400} = \mathbf{95.00\%}$$</div>
                    <div>$$\text{FPR} = \frac{FP}{FP + TN} = \frac{4{,}500}{4{,}500 + 495{,}100} = \frac{4{,}500}{499{,}600} \approx \mathbf{0.90\%}$$</div>
                </div>
            </div>

            <div class="p-4 rounded-[var(--radius-card)] bg-paper-3 border border-rule space-y-3 ar-block">
                <div>
                    <strong class="text-bad block">I-B) Why Accuracy is misleading? (2 marks):</strong>
                    <p class="text-ink-2 text-xs">
                        بسبب عدم توازن البيانات الشديد (<strong class="en-inline">Class Imbalance / Base-Rate Fallacy</strong>): \(99.92\%\) من الأحداث سليمة (\(499{,}600 / 500{,}000\)) و \(0.08\%\) فقط هجمات. حتى نظام فاشل يتنبأ بـ "سليم" دائماً سيحصل على \(99.92\%\) دقة بدون اكتشاف أي هجوم!
                    </p>
                </div>
                <div>
                    <strong class="text-ok block">I-C) More realistic metrics? (2 marks):</strong>
                    <p class="text-ink-2 text-xs">
                        <strong class="en-inline text-cool">Precision</strong> (تكشف أن \(7.79\%\) فقط من التنبيهات حقيقية و \(92.2\%\) إنذارات كاذبة \(\to\) <span class="en-inline">Alert Fatigue</span>) و <strong class="en-inline text-ok">Recall</strong> (تكشف نسبة الهجمات المكتشفة \(95\%\))، أو دمجهما في <strong class="en-inline">F1-Score</strong>.
                    </p>
                </div>
            </div>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-4 text-xs sm:text-sm ar-block">
            <div class="p-4 rounded-[var(--radius-card)] bg-paper-3 border border-rule space-y-1.5">
                <strong class="text-cool block">I-D) Inline vs. Out-of-Band Deployment Mode (3 marks):</strong>
                <p class="text-ink-2 text-xs">
                    • <strong class="en-inline text-accent">Inline (IPS Mode):</strong> يوضع مباشرة في مسار الترافيك؛ يقدر <strong>يمنع/يحذف</strong> الهجمات لحظياً، لكنه يضيف تأخير (<span class="en-inline">Latency</span>) وقد يوقف الشبكة لو تعطل (<span class="en-inline">Single Point of Failure</span>) أو لو حصل <span class="en-inline">False Positive</span>.<br/>
                    • <strong class="en-inline text-cool">Out-of-Band (Passive/IDS Mode):</strong> يستلم نسخة من الترافيك عبر <span class="en-inline">SPAN / TAP</span>؛ لا يسبب تأخيراً ولا يعطل الشبكة، لكنه <strong>ينبّه فقط</strong> ولا يستطيع حجب الهجمة لحظياً.
                </p>
            </div>

            <div class="p-4 rounded-[var(--radius-card)] bg-paper-3 border border-rule space-y-2">
                <strong class="text-accent block">II) Attack Type Identification (4 marks):</strong>
                <p class="text-ink-2 text-xs">
                    • <strong class="text-cool">A) CEO wire transfer email (2 marks):</strong> <strong class="en-inline text-accent">Whaling</strong> (نوع مخصص من <span class="en-inline">Spear Phishing / BEC</span> يستهدف كبار التنفيذيين مثل الـ CEO).<br/>
                    • <strong class="text-cool">B) Fake PDF reader capturing screenshots &amp; keystrokes (2 marks):</strong> <strong class="en-inline text-bad">Trojan Horse</strong> (يعمل كبرنامج شرعي ظاهرياً، لا يتكاثر تلقائياً بل يحتاج تشغيل المستخدم، وينفذ بالخفاء حمولة <span class="en-inline">Spyware / Keylogger / RAT</span>).
                </p>
            </div>
        </div>
    </div>
    """

    # 2026 Q4: University File System DAC + BLP 8-Row Table
    exam2026_q4 = """
    <div id="exam2026-q4" class="p-6 rounded-[var(--radius-card)] bg-paper-2 border border-ok/40 space-y-5"><div id="exam-sec-blp" class="flex flex-col sm:flex-row sm:items-center justify-between gap-2 border-b border-rule pb-3"><div><span class="px-2.5 py-0.5 rounded bg-ok-soft border border-ok/40 text-ok text-xs font-bold">Final 2026, Question 4 (12 Marks)</span>
                <h4 class="text-lg font-bold text-ink mt-1">University File System: DAC (Matrix / ACL / Capability List) &amp; Bell-LaPadula (MAC)</h4>
            </div>
            <span class="text-xs text-ok bg-ok-soft px-3 py-1 rounded-[var(--radius-chip)] border border-ok/30">Topic: L5 Access Control &amp; WURD</span>
        </div>

        <div class="space-y-4 text-xs">
            <div class="p-4 rounded-[var(--radius-card)] bg-paper-3 border border-rule space-y-2" dir="ltr">
                <strong class="text-cool block">A-1) Access Control Matrix (Slide 15 Format — Rows = Subjects, Columns = Objects) (1 mark):</strong>
                <table class="w-full max-w-xl text-xs border-collapse border border-rule-2 text-center">
                    <thead>
                        <tr class="bg-cool-soft text-cool">
                            <th class="p-2 border border-rule-2 text-left">Subject / Object</th>
                            <th class="p-2 border border-rule-2">FileA</th>
                            <th class="p-2 border border-rule-2">FileB</th>
                        </tr>
                    </thead>
                    <tbody class="text-ink-2">
                        <tr>
                            <td class="p-2 border border-rule-2 font-bold text-ink text-left bg-paper-2">Professor Smith</td>
                            <td class="p-2 border border-rule-2 font-mono leading-tight">Own<br/>Read<br/>Write</td>
                            <td class="p-2 border border-rule-2 font-mono">Read</td>
                        </tr>
                        <tr>
                            <td class="p-2 border border-rule-2 font-bold text-ink text-left bg-paper-2">TA1</td>
                            <td class="p-2 border border-rule-2 font-mono leading-tight">Read<br/>Write</td>
                            <td class="p-2 border border-rule-2 text-muted">—</td>
                        </tr>
                        <tr>
                            <td class="p-2 border border-rule-2 font-bold text-ink text-left bg-paper-2">Student1</td>
                            <td class="p-2 border border-rule-2 font-mono">Read</td>
                            <td class="p-2 border border-rule-2 text-muted">—</td>
                        </tr>
                        <tr>
                            <td class="p-2 border border-rule-2 font-bold text-ink text-left bg-paper-2">Student2</td>
                            <td class="p-2 border border-rule-2 text-muted">—</td>
                            <td class="p-2 border border-rule-2 font-mono leading-tight">Own<br/>Read<br/>Write</td>
                        </tr>
                    </tbody>
                </table>
            </div>

            <div class="grid grid-cols-1 lg:grid-cols-2 gap-4">
                <div class="p-4 rounded-[var(--radius-card)] bg-paper-3 border border-rule space-y-2" dir="ltr">
                    <strong class="text-accent block">A-2) Access Control List — ACL (Slide 16 Linked-List Format: Per Object) (1 mark):</strong>
                    """ + acl_2026_svg + """
                </div>
                <div class="p-4 rounded-[var(--radius-card)] bg-paper-3 border border-rule space-y-2" dir="ltr">
                    <strong class="text-ok block">A-3) Capability List (Slide 17 Linked-List Format: Per Subject) (1 mark):</strong>
                    """ + cap_2026_svg + """
                </div>
            </div>
        </div>

        <div class="p-4 rounded-[var(--radius-card)] bg-paper-3 border border-rule text-xs sm:text-sm ar-block space-y-1">
            <strong class="text-cool block">B) Model Name, Advantages &amp; Disadvantages (3 marks):</strong>
            <p class="text-ink-2 text-xs">
                • <strong>النموذج:</strong> <strong class="en-inline text-ink">Discretionary Access Control (DAC)</strong>.<br/>
                • <strong>المميزات:</strong> مرن وبسيط وسهل الإدارة؛ مالك الملف هو من يمنح ويسحب الصلاحيات مباشرة.<br/>
                • <strong>العيوب:</strong> عرضة لهجوم <span class="en-inline">Trojan Horse</span> (البرنامج يرث صلاحيات المستخدم)، ولا يمنع تسريب البيانات بعد قراءتها (<span class="en-inline">No Information Flow Control</span>).
            </p>
        </div>

        <div class="space-y-3">
            <p class="ar-block text-xs sm:text-sm text-ink-2">
                <strong>C-1) Bell-LaPadula (MAC / WURD) 8-Row Table (4 marks):</strong>
                <strong class="en-inline text-cool">No Read Up:</strong> <span class="en-inline">Clearance(S) ≥ Class(O)</span> ·
                <strong class="en-inline text-cool">No Write Down:</strong> <span class="en-inline">Clearance(S) ≤ Class(O)</span> ·
                الترتيب: <span class="en-inline font-mono text-accent">TS &gt; S &gt; C &gt; U</span>
            </p>
            """ + blp_svg + """
            <div class="overflow-x-auto"><table class="w-full text-xs border-collapse border border-rule-2 text-left">
                    <thead>
                        <tr class="bg-paper-3 text-cool">
                            <th class="p-2 border border-rule-2">User (Clearance)</th>
                            <th class="p-2 border border-rule-2">File (Class.)</th>
                            <th class="p-2 border border-rule-2">READ allowed?</th>
                            <th class="p-2 border border-rule-2">WRITE allowed?</th>
                            <th class="p-2 border border-rule-2">Justification (BLP Rules)</th>
                        </tr>
                    </thead>
                    <tbody class="divide-y divide-slate-800">
                        <tr><td class="p-2 text-ink font-bold">Prof. Smith (TS)</td><td class="p-2">FileA (S)</td><td class="p-2 text-ok font-bold">Allowed</td><td class="p-2 text-bad font-bold">Denied</td><td class="p-2 ar-block text-ink-2 font-sans">TS ≥ S يقرأ، لكن ممنوع Write Down (TS &gt; S)</td></tr>
                        <tr class="bg-paper-3"><td class="p-2 text-ink font-bold">Prof. Smith (TS)</td><td class="p-2">FileB (C)</td><td class="p-2 text-ok font-bold">Allowed</td><td class="p-2 text-bad font-bold">Denied</td><td class="p-2 ar-block text-ink-2 font-sans">TS ≥ C يقرأ، لكن ممنوع Write Down (TS &gt; C)</td></tr>
                        <tr><td class="p-2 text-ink font-bold">TA1 (S)</td><td class="p-2">FileA (S)</td><td class="p-2 text-ok font-bold">Allowed</td><td class="p-2 text-ok font-bold">Allowed</td><td class="p-2 ar-block text-ink-2 font-sans">نفس المستوى (S = S) يسمح بالقراءة والكتابة</td></tr>
                        <tr class="bg-paper-3"><td class="p-2 text-ink font-bold">TA1 (S)</td><td class="p-2">FileB (C)</td><td class="p-2 text-ok font-bold">Allowed</td><td class="p-2 text-bad font-bold">Denied</td><td class="p-2 ar-block text-ink-2 font-sans">S ≥ C يقرأ، وممنوع Write Down (S &gt; C)</td></tr>
                        <tr><td class="p-2 text-ink font-bold">Student1 (C)</td><td class="p-2">FileA (S)</td><td class="p-2 text-bad font-bold">Denied</td><td class="p-2 text-ok font-bold">Allowed</td><td class="p-2 ar-block text-ink-2 font-sans">ممنوع Read Up (C &lt; S)، مسموح Write Up (Blind write)</td></tr>
                        <tr class="bg-paper-3"><td class="p-2 text-ink font-bold">Student1 (C)</td><td class="p-2">FileB (C)</td><td class="p-2 text-ok font-bold">Allowed</td><td class="p-2 text-ok font-bold">Allowed</td><td class="p-2 ar-block text-ink-2 font-sans">نفس المستوى (C = C) يسمح بالقراءة والكتابة</td></tr>
                        <tr><td class="p-2 text-ink font-bold">Student2 (U)</td><td class="p-2">FileA (S)</td><td class="p-2 text-bad font-bold">Denied</td><td class="p-2 text-ok font-bold">Allowed</td><td class="p-2 ar-block text-ink-2 font-sans">ممنوع Read Up (U &lt; S)، مسموح Write Up (U ≤ S)</td></tr>
                        <tr class="bg-paper-3"><td class="p-2 text-ink font-bold">Student2 (U)</td><td class="p-2">FileB (C)</td><td class="p-2 text-bad font-bold">Denied</td><td class="p-2 text-ok font-bold">Allowed</td><td class="p-2 ar-block text-ink-2 font-sans">ممنوع Read Up (U &lt; C)، مسموح Write Up (U ≤ C)</td></tr>
                    </tbody>
                </table>
            </div>
        </div>

        <div class="p-4 rounded-[var(--radius-card)] bg-paper-3 border border-accent/30 text-xs sm:text-sm ar-block">
            <strong class="text-accent block mb-1">C-2) Main difference between MAC and DAC (described in B) (2 marks):</strong>
            <p class="text-ink-2 text-xs">
                في <strong class="en-inline">DAC</strong>، مالك الملف هو الذي يقرر الصلاحيات بحرية ويمكنه تمريرها لآخرين (ولا يمنع تسريب البيانات). أما في <strong class="en-inline">MAC</strong>، فتفرض سلطة مركزية / نظام التشغيل سياسة صارمة عبر تصاريح وملصقات الأمان (<span class="en-inline">Clearance &amp; Classification</span>) لا يستطيع المستخدم تغييرها، للتحكم في <strong class="en-inline">تدفق المعلومات (Information Flow)</strong>.
            </p>
        </div>
    </div>
    """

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

        <div class="grid grid-cols-1 md:grid-cols-2 gap-4 text-xs"><div class="p-4 rounded-[var(--radius-card)] bg-paper-3 border border-rule space-y-2"><strong class="text-accent block font-sans text-sm">(c) Access Control Lists — ACLs (Slide 16 Linked-List Format) (3 marks):</strong>
                """ + acl_2025_svg + """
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

        <div class="grid grid-cols-1 lg:grid-cols-3 gap-4 items-start">
            <div class="lg:col-span-2 p-4 rounded-[var(--radius-card)] bg-paper-3 border border-rule font-mono text-xs text-cool space-y-3 overflow-x-auto" dir="ltr">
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
            <div class="p-4 rounded-[var(--radius-card)] bg-paper-3 border border-rule space-y-2">
                <strong class="text-ok block text-xs">RBAC Role Hierarchy Diagram (Slide 32 Format):</strong>
                """ + rbac_2024_svg + """
            </div>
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
        exam2026_header, exam2026_q1, exam2026_q2, exam2026_q3, exam2026_q4,
        exam2025_header, exam2025_q1, exam2025_q2, exam2025_q3, exam2025_q4,
        exam2024_header, exam2024_q1, exam2024_q2, exam2024_q3, exam2024_q4,
        exam2023_header, exam2023_q1, exam2023_q2, exam2023_q3, exam2023_q4, exam2023_q5
    ])
