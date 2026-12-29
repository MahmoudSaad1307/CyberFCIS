# -*- coding: utf-8 -*-
from data_previous_exams import render_linked_list_svg, render_blp_svg

_LEC5_ACL_SVG = render_linked_list_svg([
    ("File 1", [("A", ["Own", "R", "W"]), ("B", ["R"]), ("C", ["R", "W"])]),
    ("File 2", [("B", ["Own", "R", "W"]), ("C", ["R"])]),
    ("File 3", [("A", ["Own", "R", "W"]), ("B", ["W"])]),
], accent="#60a5fa", head_fill="#1b2b42")

_LEC5_CAP_SVG = render_linked_list_svg([
    ("User A", [("File 1", ["Own", "R", "W"]), ("File 3", ["Own", "R", "W"])]),
    ("User B", [("File 1", ["R"]), ("File 2", ["Own", "R", "W"]), ("File 3", ["W"])]),
    ("User C", [("File 1", ["R", "W"]), ("File 2", ["R"])]),
], accent="#34d399", head_fill="#163026")

_LEC5_BLP_SVG = render_blp_svg()

LEC5_DATA = {
    "id": "lec5",
    "number": 5,
    "short_label": "Access",
    "title": "Access Control & Database Security",
    "instructor": "Dr. Alshaimaa Abo-alian",
    "faculty": "Faculty of Computer & Information Sciences, Ain Shams University",
    "badge": "L5: DAC, MAC, RBAC, ABAC & SQL DCL",
    "summary_html": """
    <div class="space-y-6 ar-block"><!-- Exam Hotspots Banner -->
        <div class="p-5 rounded-[var(--radius-card)] bg-paper-2 border border-accent/50"><h3 class="text-lg font-bold text-accent mb-2 flex items-center gap-2">توقعات الامتحان ونقاط التركيز (<span class="en-inline">Exam Hotspots — L5</span>)
            </h3>
            <ul class="list-disc list-inside space-y-1.5 text-xs sm:text-sm text-ink-2">
                <li><strong>مسألة الـ <span class="en-inline">SQL DCL &amp; Access Matrix</span> (مضمونة 15 درجة في امتحاني 2025 Q4 و 2023 Q4!):</strong> تحديد نوع الموديل (<span class="en-inline">DAC</span>) وعيوبه (مثل <span class="en-inline">Trojan Horse</span>)، استخراج <span class="en-inline">ACLs</span>، كتابة أوامر <span class="en-inline">GRANT</span> (على مستوى الـ <span class="en-inline">Account</span> أو <span class="en-inline">Relation</span> أو <span class="en-inline">Column</span>، أو <span class="en-inline">CREATE VIEW</span> لفلترة الصفوف، أو <span class="en-inline">CREATE ROLE</span>)، والفرق بين <span class="en-inline">REVOKE CASCADE</span> و <span class="en-inline">RESTRICT</span>.</li>
                <li><strong>نموذج <span class="en-inline">Bell-LaPadula (BLP / MAC)</span> (امتحان 2023 Q1.v + أسئلة سابقة):</strong> مقارنة <span class="en-inline">Clearance(Subject)</span> مع <span class="en-inline">Classification(Object)</span> بقاعدة <strong class="en-inline">WURD</strong> (<span class="en-inline">No Read Up / No Write Down</span>).</li>
                <li><strong>هياكل الـ <span class="en-inline">DAC</span> (امتحان 2023 Q1.ix):</strong> الـ <span class="en-inline">ACL</span> مرتبطة بالـ <span class="en-inline">Object</span> (عمود في المصفوفة)، والـ <span class="en-inline">Capability List</span> مرتبطة بالـ <span class="en-inline">Subject</span> (صف في المصفوفة).</li>
                <li><strong>أسئلة اللاب (Lab 6 Slide 28) vs خارج المنهج:</strong> الـ <span class="en-inline">Inferential (Blind) SQL Injection</span> مشروح في سلايدات اللاب العملي <span class="en-inline">Lab 6</span> (<strong class="text-ok">True</strong> — تكررت في 2025 Q1.1 و 2024 Q1.5 و 2023 Q1.x). أما <span class="en-inline">Server-level Auditing (2025 Q1.2)</span> و <span class="en-inline">Inference Attacks (2024 Q1.1)</span> فغير موجودة في سلايدات <span class="en-inline">L5</span> أو اللابات (<strong class="text-bad">مش علينا</strong>).</li>
            </ul>
        </div>

        <!-- Section 1: Foundations & AAA -->
        <div class="p-5 rounded-[var(--radius-card)] bg-paper-2 border border-rule"><h3 class="text-xl font-bold text-cool mb-3 flex items-center gap-2">1. أساسيات الـ <span class="en-inline">Access Control</span> وإطار <span class="en-inline">AAA</span>
            </h3>
            <div class="grid grid-cols-1 md:grid-cols-2 gap-4 text-xs text-ink-2"><div class="space-y-2"><p>وظيفة الـ <strong class="en-inline text-cool">Access Control</strong> حماية الموارد المشتركة من الوصول غير المصرح به بـ 3 أهداف: <span class="en-inline">Keep Outsiders Out</span>، <span class="en-inline">Keep Insiders In-Bounds</span>، و<span class="en-inline">Enable Legitimate Work</span>.</p>
                    <div class="p-3 bg-paper-3 rounded border border-rule-2"><strong class="text-ink block mb-1">المصطلحات الـ 3:</strong>
                        • <strong class="text-cool en-inline">Subject</strong>: الكيان الفاعل اللي بيطلب الوصول (مستخدم، برنامج).<br/>
                        • <strong class="text-cool en-inline">Object</strong>: المورد المحمي (ملف، جدول DB، طابعة).<br/>
                        • <strong class="text-cool en-inline">Access Right</strong>: نوع العملية (<span class="en-inline">Read, Write, Execute, Delete</span>).
                    </div>
                </div>
                <div class="space-y-2"><div class="p-2.5 bg-cool-soft border border-cool/40 rounded"><strong class="text-cool en-inline">Authentication:</strong> التحقق من صحة هوية المستخدم.</div>
                    <div class="p-2.5 bg-cool-soft border border-cool/40 rounded"><strong class="text-cool en-inline">Authorization:</strong> منح أو رفض صلاحية الوصول لمورد معين.</div>
                    <div class="p-2.5 bg-cool-soft border border-cool/40 rounded"><strong class="text-cool en-inline">Auditing:</strong> مراجعة مستقلة لسجلات النظام (<span class="en-inline">Logs / SIEM — Slides 7–8</span>) للتحقق من الالتزام بالسياسات واكتشاف الاختراقات.</div>
                </div>
            </div>
            <div class="grid grid-cols-1 md:grid-cols-2 gap-3 mt-4"><figure class="concept-fig">
                    <img src="assets/lec5/l5_aaa_siem.webp" alt="AAA and SIEM Architecture" loading="lazy" />
                    <figcaption><span>إطار AAA ومركزية السجلات في SIEM</span><span class="font-mono text-cool">Zoom</span></figcaption>
                </figure>
                <figure class="concept-fig">
                    <img src="assets/lec5/l5_components.webp" alt="Enforcement Mechanism and Decision Function" loading="lazy" />
                    <figcaption><span>مكونات النظام: Enforcement Mechanism &amp; Decision Function</span><span class="font-mono text-cool">Zoom</span></figcaption>
                </figure>
            </div>
        </div>

        <!-- Section 2: 4 Models & DAC Structures -->
        <div class="p-5 rounded-[var(--radius-card)] bg-paper-2 border border-rule"><h3 class="text-xl font-bold text-cool mb-3 flex items-center gap-2">2. نماذج التحكم الـ 4 و <span class="en-inline">DAC + SQL DCL</span>
            </h3>
            <div class="grid grid-cols-2 md:grid-cols-4 gap-2 text-xs mb-4"><div class="p-2.5 bg-paper-3 rounded border border-cool/30"><strong class="text-cool en-inline">DAC</strong><p class="text-ink-2 mt-1">مالك البيانات (<span class="en-inline">Owner</span>) هو اللي بيحدد الصلاحيات (عيبه: عرضة لـ <span class="en-inline">Trojan Horse</span>).</p></div>
                <div class="p-2.5 bg-paper-3 rounded border border-cool/30"><strong class="text-cool en-inline">MAC</strong><p class="text-ink-2 mt-1">السلطة المركزية/OS بتفرضها حسب <span class="en-inline">Clearance &amp; Classification</span>.</p></div>
                <div class="p-2.5 bg-paper-3 rounded border border-cool/30"><strong class="text-cool en-inline">RBAC</strong><p class="text-ink-2 mt-1">الصلاحيات بتروح للـ <span class="en-inline">Roles</span> والموظف ياخد <span class="en-inline">Role</span>.</p></div>
                <div class="p-2.5 bg-paper-3 rounded border border-ok/30"><strong class="text-ok en-inline">ABAC</strong><p class="text-ink-2 mt-1">قرار ديناميكي وقت التنفيذ حسب سمات <span class="en-inline">Subject/Object/Action/Environment</span>.</p></div>
            </div>
            <div class="grid grid-cols-1 md:grid-cols-2 gap-4 text-xs text-ink-2"><div class="p-3 bg-paper-3 rounded border border-rule-2 space-y-1.5"><strong class="text-ink block">هياكل تمثيل <span class="en-inline">DAC</span> الـ 4:</strong>
                    <div>• <strong class="text-cool en-inline">Access Matrix:</strong> جدول 2D (صفوف = <span class="en-inline">Subjects</span>، أعمدة = <span class="en-inline">Objects</span>).</div>
                    <div>• <strong class="text-cool en-inline">Access Control List (ACL):</strong> عمود من المصفوفة متخزن مع كل <strong class="en-inline">Object</strong> (مين يقدر يدخل عليّ؟).</div>
                    <div>• <strong class="text-cool en-inline">Capability List (C-List):</strong> صف من المصفوفة شايله كل <strong class="en-inline">Subject</strong> (أنا أقدر أدخل على إيه؟ ولازم يكون <span class="en-inline">Unforgeable</span>).</div>
                    <div>• <strong class="text-cool en-inline">Authorization Table:</strong> ثلاثيات <span class="en-inline">(Subject, Right, Object)</span>.</div>
                </div>
                <div class="p-3 bg-paper-3 rounded border border-rule-2 space-y-1.5 font-mono text-[11px]" dir="ltr"><span class="text-accent font-bold block">-- SQL DCL (Exam Must-Know):</span>
                    <span class="text-cool">GRANT SELECT, DELETE ON Project TO A WITH GRANT OPTION;</span><br/>
                    <span class="text-ok">GRANT SELECT (col3) ON Table1 TO Bob;</span> <span class="text-muted">-- Column-level</span><br/>
                    <span class="text-cool">CREATE VIEW LowSal AS SELECT W.* FROM WORKS_ON W JOIN EMPLOYEE E ON W.Essn=E.SSN WHERE E.Salary &lt;= 3000;</span><br/>
                    <span class="text-bad">REVOKE DELETE ON Project FROM A CASCADE;</span> <span class="text-muted">-- Revokes dependents too</span><br/>
                    <span class="text-accent">REVOKE DELETE ON Project FROM A RESTRICT;</span> <span class="text-muted">-- Fails if dependents exist</span>
                </div>
            </div>
            <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3 mt-4"><figure class="concept-fig">
                    <img src="assets/lec5/l5_matrix.webp" alt="Access Control Matrix" loading="lazy" />
                    <figcaption><span>Access Matrix (2D)</span><span class="font-mono text-cool">Zoom</span></figcaption>
                </figure>
                <figure class="concept-fig">
                    <img src="assets/lec5/l5_acl.webp" alt="Access Control List (ACL)" loading="lazy" />
                    <figcaption><span>ACL (Per Object)</span><span class="font-mono text-cool">Zoom</span></figcaption>
                </figure>
                <figure class="concept-fig">
                    <img src="assets/lec5/l5_clist.webp" alt="Capability List" loading="lazy" />
                    <figcaption><span>Capability List (Per Subject)</span><span class="font-mono text-cool">Zoom</span></figcaption>
                </figure>
                <figure class="concept-fig">
                    <img src="assets/lec5/l5_sql_families.webp" alt="4 SQL Command Families" loading="lazy" />
                    <figcaption><span>SQL Families (DCL = GRANT/REVOKE)</span><span class="font-mono text-cool">Zoom</span></figcaption>
                </figure>
            </div>
        </div>

        <!-- Section 3: MAC & Bell-LaPadula -->
        <div class="p-5 rounded-[var(--radius-card)] bg-paper-2 border border-rule"><h3 class="text-xl font-bold text-cool mb-3 flex items-center gap-2">3. نموذج <span class="en-inline">MAC</span> و <span class="en-inline">Bell-LaPadula (BLP)</span>
            </h3>
            <p class="text-xs text-ink-2 mb-3">
                الترتيب من الأعلى للأقل: <span class="en-inline font-mono text-accent">Top Secret (TS) &gt; Secret (S) &gt; Confidential (C) &gt; Restricted &gt; Unclassified (U)</span>. يهدف <span class="en-inline">BLP</span> لحماية الـ <strong class="text-cool en-inline">Confidentiality</strong> فقط بقاعدة <strong class="text-ok en-inline">WURD (Write Up, Read Down)</strong>:
            </p>
            <div class="grid grid-cols-1 md:grid-cols-2 gap-3 text-xs text-ink-2"><div class="p-3 bg-cool-soft border border-cool/40 rounded"><strong class="text-cool block"><span class="en-inline">Simple Security Property — "No Read Up"</span></strong>
                    <code class="en-inline font-mono text-cool block my-1">Clearance(S) ≥ Classification(O)</code>
                    المستخدم يقرأ فقط في مستواه أو أقل منه (ممنوع يقرأ حاجة أعلى من تصريحه).
                </div>
                <div class="p-3 bg-cool-soft border border-cool/40 rounded"><strong class="text-cool block"><span class="en-inline">★-Property (Star) — "No Write Down"</span></strong>
                    <code class="en-inline font-mono text-cool block my-1">Clearance(S) ≤ Classification(O)</code>
                    المستخدم يكتب فقط في مستواه أو أعلى منه (عشان ميسرّبش أسرار لمستوى أقل!).
                </div>
            </div>
            <figure class="concept-fig mt-4 max-w-md mx-auto">
                <img src="assets/lec5/l5_blp.webp" alt="Bell-LaPadula WURD Model" loading="lazy" />
                <figcaption><span>رسم توضيحي لقواعد Bell-LaPadula (No Read Up / No Write Down)</span><span class="font-mono text-cool">Zoom</span></figcaption>
            </figure>
        </div>

        <!-- Section 4: RBAC, ABAC & SQL Injection Types -->
        <div class="p-5 rounded-[var(--radius-card)] bg-paper-2 border border-rule"><h3 class="text-xl font-bold text-cool mb-3 flex items-center gap-2">4. قيود <span class="en-inline">RBAC</span> و <span class="en-inline">ABAC</span> وأنواع <span class="en-inline">SQL Injection</span>
            </h3>
            <div class="grid grid-cols-1 md:grid-cols-2 gap-4 text-xs text-ink-2"><div class="p-3 bg-paper-3 rounded border border-rule-2 space-y-1.5"><strong class="text-ink block">قيود <span class="en-inline">RBAC Constraints</span> + <span class="en-inline">ABAC</span>:</strong>
                    <div>• <strong class="text-cool en-inline">Mutually Exclusive (Separation of Duties):</strong> منع جمع دورين متعارضين (زي إنشاء واعتماد الفاتورة).</div>
                    <div>• <strong class="text-cool en-inline">Prerequisite:</strong> لازم ياخد <span class="en-inline">Role A</span> قبل <span class="en-inline">Role B</span>.</div>
                    <div>• <strong class="text-cool en-inline">Cardinality:</strong> تحديد أقصى عدد مستخدمين في الـ Role (زي <span class="en-inline">Dean = 1</span>).</div>
                    <div>• <strong class="text-ok en-inline">ABAC Policy Language:</strong> أشهرها <span class="en-inline">XACML</span> (XML)، و<span class="en-inline">AWS IAM / ALFA</span>.</div>
                </div>
                <div class="p-3 bg-bad-soft rounded border border-bad/40 space-y-1.5"><strong class="text-bad block">أنواع <span class="en-inline">SQL Injection</span> (جاءت في امتحاني 2025 و 2023!):</strong>
                    <div>• <strong class="text-ink en-inline">In-band (Classic):</strong> مثل <span class="en-inline">Error-based</span> و <span class="en-inline">Union-based</span> (البيانات بترجع مباشرة في الصفحة).</div>
                    <div>• <strong class="text-accent en-inline">Inferential / Blind SQLi:</strong> مفيش نقل فعلي للبيانات (<span class="en-inline">No direct feedback / transfer</span>)، لكن المهاجم بيستنتج الداتا من سلوك الموقع أو زمن الاستجابة (<span class="en-inline">Boolean / Time-based</span>).</div>
                    <div>• <strong class="text-ink en-inline">Out-of-band:</strong> استخراج البيانات عبر قناة خارجية (مثل <span class="en-inline">DNS / HTTP</span>).</div>
                </div>
            </div>
            <div class="grid grid-cols-1 md:grid-cols-3 gap-3 mt-4"><figure class="concept-fig">
                    <img src="assets/lec5/l5_rbac.webp" alt="RBAC Users-Roles-Permissions" loading="lazy" />
                    <figcaption><span>RBAC (Users → Roles → Permissions)</span><span class="font-mono text-cool">Zoom</span></figcaption>
                </figure>
                <figure class="concept-fig">
                    <img src="assets/lec5/l5_rbac_hier.webp" alt="Hierarchical RBAC" loading="lazy" />
                    <figcaption><span>Hierarchical RBAC Inheritance</span><span class="font-mono text-cool">Zoom</span></figcaption>
                </figure>
                <figure class="concept-fig">
                    <img src="assets/lec5/l5_abac.webp" alt="ABAC Context Attributes" loading="lazy" />
                    <figcaption><span>ABAC (Subject + Object + Action + Env)</span><span class="font-mono text-cool">Zoom</span></figcaption>
                </figure>
            </div>
        </div>
    </div>
    """,
    "memory_aids": [
        {"title": "WURD (Bell-LaPadula)", "content": "Write Up (ممنوع تكتب لتحت No Write Down), Read Down (ممنوع تقرأ لفوق No Read Up). يحمي السرية Confidentiality فقط!"},
        {"title": "ACL vs Capability List", "content": "ACL = متخزنة مع الـ Object (عمود: مين يدخل؟). Capability = شايلها الـ Subject (صف: أدخل على إيه؟)."},
        {"title": "CASCADE vs RESTRICT", "content": "CASCADE = كاسكاد بيسحب من الشخص واللي أخدوا منه بالتبعية. RESTRICT = يوقف ويفشل لو في ناس معتمدة عليه."},
        {"title": "SQL Row vs Column Security", "content": "Column-level: GRANT SELECT (col3) ON Table. Row-level: CREATE VIEW ... WHERE ... ثم GRANT على الـ View."},
        {"title": "RBAC 3 Constraints", "content": "Mutually Exclusive (فصل مهام) | Prerequisite (شرط مسبق) | Cardinality (حد أقصى للعدد)."},
        {"title": "4 Access Control Models", "content": "DAC (المالك) | MAC (تصاريح/ملصقات مركزية) | RBAC (دور وظيفي) | ABAC (سمات + وقت ومكان)."},
        {"title": "Blind / Inferential SQLi (Lab 6)", "content": "من سلايدات Lab 6 Slide 28: مفيش نقل فعلي للبيانات (No actual transfer)، بتستنتج الداتا من سلوك السيرفر (Boolean / Time-based)."},
        {"title": "Strong ★ vs Standard ★ (Slide 27)", "content": "★-Property (No Write Down) = مسموح الكتابة في مستواك أو أعلى (≤) | Strong ★-Property = الكتابة في مستواك فقط (=)."}
    ],
    "memory_drills_html": """
    <div class="p-5 rounded-[var(--radius-card)] bg-paper-2 border border-cool/30 space-y-4 ar-block"><h3 class="text-lg font-bold text-cool flex items-center gap-2">إزاي تحفظ المحاضرة دي بسهولة؟ (<span class="en-inline">Memory Hacks &amp; Drills</span>)
        </h3>
        <div class="grid grid-cols-1 md:grid-cols-2 gap-4 text-xs sm:text-sm text-ink-2"><div class="p-4 rounded-[var(--radius-card)] bg-paper-3 border border-rule space-y-2"><strong class="text-accent block">1. كلمة السر لحل أي جدول <span class="en-inline">Bell-LaPadula</span> في 10 ثواني:</strong>
                <p>افتكر كلمة <strong class="en-inline text-cool text-base">WURD</strong>:</p>
                <ul class="list-disc list-inside space-y-1">
                    <li><strong>WU (Write Up):</strong> مسموح تكتب في مستواك أو <strong>أعلى</strong> (فـ TS يكتب في TS بس، و U يكتب في كل حاجة!).</li>
                    <li><strong>RD (Read Down):</strong> مسموح تقرأ في مستواك أو <strong>أقل</strong> (فـ TS يقرأ كل حاجة، و U يقرأ U بس!).</li>
                </ul>
            </div>
            <div class="p-4 rounded-[var(--radius-card)] bg-paper-3 border border-rule space-y-2"><strong class="text-ok block">2. خطوات عملية في 3 دقايق لتثبيت المحاضرة:</strong>
                <ul class="space-y-1.5">
                    <li>طبّق WURD على مسألة الجامعة في تاب <span class="en-inline">Solved Finals (Bonus BLP)</span>.</li>
                    <li>اكتب بإيدك جمل <span class="en-inline">SQL DCL</span> بتاعت فاينال 2025 و 2023 (<span class="en-inline">GRANT, WITH GRANT OPTION, CREATE ROLE, CREATE VIEW, REVOKE CASCADE/RESTRICT</span>).</li>
                </ul>
            </div>
        </div>
    </div>
    """,
    "problems_html": r"""
    <div class="space-y-6">
        <div class="p-4 rounded-[var(--radius-card)] bg-ok-soft border border-ok/40 flex flex-col sm:flex-row sm:items-center justify-between gap-2">
            <div>
                <h3 class="text-lg font-bold text-ink">مسائل وأسئلة الفاينال في المحاضرة 5 خطوة بخطوة (Access Control &amp; SQL)</h3>
                <p class="ar-block text-xs text-ink-2">تحويل Access Matrix لـ ACLs + أوامر SQL DCL + جدول Bell-LaPadula (WURD).</p>
            </div>
            <span class="px-3 py-1 rounded-[var(--radius-chip)] bg-ok text-accent-ink text-xs font-bold shrink-0">3 Exam Patterns</span>
        </div>

        <!-- Problem 1: DAC Matrix -> ACL & Capability List (Slide 15–17 Format) -->
        <div class="p-5 rounded-[var(--radius-card)] bg-paper-2 border border-rule space-y-4 ar-block text-xs sm:text-sm">
            <div class="flex items-center justify-between flex-wrap gap-2 border-b border-rule pb-2">
                <h4 class="text-base font-bold text-cool">1. تمثيل Access Matrix و ACL و Capability List بشكل السلايدات — Final 2025 Q4 &amp; 2026 Q4</h4>
                <span class="text-xs px-2.5 py-0.5 rounded bg-cool-soft text-cool border border-cool/30">Slides 15–17 Format</span>
            </div>
            <div class="grid grid-cols-1 lg:grid-cols-2 gap-4">
                <div class="p-3 rounded bg-paper-3 border border-rule space-y-2" dir="ltr">
                    <strong class="text-cool block text-xs">ACL (Per Object — Slide 16 Linked-List):</strong>
                    """ + _LEC5_ACL_SVG + r"""
                </div>
                <div class="p-3 rounded bg-paper-3 border border-rule space-y-2" dir="ltr">
                    <strong class="text-ok block text-xs">Capability List (Per Subject — Slide 17 Linked-List):</strong>
                    """ + _LEC5_CAP_SVG + r"""
                </div>
            </div>
            <div class="p-3 rounded bg-paper-3 border border-rule space-y-1">
                <strong class="text-bad block text-xs">عيوب DAC الـ 3 الأساسية:</strong>
                <p class="text-ink-2 text-xs">
                    1) عرضة لـ <strong>Trojan Horse</strong> (البرنامج يرث صلاحيات المستخدم) ·
                    2) لا يمنع تسريب النسخ بعد القراءة (<strong>No Info Flow Control</strong>) ·
                    3) صعوبة الإدارة والتدقيق مع كبر المصفوفة.
                </p>
            </div>
        </div>

        <!-- Problem 2: SQL DCL Patterns -->
        <div class="p-5 rounded-[var(--radius-card)] bg-paper-2 border border-rule space-y-3">
            <div class="flex items-center justify-between flex-wrap gap-2 border-b border-rule pb-2">
                <h4 class="text-base font-bold text-accent">2. قوالب أوامر SQL DCL الجاهزة للامتحان — Final 2025 Q4 &amp; 2023 Q4</h4>
                <span class="text-xs px-2.5 py-0.5 rounded bg-accent-soft text-accent border border-accent/30">SQL Cheat Sheet</span>
            </div>
            <div class="grid grid-cols-1 md:grid-cols-2 gap-3 font-mono text-xs text-cool" dir="ltr">
                <div class="p-3 rounded bg-paper-3 border border-rule space-y-1">
                    <div class="text-accent font-bold font-sans">1) Relation + Delegation (WITH GRANT OPTION):</div>
                    <div>GRANT SELECT, DELETE ON EMPLOYEE TO A WITH GRANT OPTION;</div>
                </div>
                <div class="p-3 rounded bg-paper-3 border border-rule space-y-1">
                    <div class="text-accent font-bold font-sans">2) Column-Level + Role (RBAC):</div>
                    <div>CREATE ROLE HR;<br/>GRANT UPDATE (Mgr_ssn) ON DEPARTMENT TO HR;<br/>GRANT HR TO B, C;</div>
                </div>
                <div class="p-3 rounded bg-paper-3 border border-rule space-y-1">
                    <div class="text-accent font-bold font-sans">3) Row-Level (via VIEW):</div>
                    <div>CREATE VIEW LOW_SAL AS SELECT W.* FROM WORK_ON W JOIN EMPLOYEE E ON W.Essn=E.SSN WHERE E.Salary &lt;= 3000;<br/>GRANT SELECT ON LOW_SAL TO D;</div>
                </div>
                <div class="p-3 rounded bg-paper-3 border border-rule space-y-1">
                    <div class="text-accent font-bold font-sans">4) Revoke (CASCADE vs RESTRICT) &amp; DDL:</div>
                    <div>REVOKE DELETE ON PROJECT FROM A CASCADE;<br/><span class="text-muted">-- CASCADE: recursive | RESTRICT: fails if propagated</span><br/>GRANT ALTER ON EMPLOYEE TO B;</div>
                </div>
                <div class="p-3 rounded bg-paper-3 border border-rule space-y-1 md:col-span-2">
                    <div class="text-ok font-bold font-sans">5) RBAC Role Hierarchy (Final 2024 Q4e — Senior role inherits Junior roles):</div>
                    <div>CREATE ROLE DepartmentHead; CREATE ROLE Advisor; CREATE ROLE TeachingStaff;<br/>
                    GRANT Advisor TO DepartmentHead; GRANT TeachingStaff TO DepartmentHead;<br/>
                    GRANT DepartmentHead TO B; <span class="text-muted">-- B gets DepartmentHead + Advisor + TeachingStaff privileges</span></div>
                </div>
            </div>
        </div>

        <!-- Problem 3: Bell-LaPadula (WURD) -->
        <div class="p-5 rounded-[var(--radius-card)] bg-paper-2 border border-rule space-y-3 ar-block text-xs sm:text-sm">
            <div class="flex items-center justify-between flex-wrap gap-2 border-b border-rule pb-2">
                <h4 class="text-base font-bold text-ok">3. طريقة حل جدول Bell-LaPadula (BLP / MAC) في ثواني</h4>
                <span class="text-xs px-2.5 py-0.5 rounded bg-ok-soft text-ok border border-ok/30">WURD Rule</span>
            </div>
            <div class="grid grid-cols-1 md:grid-cols-2 gap-4 items-center">
                <div class="space-y-2">
                    <div class="math-box text-xs sm:text-sm space-y-1.5" dir="ltr">
                        <div class="text-ink">Hierarchy: \(\text{TS} &gt; \text{S} &gt; \text{C} &gt; \text{U}\)</div>
                        <div class="text-cool"><strong>Simple Security (No Read Up):</strong> \(\text{Read Allowed} \iff \text{Clearance}(S) \ge \text{Class}(O)\)</div>
                        <div class="text-ok"><strong>*-Property (No Write Down):</strong> \(\text{Write Allowed} \iff \text{Clearance}(S) \le \text{Class}(O)\)</div>
                    </div>
                    <p class="text-ink-2 text-xs">
                        • مثال: مستخدم `TS` مع ملف `S` ← يقرأ (`TS ≥ S`) وممنوع يكتب (`TS > S`).<br/>
                        • مثال: مستخدم `C` مع ملف `S` ← ممنوع يقرأ (`C < S`) ومسموح يكتب (`C ≤ S`, Blind Write).
                    </p>
                </div>
                """ + _LEC5_BLP_SVG + r"""
            </div>
        </div>
    </div>
    """,
    "mcqs": [
        {
            "id": 1,
            "q": "Which of the three principal objectives of Access Control ensures that authorized users can still perform legitimate work?",
            "options": [
                "Keep outsiders out.",
                "Keep insiders in-bounds.",
                "Enable legitimate work.",
                "Enforce mandatory clearance levels."
            ],
            "ans": "C",
            "explanation": "الهدف الثالث هو <strong class='en-inline'>Enable legitimate work</strong> لضمان إن المستخدم المصرح له يقدر يشتغل بدون تعطيل."
        },
        {
            "id": 2,
            "q": "In the AAA framework, what does 'Authorization' specifically mean?",
            "options": [
                "Verifying that the user's credentials are valid and their identity is established.",
                "Reviewing system logs to detect policy violations.",
                "Granting or denying permissions to access a specific resource based on the authenticated identity.",
                "Encrypting the user's session tokens to prevent replay attacks."
            ],
            "ans": "C",
            "explanation": "الـ <strong class='en-inline'>Authorization</strong> بتحدد إيه الصلاحيات المسموحة أو الممنوعة للمستخدم بعد ما يثبت هويته."
        },
        {
            "id": 3,
            "q": "In access control terminology, what is a 'Subject'?",
            "options": [
                "A protected resource such as a file or database.",
                "The specific operation being performed (Read, Write, Execute).",
                "The active entity requesting access, such as a user account, process, or application.",
                "The security label attached to classified data."
            ],
            "ans": "C",
            "explanation": "الـ <strong class='en-inline'>Subject</strong> هو الكيان الفاعل اللي بيطلب الوصول (مستخدم أو عملية)، بينما <span class='en-inline'>Object</span> هو المورد."
        },
        {
            "id": 4,
            "q": "Which system component intercepts every resource access request and queries the decision function?",
            "options": [
                "The Security Certificate Authority (CA).",
                "The Enforcement Mechanism.",
                "The SIEM Platform.",
                "The Authorization Table."
            ],
            "ans": "B",
            "explanation": "الـ <strong class='en-inline'>Enforcement Mechanism</strong> هو اللي بيعترض كل طلب وصول ويسأل الـ <span class='en-inline'>Decision Function</span>."
        },
        {
            "id": 5,
            "q": "In DAC, who controls access to a resource?",
            "options": [
                "The operating system kernel based on mandatory security labels.",
                "The network firewall based on port numbers.",
                "The data or resource owner, based on user identity.",
                "A centralized authority that cannot be overridden by individuals."
            ],
            "ans": "C",
            "explanation": "في <span class='en-inline'>DAC (Discretionary)</span> مالك المورد (<span class='en-inline'>Owner</span>) هو اللي بيتحكم في مين يدخل."
        },
        {
            "id": 6,
            "q": "Which of the following structures provides column-wise storage attached to each object, answering 'Who can access this resource?'",
            "options": [
                "Access Matrix",
                "Capability List",
                "Authorization Table",
                "Access Control List (ACL)"
            ],
            "ans": "D",
            "explanation": "الـ <strong class='en-inline'>ACL</strong> هي قائمة مرتبطة بكل <span class='en-inline'>Object</span> (عمود في المصفوفة) بتوضح مين يقدر يوصل له."
        },
        {
            "id": 7,
            "q": "What does 'WITH GRANT OPTION' accomplish in a SQL GRANT statement?",
            "options": [
                "It grants access with a time-limited expiry date.",
                "It allows the recipient to further grant those same privileges to other users.",
                "It enforces row-level security on the granted table.",
                "It triggers CASCADE revocation when the original grantor's access is removed."
            ],
            "ans": "B",
            "explanation": "<span class='en-inline'>WITH GRANT OPTION</span> بتسمح للمستلم إنه يورّث أو يمنح الصلاحية دي لمستخدمين تانيين."
        },
        {
            "id": 8,
            "q": "What happens when REVOKE is used with the RESTRICT option and dependent grants exist?",
            "options": [
                "RESTRICT silently deletes all dependent grants automatically.",
                "RESTRICT causes the revocation to FAIL to prevent unintentional broad access removal.",
                "RESTRICT revokes the original grant and all dependent grants in a cascade.",
                "RESTRICT limits the revocation to read-only permissions only."
            ],
            "ans": "B",
            "explanation": "<span class='en-inline'>RESTRICT</span> خيار آمن: لو في صلاحيات تابعة اتمحنت لناس تانية، أمر الـ <span class='en-inline'>REVOKE</span> بيفشل ويرفض التنفيذ."
        },
        {
            "id": 9,
            "q": "How is Row-Level Security typically implemented in SQL using DAC?",
            "options": [
                "Using stored procedures with IF/ELSE guards per row.",
                "By creating filtered Views and granting access to those Views instead of the base table.",
                "By assigning security labels to each row in the table.",
                "By writing custom RBAC roles for each individual data row."
            ],
            "ans": "B",
            "explanation": "تقييد الوصول لصفوف معينة في SQL بيتعمل بـ <strong class='en-inline'>CREATE VIEW ... WHERE ...</strong> وبعدها نعمل <span class='en-inline'>GRANT</span> على الـ View."
        },
        {
            "id": 10,
            "q": "The Bell-LaPadula (BLP) model was developed to enforce security for which organization?",
            "options": [
                "The European Union's GDPR compliance body.",
                "The U.S. Department of Defense (DoD) for classified data handling.",
                "The National Institute of Standards and Technology (NIST) for commercial enterprises.",
                "The Internet Engineering Task Force (IETF) for network protocol security."
            ],
            "ans": "B",
            "explanation": "نموذج <span class='en-inline'>BLP</span> تم تطويره لوزارة الدفاع الأمريكية (<span class='en-inline'>U.S. DoD</span>) لحماية البيانات السرية متعددة المستويات."
        },
        {
            "id": 11,
            "q": "According to the Bell-LaPadula Simple Security Property ('No Read Up'), which access is PERMITTED?",
            "options": [
                "A CONFIDENTIAL-cleared user reads a TOP SECRET document.",
                "A SECRET-cleared user reads an UNCLASSIFIED document.",
                "A RESTRICTED-cleared user reads a SECRET document.",
                "An UNCLASSIFIED-cleared user reads a CONFIDENTIAL document."
            ],
            "ans": "B",
            "explanation": "قاعدة <span class='en-inline'>No Read Up</span>: المسموح فقط إن <span class='en-inline'>Clearance(S) ≥ Classification(O)</span>، وده متحقق في <strong class='en-inline'>SECRET ≥ UNCLASSIFIED</strong>."
        },
        {
            "id": 12,
            "q": "According to the Bell-LaPadula *-Property ('No Write Down'), why is a SECRET-cleared subject prevented from writing to a CONFIDENTIAL object?",
            "options": [
                "It violates availability — the CONFIDENTIAL object would become unavailable.",
                "It would leak higher-classified (SECRET) information into a lower classification level (CONFIDENTIAL), violating confidentiality.",
                "It triggers a CWE-78 OS injection vulnerability.",
                "It violates the Separation of Duties constraint in RBAC."
            ],
            "ans": "B",
            "explanation": "لأن الكتابة في مستوى أقل (<span class='en-inline'>Write Down</span>) ممكن تسبب تسريب بيانات سرية (<span class='en-inline'>SECRET</span>) لناس مستواهم أقل (<span class='en-inline'>CONFIDENTIAL</span>)."
        },
        {
            "id": 13,
            "q": "What is the primary advantage of RBAC over DAC in a large enterprise?",
            "options": [
                "RBAC eliminates the need for any authentication.",
                "RBAC makes access decisions based on network packet headers.",
                "RBAC absorbs volatile user changes (hires/fires) into a stable role layer, simplifying administration.",
                "RBAC stores access decisions in a Blockchain for audit."
            ],
            "ans": "C",
            "explanation": "في <span class='en-inline'>RBAC</span> طبقة الـ <span class='en-inline'>Roles</span> ثابتة، فلما موظف يجي أو يمشي بنضيفه أو نشيله من الـ Role بس بدل تعديل كل الصلاحيات."
        },
        {
            "id": 14,
            "q": "In RBAC, what does 'Separation of Duties' (mutually exclusive constraint) prevent?",
            "options": [
                "Users from holding more than one role at any time.",
                "A single user from simultaneously holding two conflicting roles that together could enable fraud.",
                "Administrators from modifying role definitions without audit logs.",
                "Role inheritance in hierarchical RBAC structures."
            ],
            "ans": "B",
            "explanation": "<span class='en-inline'>Separation of Duties</span> يمنع نفس الموظف من جمع دورين متعارضين مع بعض لمنع التلاعب."
        },
        {
            "id": 15,
            "q": "What does the 'Cardinality' constraint in RBAC limit?",
            "options": [
                "The number of objects a subject can access in a single session.",
                "The maximum number of users assignable to a role or roles assignable to a user.",
                "The length of a user's authentication session token.",
                "The number of SQL GRANT statements allowed per database."
            ],
            "ans": "B",
            "explanation": "<span class='en-inline'>Cardinality</span> بيحدد الحد الأقصى لعدد المستخدمين في Role معينة (أو أقصى عدد Roles للمستخدم الواحد)."
        },
        {
            "id": 16,
            "q": "Which SQL statement correctly creates a new named role in an RBAC implementation?",
            "options": [
                "ASSIGN ROLE Finance_Analyst;",
                "ADD ROLE Finance_Analyst;",
                "CREATE ROLE Finance_Analyst;",
                "INSERT INTO Roles VALUES ('Finance_Analyst');"
            ],
            "ans": "C",
            "explanation": "الأمر القياسي في SQL لإنشاء Role جديدة هو <strong class='en-inline'>CREATE ROLE RoleName;</strong>."
        },
        {
            "id": 17,
            "q": "What is the defining feature that distinguishes ABAC from DAC, MAC, and RBAC?",
            "options": [
                "ABAC makes access decisions based solely on the user's password strength.",
                "ABAC evaluates combinations of Subject, Object, Action, and Environment attributes dynamically at runtime.",
                "ABAC uses only physical security badges for access decisions.",
                "ABAC mandates that only OS kernels can enforce access decisions."
            ],
            "ans": "B",
            "explanation": "ميزة <span class='en-inline'>ABAC</span> الأساسية هي التقييم الديناميكي لسمات الـ <span class='en-inline'>Subject, Object, Action, Environment</span> لحظة الطلب."
        },
        {
            "id": 18,
            "q": "Which policy language is an XML-based OASIS standard commonly used for implementing ABAC policies?",
            "options": [
                "LDAP (Lightweight Directory Access Protocol)",
                "XACML (eXtensible Access Control Markup Language)",
                "SNMP (Simple Network Management Protocol)",
                "SAML (Security Assertion Markup Language)"
            ],
            "ans": "B",
            "explanation": "<strong class='en-inline'>XACML</strong> هي اللغة القياسية المبنية على XML لكتابة سياسات <span class='en-inline'>ABAC</span>."
        },
        {
            "id": 19,
            "q": "An ABAC policy denies access to financial records outside of business hours (08:00–18:00) even for authorized employees. Which ABAC attribute category does the time restriction fall under?",
            "options": [
                "Subject attributes",
                "Object attributes",
                "Action attributes",
                "Environment attributes"
            ],
            "ans": "D",
            "explanation": "الوقت والتاريخ والمكان ونوع الجهاز والشبكة تصنف كلها ضمن <strong class='en-inline'>Environment attributes</strong>."
        },
        {
            "id": 20,
            "q": "What is the main disadvantage of ABAC compared to RBAC?",
            "options": [
                "ABAC cannot enforce the principle of least privilege.",
                "ABAC requires a unique hardware token per user.",
                "ABAC policies are complex to manage and debug, and require accurate standardized attributes.",
                "ABAC only works with SQL databases."
            ],
            "ans": "C",
            "explanation": "عيب <span class='en-inline'>ABAC</span> الرئيسي هو تعقيد إدارة السياسات وتتبع أخطائها (<span class='en-inline'>Complex policy management</span>) والحاجة لتوحيد دقة الـ Attributes."
        }
    ]
}
