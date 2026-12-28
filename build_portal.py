# -*- coding: utf-8 -*-
"""
Builds the complete single-page CyberTutor portal in D:\\Tech\\Summariez\\Cyber\\index.html
Styled with Hallmark Console (graphite) design system:
- Zero AI-slop gradients, zero glowing blobs, zero emojis as icons
- Stepped graphite surfaces, 1px hairline rules, amber operator & cool instrument accents
- Preserves all 10 Lectures, Memorization Toolkit, 200Q Simulator, and Solved Finals (2025 & 2023 + BLP)
"""
import json
import os
from data_lec1 import LEC1_DATA
from data_lec2 import LEC2_DATA
from data_lec3 import LEC3_DATA
from data_lec4 import LEC4_DATA
from data_lec5 import LEC5_DATA
from data_lec6 import LEC6_DATA
from data_lec7 import LEC7_DATA
from data_lec8 import LEC8_DATA
from data_lec9 import LEC9_DATA
from data_lec10 import LEC10_DATA
from data_previous_exams import EXAM_MCQS, EXAM_TF_2025, generate_exams_html

LECTURES = [
    LEC1_DATA, LEC2_DATA, LEC3_DATA, LEC4_DATA, LEC5_DATA,
    LEC6_DATA, LEC7_DATA, LEC8_DATA, LEC9_DATA, LEC10_DATA,
]


def icon_svg(name, cls="w-4 h-4 shrink-0"):
    paths = {
        "shield": '<path d="M12 2.5 4.5 5.5v6c0 4.6 3.2 8.7 7.5 10 4.3-1.3 7.5-5.4 7.5-10v-6L12 2.5Z"/>',
        "grid": '<rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><rect x="14" y="14" width="7" height="7" rx="1"/>',
        "file": '<path d="M14 2.5H6a1.5 1.5 0 0 0-1.5 1.5v16A1.5 1.5 0 0 0 6 21.5h12a1.5 1.5 0 0 0 1.5-1.5V8L14 2.5Z"/><path d="M14 2.5V8h5.5"/><path d="M8.5 13h7"/><path d="M8.5 17h5"/>',
        "search": '<circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/>',
        "check-circle": '<circle cx="12" cy="12" r="9"/><path d="m8.5 12.5 2.5 2.5 4.5-5"/>',
        "book": '<path d="M4 5.5A2.5 2.5 0 0 1 6.5 3H20v16H6.5A2.5 2.5 0 0 0 4 21.5v-16Z"/><path d="M4 18.5A2.5 2.5 0 0 1 6.5 16H20"/>',
        "layers": '<path d="m12 3 9 4.5-9 4.5-9-4.5L12 3Z"/><path d="m3 12 9 4.5 9-4.5"/><path d="m3 16.5 9 4.5 9-4.5"/>',
        "check-square": '<rect x="3.5" y="3.5" width="17" height="17" rx="2"/><path d="m8.5 12.5 2.5 2.5 4.5-5"/>',
        "shuffle": '<path d="M16 3h5v5"/><path d="M4 20 21 3"/><path d="M21 16v5h-5"/><path d="M15 15l6 6"/><path d="M4 4l5 5"/>',
        "rotate": '<path d="M3 12a9 9 0 1 0 3-6.7L3 8"/><path d="M3 3v5h5"/>',
        "flip": '<path d="M17 2.5 21 6.5l-4 4"/><path d="M3 11.5v-2a4 4 0 0 1 4-4h14"/><path d="m7 21.5-4-4 4-4"/><path d="M21 12.5v2a4 4 0 0 1-4 4H3"/>',
        "eye": '<path d="M2.5 12s3.5-6.5 9.5-6.5 9.5 6.5 9.5 6.5-3.5 6.5-9.5 6.5-9.5-6.5-9.5-6.5Z"/><circle cx="12" cy="12" r="2.5"/>',
        "zap": '<path d="M13 2.5 4.5 13h6.5l-1 8.5L19.5 11H13V2.5Z"/>',
        "arrow-up": '<path d="M12 19V5"/><path d="m5 12 7-7 7 7"/>',
        "close": '<path d="M18 6 6 18"/><path d="m6 6 12 12"/>',
    }
    body = paths.get(name, "")
    return (
        f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
        f'stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{body}</svg>'
    )


def generate_html():
    lectures_json = json.dumps(LECTURES, ensure_ascii=False)
    exam_mcqs_json = json.dumps(EXAM_MCQS, ensure_ascii=False)
    exam_tf_json = json.dumps(EXAM_TF_2025, ensure_ascii=False)
    exams_sections_html = generate_exams_html()

    total_lec_mcqs = sum(len(lec["mcqs"]) for lec in LECTURES)
    total_exam_mcqs = len(EXAM_MCQS)
    total_mcqs = total_lec_mcqs + total_exam_mcqs
    total_cards = sum(len(lec["memory_aids"]) for lec in LECTURES)

    nav_buttons_desktop = "\n".join(
        f'''                    <button type="button" onclick="switchLecture({i})" id="nav-btn-{i}" class="lec-nav-btn whitespace-nowrap px-2.5 py-1.5 rounded-[var(--radius-pill)] text-xs font-medium transition-colors duration-150 text-muted hover:text-ink hover:bg-paper-2 border border-transparent">
                        L{lec["number"]}: {lec["short_label"]}
                    </button>'''
        for i, lec in enumerate(LECTURES)
    )

    nav_buttons_mobile = "\n".join(
        f'''                <button type="button" onclick="switchLecture({i})" id="m-nav-btn-{i}" class="m-lec-btn whitespace-nowrap px-3 py-1.5 rounded-[var(--radius-pill)] text-xs font-medium text-muted hover:text-ink hover:bg-paper-2 border border-transparent">L{lec["number"]}: {lec["short_label"]}</button>'''
        for i, lec in enumerate(LECTURES)
    )

    sim_lecture_options = "\n".join(
        f'                        <option value="{lec["number"]}">Lecture {lec["number"]}: {lec["title"]}</option>'
        for lec in LECTURES
    )

    html_content = f"""<!DOCTYPE html>
<html lang="en" class="dark scroll-smooth">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>CyberTutor: Cybersecurity Exam Coach &amp; Memory Portal (10 Lectures + Solved Finals)</title>
    <meta name="description" content="Bilingual Arabic and English cybersecurity study portal covering 10 lectures, recall flashcards, a 200-question simulator, and solved Ain Shams University final exams.">
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible+Mono:wght@400;500;700&family=Cairo:wght@400;500;600;700&family=Host+Grotesk:wght@400;500;600;700&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="./tokens.css">
    <link rel="stylesheet" href="./base.css">
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css" crossorigin="anonymous">
    <script src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js" crossorigin="anonymous"></script>
    <script src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js" crossorigin="anonymous"></script>
    <script data-goatcounter="https://mahmoudsaad1307.goatcounter.com/count" async src="https://gc.zgo.at/count.js"></script>
    <script src="https://cdn.tailwindcss.com"></script>
    <script>
        tailwind.config = {{
            darkMode: 'class',
            theme: {{
                extend: {{
                    colors: {{
                        paper: 'var(--color-paper)',
                        'paper-2': 'var(--color-paper-2)',
                        'paper-3': 'var(--color-paper-3)',
                        ink: 'var(--color-ink)',
                        'ink-2': 'var(--color-ink-2)',
                        muted: 'var(--color-muted)',
                        rule: 'var(--color-rule)',
                        'rule-2': 'var(--color-rule-2)',
                        accent: 'var(--color-accent)',
                        'accent-ink': 'var(--color-accent-ink)',
                        'accent-soft': 'var(--color-accent-soft)',
                        cool: 'var(--color-cool)',
                        'cool-soft': 'var(--color-cool-soft)',
                        ok: 'var(--color-ok)',
                        'ok-soft': 'var(--color-ok-soft)',
                        bad: 'var(--color-bad)',
                        'bad-soft': 'var(--color-bad-soft)'
                    }},
                    fontFamily: {{
                        sans: ['var(--font-body)'],
                        display: ['var(--font-display)'],
                        mono: ['var(--font-outlier)'],
                        arabic: ['var(--font-body)']
                    }}
                }}
            }}
        }}
    </script>
    <style>
        /* Hallmark · shape: app screen · genre: modern-minimal · theme: Console (by request) · redesign: full
         * nav: sticky top bar + lecture strip · signature: 200-question exam simulator and interactive MCQ engine · states: default, hover, focus-visible, active, disabled, correct, incorrect, mastered · console: graphite
         * axes: dark/grotesk-sans/chromatic-amber · posture: restrained · contrast: pass · v2.0.0 */
        /* Hallmark · pre-emit critique: P5 H5 E5 S4 R5 V4 · weakest: S, replaced generic cyan/purple gradients and emoji icons with Console graphite panels, 1px hairline rules, amber operator accents, and 1px stroke SVG glyphs */
        .ar-block {{
            direction: rtl;
            text-align: right;
            line-height: 1.8;
        }}
        .en-inline {{
            direction: ltr;
            unicode-bidi: isolate;
            display: inline-block;
            font-family: var(--font-body);
        }}
        .katex {{
            font-size: 1.06em;
            direction: ltr;
            unicode-bidi: isolate;
        }}
        .katex-display {{
            margin: 0.4rem 0;
            padding: 0.2rem 0;
            overflow-x: auto;
            overflow-y: hidden;
            direction: ltr;
            text-align: left;
        }}
        .katex-display > .katex {{
            text-align: left;
        }}
        .math-box {{
            direction: ltr;
            text-align: left;
            padding: 0.85rem 1rem;
            border-radius: var(--radius-pill);
            background: var(--color-paper-2);
            border: 1px solid var(--color-rule);
            overflow-x: auto;
        }}
        .math-step {{
            padding: 0.45rem 0.75rem;
            border-left: 2px solid var(--color-rule-2);
            background: var(--color-paper-3);
            border-radius: 0 var(--radius-chip) var(--radius-chip) 0;
        }}
        .perspective-1000 {{
            perspective: 1000px;
        }}
        .transform-style-3d {{
            transform-style: preserve-3d;
        }}
        .backface-hidden {{
            backface-visibility: hidden;
            -webkit-backface-visibility: hidden;
        }}
        .rotate-y-180 {{
            transform: rotateY(180deg);
        }}
        .flipped {{
            transform: rotateY(180deg);
        }}
        ::-webkit-scrollbar {{
            width: 7px;
            height: 7px;
        }}
        ::-webkit-scrollbar-track {{
            background: var(--color-paper-3);
        }}
        ::-webkit-scrollbar-thumb {{
            background: var(--color-rule-2);
            border-radius: 4px;
        }}
        ::-webkit-scrollbar-thumb:hover {{
            background: var(--color-muted);
        }}
        .scrollbar-none::-webkit-scrollbar {{
            display: none;
        }}
        .option-card {{
            transition: background-color var(--dur-micro) var(--ease-out), border-color var(--dur-micro) var(--ease-out), transform var(--dur-micro) var(--ease-out);
        }}
        .option-card:hover:not(.locked) {{
            transform: translateY(-1px);
        }}
        .concept-fig {{
            background: var(--color-paper-3);
            border: var(--rule-hair) solid var(--color-rule);
            border-radius: var(--radius-card);
            padding: var(--space-xs);
            cursor: zoom-in;
            transition: border-color var(--dur-short) var(--ease-out), transform var(--dur-short) var(--ease-out);
        }}
        .concept-fig:hover {{
            transform: translateY(-1px);
            border-color: var(--color-cool);
        }}
        .concept-fig img {{
            background: var(--stage-light);
            border-radius: var(--radius-pill);
            width: 100%;
            max-height: 220px;
            object-fit: contain;
            display: block;
        }}
        .concept-fig figcaption {{
            margin-top: var(--space-xs);
            font-size: var(--text-xs);
            color: var(--color-muted);
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: var(--space-xs);
        }}
        .overlay-scrim {{
            background: var(--color-overlay);
        }}
        .fig-stage {{
            background: var(--stage-light);
        }}
        #floatingHUD {{
            transition: transform var(--dur-short) var(--ease-out), opacity var(--dur-short) var(--ease-out);
        }}
        @keyframes slideDown {{
            0% {{ opacity: 0; transform: translateY(-6px); }}
            100% {{ opacity: 1; transform: translateY(0); }}
        }}
        .animate-slide-down {{
            animation: slideDown var(--dur-short) var(--ease-out) forwards;
        }}
        @media print {{
            header, #floatingHUD, .lec-nav-btn, .tab-btn, button {{
                display: none !important;
            }}
            body {{
                background: var(--print-paper) !important;
                color: var(--print-ink) !important;
            }}
            .tab-panel {{
                display: block !important;
            }}
        }}
    </style>
</head>
<body class="bg-paper text-ink min-h-screen flex flex-col antialiased">

    <!-- Top Sticky Header -->
    <header class="sticky top-0 z-[300] bg-paper-3 border-b border-rule">
        <div class="max-w-[var(--container)] mx-auto px-4 sm:px-6 lg:px-8">
            <div class="flex items-center justify-between h-16 gap-3">
                <!-- Brand / Wordmark -->
                <div class="flex items-center gap-3 cursor-pointer shrink-0" onclick="switchLecture(0)">
                    <div class="w-9 h-9 rounded-[var(--radius-pill)] bg-paper-2 border border-rule-2 flex items-center justify-center text-accent">
                        {icon_svg("shield", "w-5 h-5")}
                    </div>
                    <div>
                        <div class="flex items-center gap-2">
                            <span class="font-semibold text-base tracking-tight text-ink">CyberTutor</span>
                            <span class="text-xs px-2 py-0.5 rounded-[var(--radius-chip)] bg-paper-2 border border-rule text-muted num">10 Lecs</span>
                        </div>
                        <p class="text-xs text-muted hidden sm:block">INF423, Ain Shams University</p>
                    </div>
                </div>

                <!-- Special Mode Tabs + Search + Live Score -->
                <div class="flex items-center gap-2 sm:gap-2.5 overflow-x-auto scrollbar-none">
                    <button type="button" onclick="switchToSimulator()" id="nav-btn-sim" class="lec-nav-btn whitespace-nowrap px-3 py-1.5 rounded-[var(--radius-pill)] text-xs font-medium transition-colors duration-150 text-ink bg-paper-2 hover:border-rule-2 border border-rule flex items-center gap-1.5">
                        {icon_svg("grid", "w-3.5 h-3.5 text-cool")}
                        <span>{total_lec_mcqs}Q Simulator</span>
                    </button>

                    <button type="button" onclick="switchToExams()" id="nav-btn-exams" class="lec-nav-btn whitespace-nowrap px-3 py-1.5 rounded-[var(--radius-pill)] text-xs font-medium transition-colors duration-150 text-ink bg-paper-2 hover:border-rule-2 border border-rule flex items-center gap-1.5">
                        {icon_svg("file", "w-3.5 h-3.5 text-ok")}
                        <span>Solved Finals 25/23</span>
                    </button>

                    <div class="relative hidden lg:block w-52 xl:w-60">
                        <input type="text" id="globalSearch" placeholder="Search (BLP, Evil Twin, RSA)…" aria-label="Search lectures and exams"
                            class="w-full bg-paper border border-rule rounded-[var(--radius-pill)] pl-3 pr-8 py-1.5 text-xs text-ink placeholder-muted focus:outline-none focus:border-accent"
                            oninput="handleSearch(this.value)">
                        <span class="absolute right-2.5 top-2 text-muted pointer-events-none">{icon_svg("search", "w-3.5 h-3.5")}</span>
                    </div>

                    <!-- Live Overall Answered Counter -->
                    <div id="headerOverallStats" class="px-3 py-1.5 bg-paper-2 rounded-[var(--radius-pill)] border border-rule text-xs hidden sm:flex items-center gap-2 cursor-pointer shrink-0 hover:border-rule-2 transition-colors" onclick="switchToSimulator()" title="Click to view full exam simulator">
                        <span class="flex items-center gap-1.5 text-ok font-semibold measured" id="headerScoreLive">
                            {icon_svg("check-circle", "w-3.5 h-3.5")}
                            <span><span id="headerCorrectCount">0</span>/{total_lec_mcqs}</span>
                        </span>
                        <span class="text-rule-2">|</span>
                        <span class="text-cool font-medium measured" id="headerAccuracyLive">0% Acc</span>
                    </div>
                </div>
            </div>

            <!-- Desktop 10-Lecture Strip -->
            <nav class="hidden md:flex items-center gap-1 py-2 border-t border-rule overflow-x-auto scrollbar-none" id="lectureNav" aria-label="Lecture navigation">
{nav_buttons_desktop}
            </nav>

            <!-- Mobile lecture scroll bar -->
            <div class="flex md:hidden overflow-x-auto py-2 gap-1.5 border-t border-rule -mx-4 px-4 scrollbar-none" id="mobileLectureNav">
{nav_buttons_mobile}
                <button type="button" onclick="switchToSimulator()" id="m-nav-btn-sim" class="m-lec-btn whitespace-nowrap px-3 py-1.5 rounded-[var(--radius-pill)] text-xs font-medium bg-paper-2 text-ink border border-rule">{total_lec_mcqs}Q Exam</button>
                <button type="button" onclick="switchToExams()" id="m-nav-btn-exams" class="m-lec-btn whitespace-nowrap px-3 py-1.5 rounded-[var(--radius-pill)] text-xs font-medium bg-paper-2 text-ink border border-rule">Solved Finals</button>
            </div>
        </div>
    </header>

    <!-- Course Overview Header Band -->
    <div class="bg-paper-2 border-b border-rule py-6 px-4 sm:px-6 lg:px-8">
        <div class="max-w-[var(--container)] mx-auto">
            <div class="flex flex-col lg:flex-row lg:items-center justify-between gap-6">
                <div class="space-y-2">
                    <div class="text-xs text-cool font-medium">
                        Ain Shams University, FCIS, INF423 Cyber Security
                    </div>
                    <h1 class="text-2xl sm:text-3xl font-medium text-ink">
                        Cybersecurity Complete 10-Lecture Coach
                    </h1>
                    <p class="ar-block text-ink-2 text-xs sm:text-sm max-w-3xl">
                        شرح مبسط بالعربي لكل المفاهيم مع الحفاظ على المصطلحات الإنجليزية (<span class="en-inline text-cool">English Terminology</span>) كما هي، مع طرق حفظ سريعة وخطوات عملية في كل محاضرة، وحل كامل ومبسط لامتحاني <span class="en-inline text-ok font-semibold">Final 2025 &amp; Final 2023</span> وتحديد أهم نقاط الامتحان في كل محاضرة.
                    </p>
                </div>

                <!-- Ruled Tally Strip (Console style, 1px seams) -->
                <div class="grid grid-cols-4 bg-paper-3 border border-rule rounded-[var(--radius-card)] divide-x divide-rule text-center shrink-0">
                    <div class="px-4 py-3">
                        <div class="text-lg sm:text-xl font-medium measured text-cool">{len(LECTURES)}</div>
                        <div class="text-xs text-muted mt-0.5">Lectures</div>
                    </div>
                    <div class="px-4 py-3">
                        <div class="text-lg sm:text-xl font-medium measured text-ok">{total_mcqs}</div>
                        <div class="text-xs text-muted mt-0.5">Total MCQs</div>
                    </div>
                    <div class="px-4 py-3">
                        <div class="text-lg sm:text-xl font-medium measured text-accent" id="heroStreakDisplay">0</div>
                        <div class="text-xs text-muted mt-0.5">Best Streak</div>
                    </div>
                    <div class="px-4 py-3">
                        <div class="text-lg sm:text-xl font-medium measured text-ink" id="heroMasteredCount">0/{total_cards}</div>
                        <div class="text-xs text-muted mt-0.5">Mastered</div>
                    </div>
                </div>
            </div>
        </div>
    </div>

    <!-- Main Container -->
    <main class="flex-1 max-w-[var(--container)] w-full mx-auto px-4 sm:px-6 lg:px-8 py-7 pb-24">

        <!-- ========================================== -->
        <!-- VIEW 1: INDIVIDUAL LECTURE MODE (L1 - L10) -->
        <!-- ========================================== -->
        <div id="view-lecture" class="space-y-6">

            <!-- Current Lecture Header Card -->
            <div class="p-5 sm:p-6 rounded-[var(--radius-card)] bg-paper-2 border border-rule">
                <div class="flex flex-col md:flex-row md:items-center justify-between gap-5">
                    <div>
                        <h2 id="currentLecTitle" class="text-2xl sm:text-3xl font-medium text-ink">
                            Lecture 1: Introduction to Cybersecurity
                        </h2>
                        <div class="flex flex-wrap items-center gap-2.5 mt-1.5">
                            <span id="currentLecBadge" class="inline-block px-2 py-0.5 rounded-[var(--radius-chip)] bg-cool-soft border border-cool/40 text-cool text-xs font-medium">
                                L1: Foundations
                            </span>
                            <p id="currentLecMeta" class="text-xs text-muted">
                                Instructor: Dr. Alshaimaa Abo-alian, Ain Shams University
                            </p>
                        </div>
                    </div>

                    <!-- Lecture Content Switcher Tabs (Summary / Memory / Problems / Quiz) -->
                    <div class="flex flex-wrap items-center gap-1.5 p-1 bg-paper-3 border border-rule rounded-[var(--radius-pill)] shrink-0 self-start md:self-auto">
                        <button type="button" onclick="switchTab('summary')" id="tab-btn-summary" class="tab-btn whitespace-nowrap px-3.5 py-2 rounded-[var(--radius-chip)] text-xs font-semibold transition-colors duration-150 bg-accent text-accent-ink flex items-center gap-1.5">
                            {icon_svg("book", "w-3.5 h-3.5")}
                            <span>الشرح والملخص</span>
                        </button>
                        <button type="button" onclick="switchTab('memory')" id="tab-btn-memory" class="tab-btn whitespace-nowrap px-3.5 py-2 rounded-[var(--radius-chip)] text-xs font-medium transition-colors duration-150 text-ink-2 hover:text-ink hover:bg-paper-2 flex items-center gap-1.5">
                            {icon_svg("layers", "w-3.5 h-3.5")}
                            <span>طرق الحفظ</span>
                        </button>
                        <button type="button" onclick="switchTab('problems')" id="tab-btn-problems" class="hidden tab-btn whitespace-nowrap px-3.5 py-2 rounded-[var(--radius-chip)] text-xs font-medium transition-colors duration-150 text-ink-2 hover:text-ink hover:bg-paper-2 flex items-center gap-1.5">
                            {icon_svg("zap", "w-3.5 h-3.5")}
                            <span>مسائل الفاينال</span>
                        </button>
                        <button type="button" onclick="switchTab('mcq')" id="tab-btn-mcq" class="tab-btn whitespace-nowrap px-3.5 py-2 rounded-[var(--radius-chip)] text-xs font-medium transition-colors duration-150 text-ink-2 hover:text-ink hover:bg-paper-2 flex items-center gap-1.5">
                            {icon_svg("check-square", "w-3.5 h-3.5")}
                            <span>Quiz</span>
                            <span id="tabQuizPill" class="px-1.5 py-0.5 bg-paper-2 text-cool border border-rule rounded-[var(--radius-chip)] text-xs measured">20 Qs</span>
                        </button>
                    </div>
                </div>
            </div>

            <!-- TAB 1: SIMPLIFIED ARABIC+ENGLISH SUMMARY & EXAM HOTSPOTS -->
            <section id="panel-summary" class="tab-panel">
                <div id="summaryContainer"></div>
            </section>

            <!-- TAB 1.5: STEP-BY-STEP EXAM PROBLEMS & ESSAYS (L3, L4, L5) -->
            <section id="panel-problems" class="tab-panel hidden">
                <div id="problemsContainer" class="space-y-6"></div>
            </section>

            <!-- TAB 2: MEMORY & MEMORIZATION AIDS -->
            <section id="panel-memory" class="tab-panel hidden space-y-6">
                <!-- Flashcard Controls Toolbar -->
                <div class="p-4 sm:p-5 rounded-[var(--radius-card)] bg-paper-2 border border-rule flex flex-col sm:flex-row sm:items-center justify-between gap-4">
                    <div>
                        <div class="flex items-center gap-2.5 flex-wrap">
                            <h3 class="text-lg font-medium text-ink">
                                High-Speed Recall Flashcards
                            </h3>
                            <span id="flashcardMasteryPill" class="px-2.5 py-0.5 rounded-[var(--radius-chip)] text-xs font-medium bg-accent-soft text-accent border border-accent/40 measured">
                                0 Mastered
                            </span>
                        </div>
                        <p class="ar-block text-xs text-muted mt-1">اضغط على أي كارت علشان تقلبه وتفتكر المفهوم، واضغط علامة النجمة عشان تعلمه كـ <span class="en-inline text-accent">Mastered</span>.</p>
                    </div>
                    <div class="flex items-center gap-2 shrink-0">
                        <button type="button" onclick="flipAllCards()" class="whitespace-nowrap px-3.5 py-1.5 rounded-[var(--radius-pill)] bg-paper-3 hover:border-rule-2 text-xs font-medium text-cool border border-rule transition-colors flex items-center gap-1.5">
                            {icon_svg("flip", "w-3.5 h-3.5")}
                            <span>Flip All</span>
                        </button>
                        <button type="button" onclick="resetAllCards()" class="whitespace-nowrap px-3.5 py-1.5 rounded-[var(--radius-pill)] bg-paper-3 hover:border-rule-2 text-xs font-medium text-ink-2 border border-rule transition-colors flex items-center gap-1.5">
                            {icon_svg("rotate", "w-3.5 h-3.5")}
                            <span>Reset Flips</span>
                        </button>
                    </div>
                </div>

                <!-- Flashcards Grid -->
                <div id="flashcardsGrid" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4"></div>

                <!-- Memorization Hacks, Mnemonics & Active Recall Drills -->
                <div id="memoryDrillsContainer"></div>
            </section>

            <!-- TAB 3: MULTIPLE CHOICE QUESTIONS -->
            <section id="panel-mcq" class="tab-panel hidden space-y-6">
                <div class="p-5 rounded-[var(--radius-card)] bg-paper-2 border border-rule flex flex-col md:flex-row md:items-center justify-between gap-4">
                    <div>
                        <div class="flex items-center gap-3 flex-wrap">
                            <h3 class="text-xl font-medium text-ink">
                                High-Yield English MCQs
                            </h3>
                            <span id="lecQuizLiveScore" class="px-3 py-1 rounded-[var(--radius-chip)] text-xs font-medium bg-ok-soft text-ok border border-ok/40 measured">
                                0 / 20 Correct (0%)
                            </span>
                        </div>
                        <p class="text-xs text-muted mt-1">
                            <span class="text-ok font-semibold">Instant Feedback:</span> Questions &amp; options in English (exam format) with concise Arabic+English explanations.
                        </p>
                    </div>
                    <div class="flex items-center gap-2 shrink-0">
                        <button type="button" onclick="resetCurrentLectureQuiz()" class="whitespace-nowrap px-3.5 py-2 rounded-[var(--radius-pill)] bg-paper-3 hover:border-rule-2 font-medium text-ink-2 text-xs border border-rule transition-colors flex items-center gap-1.5">
                            {icon_svg("rotate", "w-3.5 h-3.5")}
                            <span>Reset Quiz</span>
                        </button>
                        <button type="button" onclick="revealAllLectureExplanations()" class="whitespace-nowrap px-3.5 py-2 rounded-[var(--radius-pill)] bg-paper-3 hover:border-rule-2 font-medium text-cool text-xs border border-cool/40 transition-colors flex items-center gap-1.5">
                            {icon_svg("eye", "w-3.5 h-3.5")}
                            <span>Reveal All Explanations</span>
                        </button>
                    </div>
                </div>

                <!-- Quick Jump Question Navigator Pills -->
                <div class="p-4 rounded-[var(--radius-card)] bg-paper-3 border border-rule">
                    <div class="flex items-center justify-between mb-2.5 flex-wrap gap-2">
                        <span class="text-xs text-muted font-medium">Quick Jump Navigator (20 Questions):</span>
                        <div class="flex items-center gap-3 text-xs text-muted">
                            <span class="flex items-center gap-1.5"><span class="w-2.5 h-2.5 rounded-sm bg-ok inline-block"></span> Correct</span>
                            <span class="flex items-center gap-1.5"><span class="w-2.5 h-2.5 rounded-sm bg-bad inline-block"></span> Incorrect</span>
                            <span class="flex items-center gap-1.5"><span class="w-2.5 h-2.5 rounded-sm bg-paper-2 border border-rule inline-block"></span> Unanswered</span>
                        </div>
                    </div>
                    <div id="lecQuestionNavGrid" class="flex flex-wrap gap-1.5"></div>
                </div>

                <!-- Questions Container -->
                <div id="questionsContainer" class="space-y-4"></div>
            </section>
        </div>

        <!-- ============================================================== -->
        <!-- VIEW 2: GLOBAL 200-QUESTION SHUFFLED EXAM SIMULATOR (ALL LECS) -->
        <!-- ============================================================== -->
        <div id="view-simulator" class="hidden space-y-6">
            <div class="p-6 rounded-[var(--radius-card)] bg-paper-2 border border-rule">
                <div class="flex flex-col lg:flex-row lg:items-center justify-between gap-5">
                    <div>
                        <div class="inline-flex items-center gap-2 px-2.5 py-1 rounded-[var(--radius-chip)] bg-cool-soft border border-cool/40 text-cool text-xs font-medium mb-2">
                            <span>All {len(LECTURES)} Lectures Aggregated</span>
                            <span class="text-rule-2">|</span>
                            <span id="simulatorSeedBadge">Randomized Exam Order</span>
                        </div>
                        <h2 class="text-2xl sm:text-3xl font-medium text-ink">
                            All-Lectures Grand Exam Simulator ({total_lec_mcqs} Qs)
                        </h2>
                        <p class="text-xs sm:text-sm text-ink-2 mt-1.5 max-w-2xl">
                            {total_lec_mcqs} high-yield English MCQs across Lectures 1 through 10 with instant feedback, lecture source tags, and concise Arabic+English justifications.
                        </p>
                    </div>

                    <div class="flex items-center gap-2.5 shrink-0 self-start lg:self-auto">
                        <button type="button" onclick="reshuffleSimulatorQuestions()" class="whitespace-nowrap px-4 py-2 rounded-[var(--radius-pill)] bg-accent hover:opacity-90 text-accent-ink font-semibold text-xs transition-opacity flex items-center gap-2">
                            {icon_svg("shuffle", "w-3.5 h-3.5")}
                            <span>Reshuffle Order</span>
                        </button>
                        <button type="button" onclick="resetSimulatorProgress()" class="whitespace-nowrap px-4 py-2 rounded-[var(--radius-pill)] bg-paper-3 hover:border-rule-2 text-ink-2 font-medium text-xs border border-rule transition-colors flex items-center gap-1.5">
                            {icon_svg("rotate", "w-3.5 h-3.5")}
                            <span>Reset All</span>
                        </button>
                    </div>
                </div>
            </div>

            <!-- Simulator Filter & Stats Toolbar -->
            <div class="p-4 sm:p-5 rounded-[var(--radius-card)] bg-paper-2 border border-rule flex flex-col md:flex-row md:items-center justify-between gap-4">
                <div class="flex flex-wrap items-center gap-1.5" id="simFilterChips">
                    <button type="button" onclick="setSimFilter('all')" id="sim-flt-all" class="whitespace-nowrap px-3 py-1.5 rounded-[var(--radius-pill)] text-xs font-semibold transition-colors bg-accent text-accent-ink">
                        All (<span id="simCountAll" class="measured">{total_lec_mcqs}</span>)
                    </button>
                    <button type="button" onclick="setSimFilter('unanswered')" id="sim-flt-unanswered" class="whitespace-nowrap px-3 py-1.5 rounded-[var(--radius-pill)] text-xs font-medium transition-colors text-ink-2 hover:text-ink bg-paper-3 border border-rule">
                        Unanswered (<span id="simCountUnanswered" class="measured">{total_lec_mcqs}</span>)
                    </button>
                    <button type="button" onclick="setSimFilter('incorrect')" id="sim-flt-incorrect" class="whitespace-nowrap px-3 py-1.5 rounded-[var(--radius-pill)] text-xs font-medium transition-colors text-bad hover:bg-bad-soft bg-paper-3 border border-rule">
                        Missed / Review (<span id="simCountIncorrect" class="measured">0</span>)
                    </button>
                    <button type="button" onclick="setSimFilter('correct')" id="sim-flt-correct" class="whitespace-nowrap px-3 py-1.5 rounded-[var(--radius-pill)] text-xs font-medium transition-colors text-ok hover:bg-ok-soft bg-paper-3 border border-rule">
                        Correct (<span id="simCountCorrect" class="measured">0</span>)
                    </button>
                </div>

                <div class="flex items-center gap-2">
                    <label for="simLecFilterSelect" class="text-xs text-muted font-medium">Source:</label>
                    <select id="simLecFilterSelect" onchange="setSimLectureFilter(this.value)" class="bg-paper-3 border border-rule rounded-[var(--radius-pill)] px-3 py-1.5 text-xs text-ink focus:outline-none focus:border-accent">
                        <option value="all">All Lectures (1 - 10)</option>
{sim_lecture_options}
                    </select>
                </div>
            </div>

            <!-- Simulator Jump Matrix -->
            <div class="p-4 rounded-[var(--radius-card)] bg-paper-3 border border-rule">
                <div class="flex items-center justify-between mb-3">
                    <div class="flex items-center gap-2.5">
                        <span class="text-xs text-ink-2 font-medium">Exam Matrix ({total_lec_mcqs} Questions):</span>
                        <span id="simMatrixProgress" class="text-xs text-cool measured">0 answered</span>
                    </div>
                    <button type="button" onclick="toggleMatrixExpand()" id="matrixToggleBtn" class="text-xs text-muted hover:text-ink transition-colors">
                        Collapse Matrix
                    </button>
                </div>
                <div id="simMatrixContainer" class="flex flex-wrap gap-1 max-h-56 overflow-y-auto pr-1"></div>
            </div>

            <div id="simQuestionsContainer" class="space-y-4"></div>
        </div>

        <!-- ============================================================== -->
        <!-- VIEW 3: OFFICIAL FINAL EXAMS SOLVED HUB (2025 & 2023 + BLP)    -->
        <!-- ============================================================== -->
        <div id="view-exams" class="hidden space-y-6">
            <div class="p-6 sm:p-7 rounded-[var(--radius-card)] bg-paper-2 border border-rule">
                <div class="flex flex-col lg:flex-row lg:items-center justify-between gap-5">
                    <div>
                        <h2 class="text-2xl sm:text-3xl font-medium text-ink">
                            Solved Final Exams (11/01/2025 &amp; 23/01/2023)
                        </h2>
                        <p class="text-xs text-ok mt-1 font-medium">
                            Ain Shams University, FCIS, Official Final Exams
                        </p>
                        <p class="ar-block text-xs sm:text-sm text-ink-2 mt-1.5 max-w-3xl">
                            حلول نموذجية مختصرة ومباشرة لكل سؤال في امتحاني الفاينال (<span class="en-inline text-cool">Final 2025</span> و <span class="en-inline text-accent">Final 2023</span>) مع شرح واضح بالعربي للمفاهيم والخطوات الرياضية و<span class="en-inline text-ok">SQL DCL</span>، بالإضافة لمسألة <span class="en-inline text-ink">Bell-LaPadula</span>.
                        </p>
                    </div>

                    <div class="grid grid-cols-3 bg-paper-3 border border-rule rounded-[var(--radius-card)] divide-x divide-rule text-center shrink-0">
                        <div class="px-4 py-3">
                            <div class="text-xl font-medium measured text-ok">2</div>
                            <div class="text-xs text-muted mt-0.5">Full Finals</div>
                        </div>
                        <div class="px-4 py-3">
                            <div class="text-xl font-medium measured text-cool">20</div>
                            <div class="text-xs text-muted mt-0.5">T/F + MCQs</div>
                        </div>
                        <div class="px-4 py-3">
                            <div class="text-xl font-medium measured text-accent">7</div>
                            <div class="text-xs text-muted mt-0.5">Written Qs</div>
                        </div>
                    </div>
                </div>
            </div>

            <!-- Quick Jump Anchor Pills -->
            <div class="sticky top-28 z-[200] bg-paper-3 p-2.5 rounded-[var(--radius-card)] border border-rule flex flex-wrap items-center gap-2">
                <span class="text-xs text-muted px-2 font-medium">Jump to:</span>
                <a href="#exam2025-q1" class="px-2.5 py-1 rounded-[var(--radius-chip)] text-xs bg-paper-2 hover:border-rule-2 text-cool border border-rule transition-colors">2025 Q1: 10 T/F</a>
                <a href="#exam2025-q2" class="px-2.5 py-1 rounded-[var(--radius-chip)] text-xs bg-paper-2 hover:border-rule-2 text-cool border border-rule transition-colors">2025 Q2: Auth Protocol</a>
                <a href="#exam2025-q3" class="px-2.5 py-1 rounded-[var(--radius-chip)] text-xs bg-paper-2 hover:border-rule-2 text-cool border border-rule transition-colors">2025 Q3: 62⁸ Rainbow</a>
                <a href="#exam2025-q4" class="px-2.5 py-1 rounded-[var(--radius-chip)] text-xs bg-paper-2 hover:border-rule-2 text-cool border border-rule transition-colors">2025 Q4: DB Matrix &amp; SQL</a>
                <a href="#exam2023-q1" class="px-2.5 py-1 rounded-[var(--radius-chip)] text-xs bg-paper-2 hover:border-rule-2 text-accent border border-rule transition-colors">2023 Q1: 10 MCQs</a>
                <a href="#exam2023-q2" class="px-2.5 py-1 rounded-[var(--radius-chip)] text-xs bg-paper-2 hover:border-rule-2 text-accent border border-rule transition-colors">2023 Q2: RSA Math</a>
                <a href="#exam2023-q3" class="px-2.5 py-1 rounded-[var(--radius-chip)] text-xs bg-paper-2 hover:border-rule-2 text-accent border border-rule transition-colors">2023 Q3: Diffie-Hellman</a>
                <a href="#exam2023-q4" class="px-2.5 py-1 rounded-[var(--radius-chip)] text-xs bg-paper-2 hover:border-rule-2 text-accent border border-rule transition-colors">2023 Q4: Schema SQL DCL</a>
                <a href="#exam2023-q5" class="px-2.5 py-1 rounded-[var(--radius-chip)] text-xs bg-paper-2 hover:border-rule-2 text-accent border border-rule transition-colors">2023 Q5: Auth Protocol</a>
                <a href="#exam-sec-blp" class="px-2.5 py-1 rounded-[var(--radius-chip)] text-xs bg-paper-2 hover:border-rule-2 text-ok border border-rule transition-colors">Bonus: BLP Matrix</a>
            </div>

            {exams_sections_html}
        </div>

    </main>

    <!-- FLOATING REAL-TIME HUD -->
    <div id="floatingHUD" class="fixed bottom-4 left-1/2 -translate-x-1/2 z-[250] bg-paper-3 border border-rule-2 rounded-[var(--radius-card)] px-5 py-3 flex items-center gap-4 sm:gap-6 max-w-[95vw]">
        <div class="flex items-center gap-2 text-xs">
            <span class="text-muted">Solved:</span>
            <span id="hudAnswered" class="font-semibold text-ink measured">0/20</span>
        </div>
        <div class="w-px h-5 bg-rule"></div>
        <div class="flex items-center gap-2 text-xs">
            <span class="text-muted">Score:</span>
            <span id="hudScore" class="font-semibold text-ok measured">0</span>
            <span id="hudAccuracy" class="text-cool text-xs measured">(0%)</span>
        </div>
        <div class="w-px h-5 bg-rule"></div>
        <div class="flex items-center gap-1.5 text-xs">
            <span id="hudStreakFlame" class="text-accent">{icon_svg("zap", "w-3.5 h-3.5")}</span>
            <span id="hudStreak" class="font-semibold text-accent measured">0 Streak</span>
        </div>
        <div class="w-px h-5 bg-rule hidden sm:block"></div>
        <button type="button" onclick="scrollToTop()" class="hidden sm:flex items-center gap-1 text-xs text-muted hover:text-ink transition-colors whitespace-nowrap">
            {icon_svg("arrow-up", "w-3.5 h-3.5")}
            <span>Top</span>
        </button>
    </div>

    <!-- IMAGE LIGHTBOX MODAL -->
    <div id="imgLightboxModal" onclick="closeLightbox()" class="fixed inset-0 z-[400] hidden overlay-scrim flex items-center justify-center p-4 sm:p-8 cursor-zoom-out">
        <div onclick="event.stopPropagation()" class="relative max-w-5xl w-full bg-paper-2 border border-rule-2 rounded-[var(--radius-card)] p-3 sm:p-5 cursor-default">
            <div class="flex items-center justify-between gap-3 mb-3">
                <span id="lightboxCaption" class="ar-block text-xs sm:text-sm font-semibold text-cool"></span>
                <button type="button" onclick="closeLightbox()" class="whitespace-nowrap px-3 py-1.5 rounded-[var(--radius-pill)] bg-paper-3 hover:border-bad text-xs text-ink border border-rule transition-colors shrink-0 flex items-center gap-1.5">
                    {icon_svg("close", "w-3.5 h-3.5")}
                    <span>Close (ESC)</span>
                </button>
            </div>
            <div class="fig-stage rounded-[var(--radius-pill)] p-2 flex items-center justify-center max-h-[78vh] overflow-auto">
                <img id="lightboxImg" data-src="placeholder" alt="Concept visual" class="max-h-[74vh] w-auto object-contain rounded" />
            </div>
        </div>
    </div>

    <!-- Footer -->
    <footer class="mt-16 border-t border-rule bg-paper-3 py-8 px-4 sm:px-6 lg:px-8 text-xs text-muted">
        <div class="max-w-[var(--container)] mx-auto flex flex-col sm:flex-row items-center justify-between gap-4">
            <div class="flex items-center gap-2">
                <span class="text-ink font-semibold">CyberTutor Portal</span>
                <span class="text-rule-2">|</span>
                <span>Faculty of Computers &amp; Information Sciences, Ain Shams University</span>
            </div>
            <div>
                INF423 Cyber Security, <strong class="text-ink-2">Dr. Alshaimaa Abo-alian &amp; Prof. Walaa Khaled</strong>
            </div>
        </div>
    </footer>

    <!-- INLINE APPLICATION LOGIC -->
    <script>
        const LECTURES_DATA = {lectures_json};
        const EXAM_MCQS = {exam_mcqs_json};
        const EXAM_TF_2025 = {exam_tf_json};
        const TOTAL_LEC_MCQS = LECTURES_DATA.reduce((sum, l) => sum + l.mcqs.length, 0);
        const TOTAL_FLASHCARDS = LECTURES_DATA.reduce((sum, l) => sum + l.memory_aids.length, 0);

        const SVG_CHECK = '<svg class="w-3.5 h-3.5 shrink-0" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12.5 9.5 17 19 7.5"/></svg>';
        const SVG_CROSS = '<svg class="w-3.5 h-3.5 shrink-0" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 6 6 18"/><path d="m6 6 12 12"/></svg>';
        const SVG_STAR = '<svg class="w-4 h-4 shrink-0" viewBox="0 0 24 24" fill="currentColor" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" aria-hidden="true"><path d="m12 3 2.8 5.7 6.2.9-4.5 4.4 1.1 6.2L12 17.2l-5.6 3 1.1-6.2L3 9.6l6.2-.9L12 3Z"/></svg>';
        const SVG_STAR_OUTLINE = '<svg class="w-4 h-4 shrink-0" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" aria-hidden="true"><path d="m12 3 2.8 5.7 6.2.9-4.5 4.4 1.1 6.2L12 17.2l-5.6 3 1.1-6.2L3 9.6l6.2-.9L12 3Z"/></svg>';
        const SVG_FLIP = '<svg class="w-3.5 h-3.5 shrink-0" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M17 2.5 21 6.5l-4 4"/><path d="M3 11.5v-2a4 4 0 0 1 4-4h14"/><path d="m7 21.5-4-4 4-4"/><path d="M21 12.5v2a4 4 0 0 1-4 4H3"/></svg>';
        const SVG_BOOK = '<svg class="w-3.5 h-3.5 shrink-0" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 5.5A2.5 2.5 0 0 1 6.5 3H20v16H6.5A2.5 2.5 0 0 0 4 21.5v-16Z"/><path d="M4 18.5A2.5 2.5 0 0 1 6.5 16H20"/></svg>';
        const SVG_LAYERS = '<svg class="w-3.5 h-3.5 shrink-0" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m12 3 9 4.5-9 4.5-9-4.5L12 3Z"/><path d="m3 12 9 4.5 9-4.5"/><path d="m3 16.5 9 4.5 9-4.5"/></svg>';
        const SVG_CHECK_SQ = '<svg class="w-3.5 h-3.5 shrink-0" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3.5" y="3.5" width="17" height="17" rx="2"/><path d="m8.5 12.5 2.5 2.5 4.5-5"/></svg>';
        const SVG_GRID = '<svg class="w-3.5 h-3.5 shrink-0" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><rect x="14" y="14" width="7" height="7" rx="1"/></svg>';
        const SVG_FILE = '<svg class="w-3.5 h-3.5 shrink-0" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 2.5H6a1.5 1.5 0 0 0-1.5 1.5v16A1.5 1.5 0 0 0 6 21.5h12a1.5 1.5 0 0 0 1.5-1.5V8L14 2.5Z"/><path d="M14 2.5V8h5.5"/><path d="M8.5 13h7"/><path d="M8.5 17h5"/></svg>';

        let currentMode = 'lecture';
        let currentLecIndex = 0;
        let currentTab = 'summary';

        const STORAGE_KEY_ANSWERS = 'cybertutor_v3_answers';
        const STORAGE_KEY_MASTERED = 'cybertutor_v3_mastered';
        const STORAGE_KEY_EXAM_MCQ = 'cybertutor_v3_exam_mcq';
        const STORAGE_KEY_EXAM_TF = 'cybertutor_v3_exam_tf';

        let userAnswers = JSON.parse(localStorage.getItem(STORAGE_KEY_ANSWERS) || '{{}}');
        let masteredCards = JSON.parse(localStorage.getItem(STORAGE_KEY_MASTERED) || '{{}}');
        let examMCQAnswers = JSON.parse(localStorage.getItem(STORAGE_KEY_EXAM_MCQ) || '{{}}');
        let examTFAnswers = JSON.parse(localStorage.getItem(STORAGE_KEY_EXAM_TF) || '{{}}');

        let currentStreak = 0;
        let bestStreak = 0;

        let simulatorQuestions = [];
        let simCurrentFilter = 'all';
        let simCurrentLecFilter = 'all';
        let matrixExpanded = true;

        function initSimulatorData() {{
            simulatorQuestions = [];
            LECTURES_DATA.forEach((lec, lIdx) => {{
                lec.mcqs.forEach((mcq, qIdx) => {{
                    simulatorQuestions.push({{
                        ...mcq,
                        lecIndex: lIdx,
                        qIndex: qIdx,
                        globalKey: `${{lIdx}}_${{qIdx}}`,
                        lecNumber: lec.number,
                        lecTitle: lec.title,
                        lecBadge: lec.badge
                    }});
                }});
            }});
        }}

        function shuffleArray(arr) {{
            const shuffled = [...arr];
            for (let i = shuffled.length - 1; i > 0; i--) {{
                const j = Math.floor(Math.random() * (i + 1));
                [shuffled[i], shuffled[j]] = [shuffled[j], shuffled[i]];
            }}
            return shuffled;
        }}

        function switchLecture(index) {{
            currentMode = 'lecture';
            currentLecIndex = index;
            const lec = LECTURES_DATA[index];

            document.getElementById('view-lecture').classList.remove('hidden');
            document.getElementById('view-simulator').classList.add('hidden');
            document.getElementById('view-exams').classList.add('hidden');

            document.getElementById('currentLecBadge').innerText = lec.badge;
            document.getElementById('currentLecTitle').innerText = `Lecture ${{lec.number}}: ${{lec.title}}`;
            document.getElementById('currentLecMeta').innerText = `Instructor: ${{lec.instructor}}, ${{lec.faculty}}`;
            document.getElementById('tabQuizPill').innerText = `${{lec.mcqs.length}} Qs`;

            const probBtn = document.getElementById('tab-btn-problems');
            if (probBtn) {{
                if (lec.problems_html) probBtn.classList.remove('hidden');
                else probBtn.classList.add('hidden');
            }}
            if (currentTab === 'problems' && !lec.problems_html) {{
                switchTab('summary');
            }}

            updateNavPills();
            renderSummary();
            renderProblems();
            renderFlashcards();
            renderLectureMCQs();
            updateAllStats();
            window.scrollTo({{ top: 0, behavior: 'smooth' }});
        }}

        function switchToSimulator() {{
            currentMode = 'simulator';
            document.getElementById('view-lecture').classList.add('hidden');
            document.getElementById('view-simulator').classList.remove('hidden');
            document.getElementById('view-exams').classList.add('hidden');

            updateNavPills();
            if (simulatorQuestions.length === 0) {{
                initSimulatorData();
                simulatorQuestions = shuffleArray(simulatorQuestions);
            }}
            renderSimulatorView();
            updateAllStats();
            window.scrollTo({{ top: 0, behavior: 'smooth' }});
        }}

        function switchToExams() {{
            currentMode = 'exams';
            document.getElementById('view-lecture').classList.add('hidden');
            document.getElementById('view-simulator').classList.add('hidden');
            document.getElementById('view-exams').classList.remove('hidden');

            updateNavPills();
            renderExamTF();
            renderExamMCQs();
            renderMath(document.getElementById('view-exams'));
            updateAllStats();
            window.scrollTo({{ top: 0, behavior: 'smooth' }});
        }}

        function updateNavPills() {{
            for (let i = 0; i < LECTURES_DATA.length; i++) {{
                const btn = document.getElementById(`nav-btn-${{i}}`);
                const mBtn = document.getElementById(`m-nav-btn-${{i}}`);
                if (currentMode === 'lecture' && i === currentLecIndex) {{
                    if (btn) btn.className = "lec-nav-btn whitespace-nowrap px-2.5 py-1.5 rounded-[var(--radius-pill)] text-xs font-semibold transition-colors duration-150 bg-accent-soft text-accent border border-accent/50";
                    if (mBtn) mBtn.className = "m-lec-btn whitespace-nowrap px-3 py-1.5 rounded-[var(--radius-pill)] text-xs font-semibold bg-accent-soft text-accent border border-accent/50";
                }} else {{
                    if (btn) btn.className = "lec-nav-btn whitespace-nowrap px-2.5 py-1.5 rounded-[var(--radius-pill)] text-xs font-medium transition-colors duration-150 text-muted hover:text-ink hover:bg-paper-2 border border-transparent";
                    if (mBtn) mBtn.className = "m-lec-btn whitespace-nowrap px-3 py-1.5 rounded-[var(--radius-pill)] text-xs font-medium text-muted hover:text-ink hover:bg-paper-2 border border-transparent";
                }}
            }}

            const simBtn = document.getElementById('nav-btn-sim');
            const mSimBtn = document.getElementById('m-nav-btn-sim');
            if (currentMode === 'simulator') {{
                simBtn.className = "lec-nav-btn whitespace-nowrap px-3 py-1.5 rounded-[var(--radius-pill)] text-xs font-semibold transition-colors duration-150 bg-accent text-accent-ink border border-accent flex items-center gap-1.5";
                if (mSimBtn) mSimBtn.className = "m-lec-btn whitespace-nowrap px-3 py-1.5 rounded-[var(--radius-pill)] text-xs font-semibold bg-accent text-accent-ink border border-accent";
            }} else {{
                simBtn.className = "lec-nav-btn whitespace-nowrap px-3 py-1.5 rounded-[var(--radius-pill)] text-xs font-medium transition-colors duration-150 text-ink bg-paper-2 hover:border-rule-2 border border-rule flex items-center gap-1.5";
                if (mSimBtn) mSimBtn.className = "m-lec-btn whitespace-nowrap px-3 py-1.5 rounded-[var(--radius-pill)] text-xs font-medium bg-paper-2 text-ink border border-rule";
            }}

            const examsBtn = document.getElementById('nav-btn-exams');
            const mExamsBtn = document.getElementById('m-nav-btn-exams');
            if (currentMode === 'exams') {{
                examsBtn.className = "lec-nav-btn whitespace-nowrap px-3 py-1.5 rounded-[var(--radius-pill)] text-xs font-semibold transition-colors duration-150 bg-accent text-accent-ink border border-accent flex items-center gap-1.5";
                if (mExamsBtn) mExamsBtn.className = "m-lec-btn whitespace-nowrap px-3 py-1.5 rounded-[var(--radius-pill)] text-xs font-semibold bg-accent text-accent-ink border border-accent";
            }} else {{
                examsBtn.className = "lec-nav-btn whitespace-nowrap px-3 py-1.5 rounded-[var(--radius-pill)] text-xs font-medium transition-colors duration-150 text-ink bg-paper-2 hover:border-rule-2 border border-rule flex items-center gap-1.5";
                if (mExamsBtn) mExamsBtn.className = "m-lec-btn whitespace-nowrap px-3 py-1.5 rounded-[var(--radius-pill)] text-xs font-medium bg-paper-2 text-ink border border-rule";
            }}
        }}

        function switchTab(tabId) {{
            currentTab = tabId;
            const hasProblems = !!(LECTURES_DATA[currentLecIndex] && LECTURES_DATA[currentLecIndex].problems_html);
            const tabs = ['summary', 'memory', 'problems', 'mcq'];
            tabs.forEach(t => {{
                const panel = document.getElementById(`panel-${{t}}`);
                const btn = document.getElementById(`tab-btn-${{t}}`);
                if (!panel || !btn) return;
                if (t === tabId) {{
                    panel.classList.remove('hidden');
                    btn.className = "tab-btn whitespace-nowrap px-3.5 py-2 rounded-[var(--radius-chip)] text-xs font-semibold transition-colors duration-150 bg-accent text-accent-ink flex items-center gap-1.5";
                }} else {{
                    panel.classList.add('hidden');
                    btn.className = "tab-btn whitespace-nowrap px-3.5 py-2 rounded-[var(--radius-chip)] text-xs font-medium transition-colors duration-150 text-ink-2 hover:text-ink hover:bg-paper-2 flex items-center gap-1.5";
                }}
                if (t === 'problems' && !hasProblems) {{
                    btn.classList.add('hidden');
                }}
            }});
            updateFloatingHUD();
        }}

        function renderProblems() {{
            const lec = LECTURES_DATA[currentLecIndex];
            const container = document.getElementById('problemsContainer');
            if (!container) return;
            container.innerHTML = lec.problems_html || '';
            renderMath(container);
        }}

        function renderMath(root) {{
            if (typeof renderMathInElement === 'function') {{
                renderMathInElement(root || document.body, {{
                    delimiters: [
                        {{ left: '$$', right: '$$', display: true }},
                        {{ left: '\\\\(', right: '\\\\)', display: false }}
                    ],
                    throwOnError: false,
                    strict: false
                }});
            }}
        }}

        function renderSummary() {{
            const lec = LECTURES_DATA[currentLecIndex];
            const container = document.getElementById('summaryContainer');
            container.innerHTML = lec.summary_html;
            container.querySelectorAll('.concept-fig').forEach(fig => {{
                fig.addEventListener('click', () => {{
                    const img = fig.querySelector('img');
                    const cap = fig.querySelector('figcaption span')?.innerText || img?.alt || '';
                    if (img) openLightbox(img.getAttribute('src'), cap);
                }});
            }});
            renderMath(container);
        }}

        function renderFlashcards() {{
            const lec = LECTURES_DATA[currentLecIndex];
            const container = document.getElementById('flashcardsGrid');
            const drillsContainer = document.getElementById('memoryDrillsContainer');
            container.innerHTML = '';

            let masteredCount = 0;

            lec.memory_aids.forEach((aid, idx) => {{
                const cardKey = `${{currentLecIndex}}_${{idx}}`;
                const isMastered = !!masteredCards[cardKey];
                if (isMastered) masteredCount++;

                const card = document.createElement('div');
                card.className = "perspective-1000 h-60 cursor-pointer select-none group relative";
                card.id = `flashcard-${{cardKey}}`;

                card.innerHTML = `
                    <div class="card-inner relative w-full h-full duration-500 transform-style-3d rounded-[var(--radius-card)] transition-transform border ${{isMastered ? 'border-accent' : 'border-rule'}} group-hover:border-rule-2">
                        <!-- Front -->
                        <div class="absolute inset-0 w-full h-full bg-paper-2 rounded-[var(--radius-card)] p-5 flex flex-col justify-between backface-hidden" onclick="toggleCardFlip(this.parentElement)">
                            <div>
                                <div class="flex items-center justify-between mb-2">
                                    <span class="text-xs text-cool font-medium measured">Card #${{idx + 1}}</span>
                                    <button type="button" onclick="event.stopPropagation(); toggleMasterCard('${{cardKey}}')" class="p-1 rounded-[var(--radius-chip)] hover:bg-paper-3 transition-colors ${{isMastered ? 'text-accent' : 'text-muted hover:text-accent'}}" title="${{isMastered ? 'Unmark Mastered' : 'Mark as Mastered'}}" aria-label="Toggle mastered">
                                        ${{isMastered ? SVG_STAR : SVG_STAR_OUTLINE}}
                                    </button>
                                </div>
                                <h4 class="text-sm font-semibold text-ink group-hover:text-accent transition-colors">${{aid.title}}</h4>
                            </div>
                            <div class="text-xs text-muted flex items-center justify-between">
                                <span>Click to flip</span>
                                ${{SVG_FLIP}}
                            </div>
                        </div>
                        <!-- Back -->
                        <div class="absolute inset-0 w-full h-full bg-paper-3 rounded-[var(--radius-card)] p-4 flex flex-col justify-between rotate-y-180 backface-hidden border border-cool/50 overflow-y-auto" onclick="toggleCardFlip(this.parentElement)">
                            <div>
                                <div class="flex items-center justify-between mb-1.5">
                                    <span class="text-xs text-ok font-semibold">حفظ سريع</span>
                                    <button type="button" onclick="event.stopPropagation(); toggleMasterCard('${{cardKey}}')" class="p-1 rounded-[var(--radius-chip)] hover:bg-paper-2 transition-colors ${{isMastered ? 'text-accent' : 'text-muted hover:text-accent'}}" aria-label="Toggle mastered">
                                        ${{isMastered ? SVG_STAR : SVG_STAR_OUTLINE}}
                                    </button>
                                </div>
                                <p class="ar-block text-xs text-ink-2 leading-relaxed">${{aid.content}}</p>
                            </div>
                            <div class="text-xs text-muted flex items-center justify-end gap-1 mt-2">
                                <span>Click to flip back</span>
                                ${{SVG_FLIP}}
                            </div>
                        </div>
                    </div>
                `;
                container.appendChild(card);
            }});

            if (drillsContainer) {{
                drillsContainer.innerHTML = lec.memory_drills_html || '';
                renderMath(drillsContainer);
            }}

            renderMath(container);
            document.getElementById('flashcardMasteryPill').innerText = `${{masteredCount}} / ${{lec.memory_aids.length}} Mastered`;
            updateTotalMasteredHero();
        }}

        function toggleCardFlip(innerEl) {{
            innerEl.classList.toggle('flipped');
        }}

        function flipAllCards() {{
            document.querySelectorAll('#flashcardsGrid .card-inner').forEach(c => c.classList.toggle('flipped'));
        }}

        function resetAllCards() {{
            document.querySelectorAll('#flashcardsGrid .card-inner').forEach(c => c.classList.remove('flipped'));
        }}

        function toggleMasterCard(cardKey) {{
            if (masteredCards[cardKey]) delete masteredCards[cardKey];
            else masteredCards[cardKey] = true;
            localStorage.setItem(STORAGE_KEY_MASTERED, JSON.stringify(masteredCards));
            renderFlashcards();
        }}

        function updateTotalMasteredHero() {{
            const count = Object.keys(masteredCards).length;
            const el = document.getElementById('heroMasteredCount');
            if (el) el.innerText = `${{count}}/${{TOTAL_FLASHCARDS}}`;
        }}

        function renderLectureMCQs() {{
            const lec = LECTURES_DATA[currentLecIndex];
            const container = document.getElementById('questionsContainer');
            const navGrid = document.getElementById('lecQuestionNavGrid');
            container.innerHTML = '';
            navGrid.innerHTML = '';

            lec.mcqs.forEach((mcq, qIdx) => {{
                const globalKey = `${{currentLecIndex}}_${{qIdx}}`;
                const answeredData = userAnswers[globalKey];

                const qCard = buildQuestionCardHtml({{
                    globalKey: globalKey,
                    displayNum: qIdx + 1,
                    mcq: mcq,
                    answeredData: answeredData,
                    sourceBadge: `Question #${{mcq.id}}`,
                    cardPrefix: `lec_q_${{currentLecIndex}}_${{qIdx}}`
                }});
                container.appendChild(qCard);

                const navBtn = document.createElement('button');
                navBtn.type = 'button';
                navBtn.id = `lec-nav-pill-${{qIdx}}`;
                let pillColor = "bg-paper-2 text-muted hover:text-ink border border-rule";
                if (answeredData) {{
                    pillColor = answeredData.isCorrect ? "bg-ok-soft text-ok border border-ok font-semibold" : "bg-bad-soft text-bad border border-bad font-semibold";
                }}
                navBtn.className = `w-8 h-8 rounded-[var(--radius-chip)] text-xs measured flex items-center justify-center transition-colors ${{pillColor}}`;
                navBtn.innerText = qIdx + 1;
                navBtn.onclick = () => {{
                    document.getElementById(`lec_q_${{currentLecIndex}}_${{qIdx}}`).scrollIntoView({{ behavior: 'smooth', block: 'center' }});
                }};
                navGrid.appendChild(navBtn);
            }});

            updateLectureQuizScoreBadge();
            renderMath(container);
        }}

        function buildQuestionCardHtml(props) {{
            const {{ globalKey, displayNum, mcq, answeredData, sourceBadge, cardPrefix }} = props;
            const card = document.createElement('div');
            card.id = cardPrefix;
            card.className = "p-5 rounded-[var(--radius-card)] bg-paper-2 border border-rule transition-colors duration-200 relative";

            const letters = ['A', 'B', 'C', 'D'];
            let optionsHtml = '';

            letters.forEach((letter, optIdx) => {{
                const optText = mcq.options[optIdx];
                let cardStyle = "border-rule bg-paper-3 text-ink-2 hover:border-rule-2 hover:text-ink";
                let badgeHtml = `<span class="w-6 h-6 rounded-[var(--radius-chip)] bg-paper-2 border border-rule measured text-xs flex items-center justify-center font-semibold text-muted">${{letter}}</span>`;
                let cursorStyle = "cursor-pointer";

                if (answeredData) {{
                    cursorStyle = "cursor-default pointer-events-none locked";
                    if (letter === mcq.ans) {{
                        cardStyle = "border-ok bg-ok-soft text-ink font-medium";
                        badgeHtml = `<span class="w-6 h-6 rounded-[var(--radius-chip)] bg-ok text-accent-ink text-xs flex items-center justify-center font-bold">${{SVG_CHECK}}</span>`;
                    }} else if (answeredData.ans === letter && !answeredData.isCorrect) {{
                        cardStyle = "border-bad bg-bad-soft text-ink";
                        badgeHtml = `<span class="w-6 h-6 rounded-[var(--radius-chip)] bg-bad text-accent-ink text-xs flex items-center justify-center font-bold">${{SVG_CROSS}}</span>`;
                    }} else {{
                        cardStyle = "border-rule bg-paper-3 text-muted opacity-60";
                    }}
                }}

                optionsHtml += `
                    <div onclick="handleInstantAnswer('${{globalKey}}', '${{letter}}', '${{cardPrefix}}')"
                         class="option-card p-3 rounded-[var(--radius-pill)] border ${{cardStyle}} ${{cursorStyle}} flex items-center gap-3 text-xs sm:text-sm select-none">
                        ${{badgeHtml}}
                        <span class="flex-1">${{optText}}</span>
                        ${{answeredData && letter === mcq.ans ? '<span class="text-xs bg-ok text-accent-ink px-2 py-0.5 rounded-[var(--radius-chip)] font-semibold">Correct</span>' : ''}}
                        ${{answeredData && answeredData.ans === letter && !answeredData.isCorrect ? '<span class="text-xs bg-bad text-accent-ink px-2 py-0.5 rounded-[var(--radius-chip)] font-semibold">Your Choice</span>' : ''}}
                    </div>
                `;
            }});

            let explanationHtml = '';
            if (answeredData) {{
                const isCorrect = answeredData.isCorrect;
                explanationHtml = `
                    <div class="mt-4 p-4 rounded-[var(--radius-pill)] ${{isCorrect ? 'bg-ok-soft border border-ok/50' : 'bg-bad-soft border border-bad/50'}} animate-slide-down text-xs sm:text-sm">
                        <div class="flex items-center justify-between gap-2 mb-1.5">
                            <span class="font-semibold ${{isCorrect ? 'text-ok' : 'text-bad'}} flex items-center gap-1.5">
                                ${{isCorrect ? SVG_CHECK : SVG_CROSS}}
                                <span>${{isCorrect ? 'Correct.' : 'Incorrect.'}}</span>
                                <span class="measured">Answer: [${{mcq.ans}}]</span>
                            </span>
                            <button type="button" onclick="retryQuestion('${{globalKey}}', '${{cardPrefix}}')" class="text-xs text-muted hover:text-ink underline">
                                Try Again
                            </button>
                        </div>
                        <p class="ar-block text-ink-2 leading-relaxed">${{mcq.explanation}}</p>
                    </div>
                `;
            }}

            card.innerHTML = `
                <div class="flex items-start justify-between gap-3 mb-3">
                    <div class="flex items-center gap-2">
                        <span class="px-2 py-0.5 rounded-[var(--radius-chip)] bg-paper-3 border border-rule measured text-xs font-semibold text-cool">
                            #${{displayNum}}
                        </span>
                        <span class="text-xs text-muted">${{sourceBadge}}</span>
                    </div>
                    ${{answeredData ? (answeredData.isCorrect ? '<span class="text-xs text-ok font-semibold bg-ok-soft px-2 py-0.5 rounded-[var(--radius-chip)] border border-ok/40">Solved</span>' : '<span class="text-xs text-bad font-semibold bg-bad-soft px-2 py-0.5 rounded-[var(--radius-chip)] border border-bad/40">Missed</span>') : '<span class="text-xs text-muted">Not Answered</span>'}}
                </div>
                <h4 class="text-sm sm:text-base font-medium text-ink mb-3 leading-snug">${{mcq.q}}</h4>
                <div class="grid grid-cols-1 sm:grid-cols-2 gap-2.5">
                    ${{optionsHtml}}
                </div>
                ${{explanationHtml}}
            `;

            return card;
        }}

        function handleInstantAnswer(globalKey, selectedLetter, cardPrefix) {{
            const parts = globalKey.split('_');
            const lecIdx = parseInt(parts[0]);
            const qIdx = parseInt(parts[1]);
            const mcq = LECTURES_DATA[lecIdx].mcqs[qIdx];
            const isCorrect = selectedLetter === mcq.ans;

            userAnswers[globalKey] = {{ ans: selectedLetter, isCorrect: isCorrect, time: Date.now() }};
            localStorage.setItem(STORAGE_KEY_ANSWERS, JSON.stringify(userAnswers));

            if (isCorrect) {{
                currentStreak++;
                if (currentStreak > bestStreak) bestStreak = currentStreak;
            }} else {{
                currentStreak = 0;
            }}

            const oldCard = document.getElementById(cardPrefix);
            if (oldCard) {{
                const displayNum = oldCard.querySelector('span.text-cool')?.innerText?.replace('#', '') || (qIdx + 1);
                const sourceBadge = oldCard.querySelector('span.text-muted')?.innerText || `Question #${{mcq.id}}`;
                const newCard = buildQuestionCardHtml({{
                    globalKey: globalKey,
                    displayNum: displayNum,
                    mcq: mcq,
                    answeredData: userAnswers[globalKey],
                    sourceBadge: sourceBadge,
                    cardPrefix: cardPrefix
                }});
                oldCard.replaceWith(newCard);
                renderMath(newCard);
            }}

            if (currentMode === 'lecture') {{
                const pill = document.getElementById(`lec-nav-pill-${{qIdx}}`);
                if (pill) pill.className = `w-8 h-8 rounded-[var(--radius-chip)] text-xs measured flex items-center justify-center transition-colors ${{isCorrect ? 'bg-ok-soft text-ok border border-ok font-semibold' : 'bg-bad-soft text-bad border border-bad font-semibold'}}`;
                updateLectureQuizScoreBadge();
            }} else if (currentMode === 'simulator') {{
                const simPill = document.getElementById(`sim-matrix-pill-${{globalKey}}`);
                if (simPill) simPill.className = `w-7 h-7 rounded-[var(--radius-chip)] text-xs measured flex items-center justify-center transition-colors ${{isCorrect ? 'bg-ok-soft text-ok border border-ok font-semibold' : 'bg-bad-soft text-bad border border-bad font-semibold'}}`;
                updateSimulatorStats();
            }}

            updateAllStats();
        }}

        function retryQuestion(globalKey, cardPrefix) {{
            delete userAnswers[globalKey];
            localStorage.setItem(STORAGE_KEY_ANSWERS, JSON.stringify(userAnswers));

            const parts = globalKey.split('_');
            const lecIdx = parseInt(parts[0]);
            const qIdx = parseInt(parts[1]);
            const mcq = LECTURES_DATA[lecIdx].mcqs[qIdx];

            const oldCard = document.getElementById(cardPrefix);
            if (oldCard) {{
                const displayNum = oldCard.querySelector('span.text-cool')?.innerText?.replace('#', '') || (qIdx + 1);
                const sourceBadge = oldCard.querySelector('span.text-muted')?.innerText || `Question #${{mcq.id}}`;
                const newCard = buildQuestionCardHtml({{
                    globalKey: globalKey,
                    displayNum: displayNum,
                    mcq: mcq,
                    answeredData: null,
                    sourceBadge: sourceBadge,
                    cardPrefix: cardPrefix
                }});
                oldCard.replaceWith(newCard);
                renderMath(newCard);
            }}

            if (currentMode === 'lecture') {{
                const pill = document.getElementById(`lec-nav-pill-${{qIdx}}`);
                if (pill) pill.className = "w-8 h-8 rounded-[var(--radius-chip)] text-xs measured flex items-center justify-center transition-colors bg-paper-2 text-muted hover:text-ink border border-rule";
                updateLectureQuizScoreBadge();
            }} else if (currentMode === 'simulator') {{
                const simPill = document.getElementById(`sim-matrix-pill-${{globalKey}}`);
                if (simPill) simPill.className = "w-7 h-7 rounded-[var(--radius-chip)] text-xs measured flex items-center justify-center transition-colors bg-paper-2 text-muted hover:text-ink border border-rule";
                updateSimulatorStats();
            }}
            updateAllStats();
        }}

        function resetCurrentLectureQuiz() {{
            if (!confirm(`Reset all answers for Lecture ${{LECTURES_DATA[currentLecIndex].number}}?`)) return;
            const lec = LECTURES_DATA[currentLecIndex];
            lec.mcqs.forEach((_, qIdx) => delete userAnswers[`${{currentLecIndex}}_${{qIdx}}`]);
            localStorage.setItem(STORAGE_KEY_ANSWERS, JSON.stringify(userAnswers));
            renderLectureMCQs();
            updateAllStats();
        }}

        function revealAllLectureExplanations() {{
            const lec = LECTURES_DATA[currentLecIndex];
            lec.mcqs.forEach((mcq, qIdx) => {{
                const k = `${{currentLecIndex}}_${{qIdx}}`;
                if (!userAnswers[k]) userAnswers[k] = {{ ans: mcq.ans, isCorrect: true, time: Date.now() }};
            }});
            localStorage.setItem(STORAGE_KEY_ANSWERS, JSON.stringify(userAnswers));
            renderLectureMCQs();
            updateAllStats();
        }}

        function updateLectureQuizScoreBadge() {{
            const lec = LECTURES_DATA[currentLecIndex];
            const totalQ = lec.mcqs.length;
            let answered = 0;
            let correct = 0;
            lec.mcqs.forEach((_, qIdx) => {{
                const ans = userAnswers[`${{currentLecIndex}}_${{qIdx}}`];
                if (ans) {{
                    answered++;
                    if (ans.isCorrect) correct++;
                }}
            }});
            const pct = totalQ > 0 ? Math.round((correct / totalQ) * 100) : 0;
            const scoreEl = document.getElementById('lecQuizLiveScore');
            if (scoreEl) scoreEl.innerText = `${{correct}} / ${{totalQ}} Correct (${{pct}}%), ${{answered}}/${{totalQ}} Answered`;
        }}

        function renderSimulatorView() {{
            const container = document.getElementById('simQuestionsContainer');
            const matrix = document.getElementById('simMatrixContainer');
            container.innerHTML = '';
            matrix.innerHTML = '';

            let filteredList = simulatorQuestions.filter(item => {{
                const ans = userAnswers[item.globalKey];
                if (simCurrentFilter === 'unanswered' && ans) return false;
                if (simCurrentFilter === 'correct' && (!ans || !ans.isCorrect)) return false;
                if (simCurrentFilter === 'incorrect' && (!ans || ans.isCorrect)) return false;
                if (simCurrentLecFilter !== 'all' && item.lecNumber.toString() !== simCurrentLecFilter) return false;
                return true;
            }});

            filteredList.forEach((item, index) => {{
                const answeredData = userAnswers[item.globalKey];
                const card = buildQuestionCardHtml({{
                    globalKey: item.globalKey,
                    displayNum: index + 1,
                    mcq: item,
                    answeredData: answeredData,
                    sourceBadge: `L${{item.lecNumber}}: ${{item.lecTitle.split(':')[0]}}`,
                    cardPrefix: `sim_card_${{item.globalKey}}`
                }});
                container.appendChild(card);
            }});

            simulatorQuestions.forEach((item, idx) => {{
                const answeredData = userAnswers[item.globalKey];
                let pillColor = "bg-paper-2 text-muted border border-rule";
                if (answeredData) {{
                    pillColor = answeredData.isCorrect ? "bg-ok-soft text-ok border border-ok font-semibold" : "bg-bad-soft text-bad border border-bad font-semibold";
                }}
                const pill = document.createElement('button');
                pill.type = 'button';
                pill.id = `sim-matrix-pill-${{item.globalKey}}`;
                pill.className = `w-7 h-7 rounded-[var(--radius-chip)] text-xs measured flex items-center justify-center transition-colors ${{pillColor}} hover:border-rule-2`;
                pill.innerText = idx + 1;
                pill.title = `Q${{idx + 1}} (L${{item.lecNumber}}): ${{item.q.substring(0, 45)}}…`;
                pill.onclick = () => {{
                    const cardEl = document.getElementById(`sim_card_${{item.globalKey}}`);
                    if (!cardEl) {{
                        simCurrentFilter = 'all';
                        simCurrentLecFilter = 'all';
                        document.getElementById('simLecFilterSelect').value = 'all';
                        renderSimulatorView();
                    }}
                    setTimeout(() => {{
                        document.getElementById(`sim_card_${{item.globalKey}}`)?.scrollIntoView({{ behavior: 'smooth', block: 'center' }});
                    }}, 50);
                }};
                matrix.appendChild(pill);
            }});

            updateSimulatorStats();
            renderMath(container);
        }}

        function reshuffleSimulatorQuestions() {{
            simulatorQuestions = shuffleArray(simulatorQuestions);
            const seedBadge = document.getElementById('simulatorSeedBadge');
            if (seedBadge) seedBadge.innerText = `Reshuffled #${{Math.floor(Math.random() * 9000 + 1000)}}`;
            renderSimulatorView();
        }}

        function resetSimulatorProgress() {{
            if (!confirm(`Are you sure you want to clear your answers across all ${{TOTAL_LEC_MCQS}} questions?`)) return;
            userAnswers = {{}};
            currentStreak = 0;
            localStorage.setItem(STORAGE_KEY_ANSWERS, JSON.stringify(userAnswers));
            renderSimulatorView();
            updateAllStats();
        }}

        function setSimFilter(filterType) {{
            simCurrentFilter = filterType;
            ['all', 'unanswered', 'incorrect', 'correct'].forEach(t => {{
                const btn = document.getElementById(`sim-flt-${{t}}`);
                if (t === filterType) btn.className = "whitespace-nowrap px-3 py-1.5 rounded-[var(--radius-pill)] text-xs font-semibold transition-colors bg-accent text-accent-ink";
                else btn.className = "whitespace-nowrap px-3 py-1.5 rounded-[var(--radius-pill)] text-xs font-medium transition-colors text-ink-2 hover:text-ink bg-paper-3 border border-rule";
            }});
            renderSimulatorView();
        }}

        function setSimLectureFilter(val) {{
            simCurrentLecFilter = val;
            renderSimulatorView();
        }}

        function toggleMatrixExpand() {{
            const mat = document.getElementById('simMatrixContainer');
            const btn = document.getElementById('matrixToggleBtn');
            matrixExpanded = !matrixExpanded;
            if (matrixExpanded) {{
                mat.classList.remove('hidden');
                btn.innerText = "Collapse Matrix";
            }} else {{
                mat.classList.add('hidden');
                btn.innerText = "Expand Matrix";
            }}
        }}

        function updateSimulatorStats() {{
            const total = simulatorQuestions.length || TOTAL_LEC_MCQS;
            let answered = 0;
            let correct = 0;
            let incorrect = 0;

            simulatorQuestions.forEach(q => {{
                const ans = userAnswers[q.globalKey];
                if (ans) {{
                    answered++;
                    if (ans.isCorrect) correct++;
                    else incorrect++;
                }}
            }});

            document.getElementById('simCountAll').innerText = total;
            document.getElementById('simCountUnanswered').innerText = total - answered;
            document.getElementById('simCountIncorrect').innerText = incorrect;
            document.getElementById('simCountCorrect').innerText = correct;
            document.getElementById('simMatrixProgress').innerText = `${{answered}}/${{total}} Answered (${{answered > 0 ? Math.round(correct/answered*100) : 0}}% Acc)`;
        }}

        function renderExamTF() {{
            const container = document.getElementById('examTF2025Container');
            if (!container) return;
            container.innerHTML = '';

            EXAM_TF_2025.forEach((item, idx) => {{
                const answeredData = examTFAnswers[idx];
                const card = document.createElement('div');
                card.className = "p-4 rounded-[var(--radius-pill)] bg-paper-3 border border-rule space-y-3";

                const opts = ['True', 'False'];
                const optsHtml = opts.map(opt => {{
                    let cls = "border-rule bg-paper-2 text-ink-2 hover:border-rule-2 cursor-pointer";
                    if (answeredData) {{
                        cls = "cursor-default pointer-events-none ";
                        if (opt === item.ans) cls += "border-ok bg-ok-soft text-ink font-semibold";
                        else if (answeredData.ans === opt && !answeredData.isCorrect) cls += "border-bad bg-bad-soft text-ink";
                        else cls += "border-rule bg-paper-3 text-muted opacity-60";
                    }}
                    return `<button type="button" onclick="handleExamTFSelect(${{idx}}, '${{opt}}')" class="px-4 py-1.5 rounded-[var(--radius-pill)] border text-xs transition-colors ${{cls}}">${{opt}}</button>`;
                }}).join('');

                let expHtml = '';
                if (answeredData) {{
                    const ok = answeredData.isCorrect;
                    expHtml = `
                        <div class="p-3 rounded-[var(--radius-pill)] ${{ok ? 'bg-ok-soft border border-ok/50' : 'bg-bad-soft border border-bad/50'}} text-xs space-y-1">
                            <div class="flex items-center justify-between">
                                <span class="font-semibold ${{ok ? 'text-ok' : 'text-bad'}} flex items-center gap-1.5">${{ok ? SVG_CHECK : SVG_CROSS}} ${{ok ? 'Correct' : 'Incorrect'}} (Answer: ${{item.ans}})</span>
                                <span class="text-xs text-cool">${{item.lecture_ref}}</span>
                            </div>
                            <p class="ar-block text-ink-2">${{item.explanation}}</p>
                        </div>
                    `;
                }}

                card.innerHTML = `
                    <div class="flex items-start justify-between gap-2">
                        <div class="text-xs sm:text-sm font-medium text-ink">
                            <span class="measured text-cool mr-2">${{item.id}}.</span>${{item.q}}
                        </div>
                        <span class="text-xs text-muted shrink-0">${{item.lecture_ref}}</span>
                    </div>
                    <div class="flex items-center gap-2">${{optsHtml}}</div>
                    ${{expHtml}}
                `;
                container.appendChild(card);
            }});

            const solved = Object.keys(examTFAnswers).length;
            const correct = Object.values(examTFAnswers).filter(a => a.isCorrect).length;
            const badge = document.getElementById('examTF2025ScoreBadge');
            if (badge) badge.innerText = `${{correct}} / ${{EXAM_TF_2025.length}} Correct (${{solved}}/${{EXAM_TF_2025.length}} Solved)`;
            renderMath(container);
        }}

        function handleExamTFSelect(idx, choice) {{
            const item = EXAM_TF_2025[idx];
            examTFAnswers[idx] = {{ ans: choice, isCorrect: choice === item.ans }};
            localStorage.setItem(STORAGE_KEY_EXAM_TF, JSON.stringify(examTFAnswers));
            renderExamTF();
        }}

        function revealAllExamTFSolutions() {{
            EXAM_TF_2025.forEach((item, idx) => {{
                examTFAnswers[idx] = {{ ans: item.ans, isCorrect: true }};
            }});
            localStorage.setItem(STORAGE_KEY_EXAM_TF, JSON.stringify(examTFAnswers));
            renderExamTF();
        }}

        function renderExamMCQs() {{
            const container = document.getElementById('examMCQContainer');
            if (!container) return;
            container.innerHTML = '';

            EXAM_MCQS.forEach((mcq, idx) => {{
                const answeredData = examMCQAnswers[idx];
                const card = document.createElement('div');
                card.id = `exam_mcq_card_${{idx}}`;
                card.className = "p-5 rounded-[var(--radius-card)] bg-paper-3 border border-rule transition-colors duration-200";

                const letters = ['A', 'B', 'C', 'D'];
                let optionsHtml = '';

                letters.forEach((letter, optIdx) => {{
                    const optText = mcq.options[optIdx];
                    let cardStyle = "border-rule bg-paper-2 text-ink-2 hover:border-rule-2 hover:text-ink";
                    let badgeHtml = `<span class="w-6 h-6 rounded-[var(--radius-chip)] bg-paper-3 border border-rule measured text-xs flex items-center justify-center font-semibold text-muted">${{letter}}</span>`;
                    let cursorStyle = "cursor-pointer";

                    if (answeredData) {{
                        cursorStyle = "cursor-default pointer-events-none locked";
                        if (letter === mcq.ans) {{
                            cardStyle = "border-ok bg-ok-soft text-ink font-medium";
                            badgeHtml = `<span class="w-6 h-6 rounded-[var(--radius-chip)] bg-ok text-accent-ink text-xs flex items-center justify-center font-bold">${{SVG_CHECK}}</span>`;
                        }} else if (answeredData.ans === letter && !answeredData.isCorrect) {{
                            cardStyle = "border-bad bg-bad-soft text-ink";
                            badgeHtml = `<span class="w-6 h-6 rounded-[var(--radius-chip)] bg-bad text-accent-ink text-xs flex items-center justify-center font-bold">${{SVG_CROSS}}</span>`;
                        }} else {{
                            cardStyle = "border-rule bg-paper-3 text-muted opacity-60";
                        }}
                    }}

                    optionsHtml += `
                        <div onclick="handleExamMCQSelect(${{idx}}, '${{letter}}')"
                             class="option-card p-3 rounded-[var(--radius-pill)] border ${{cardStyle}} ${{cursorStyle}} flex items-center gap-3 text-xs sm:text-sm select-none">
                            ${{badgeHtml}}
                            <span class="flex-1">${{optText}}</span>
                            ${{answeredData && letter === mcq.ans ? '<span class="text-xs bg-ok text-accent-ink px-2 py-0.5 rounded-[var(--radius-chip)] font-semibold">Correct</span>' : ''}}
                            ${{answeredData && answeredData.ans === letter && !answeredData.isCorrect ? '<span class="text-xs bg-bad text-accent-ink px-2 py-0.5 rounded-[var(--radius-chip)] font-semibold">Your Choice</span>' : ''}}
                        </div>
                    `;
                }});

                let explanationHtml = '';
                if (answeredData) {{
                    const isCorrect = answeredData.isCorrect;
                    explanationHtml = `
                        <div class="mt-4 p-4 rounded-[var(--radius-pill)] ${{isCorrect ? 'bg-ok-soft border border-ok/50' : 'bg-bad-soft border border-bad/50'}} animate-slide-down text-xs sm:text-sm">
                            <div class="flex items-center justify-between gap-2 mb-2">
                                <span class="font-semibold ${{isCorrect ? 'text-ok' : 'text-bad'}} flex items-center gap-1.5">
                                    ${{isCorrect ? SVG_CHECK : SVG_CROSS}}
                                    <span>${{isCorrect ? 'Correct Answer.' : 'Incorrect.'}}</span>
                                    <span class="measured">(Official Answer: [${{mcq.ans}}])</span>
                                </span>
                                <button type="button" onclick="retryExamMCQ(${{idx}})" class="text-xs text-muted hover:text-ink underline">
                                    Try Again
                                </button>
                            </div>
                            <div class="ar-block text-ink-2 leading-relaxed mb-2">${{mcq.explanation}}</div>
                            <div class="text-xs text-cool bg-cool-soft p-2.5 rounded-[var(--radius-chip)] border border-cool/30">
                                <strong>Tested Concept:</strong> ${{mcq.concept}}
                            </div>
                        </div>
                    `;
                }}

                card.innerHTML = `
                    <div class="flex items-start justify-between gap-3 mb-2">
                        <div class="flex items-center gap-2">
                            <span class="px-2 py-0.5 rounded-[var(--radius-chip)] bg-paper-2 border border-rule measured text-xs font-semibold text-accent">
                                2023 Q1 (${{mcq.id}})
                            </span>
                            <span class="text-xs text-muted">${{mcq.concept}}</span>
                        </div>
                        ${{answeredData ? (answeredData.isCorrect ? '<span class="text-xs text-ok font-semibold bg-ok-soft px-2 py-0.5 rounded-[var(--radius-chip)] border border-ok/40">Solved</span>' : '<span class="text-xs text-bad font-semibold bg-bad-soft px-2 py-0.5 rounded-[var(--radius-chip)] border border-bad/40">Missed</span>') : '<span class="text-xs text-muted">Not Answered</span>'}}
                    </div>
                    <h4 class="text-sm sm:text-base font-medium text-ink mb-3 leading-snug">${{mcq.q}}</h4>
                    <div class="grid grid-cols-1 sm:grid-cols-2 gap-2.5">
                        ${{optionsHtml}}
                    </div>
                    ${{explanationHtml}}
                `;

                container.appendChild(card);
            }});

            updateExamMCQScoreBadge();
            renderMath(container);
        }}

        function handleExamMCQSelect(idx, selectedLetter) {{
            const mcq = EXAM_MCQS[idx];
            examMCQAnswers[idx] = {{ ans: selectedLetter, isCorrect: selectedLetter === mcq.ans }};
            localStorage.setItem(STORAGE_KEY_EXAM_MCQ, JSON.stringify(examMCQAnswers));
            renderExamMCQs();
        }}

        function retryExamMCQ(idx) {{
            delete examMCQAnswers[idx];
            localStorage.setItem(STORAGE_KEY_EXAM_MCQ, JSON.stringify(examMCQAnswers));
            renderExamMCQs();
        }}

        function revealAllExamMCQSolutions() {{
            EXAM_MCQS.forEach((mcq, idx) => {{
                examMCQAnswers[idx] = {{ ans: mcq.ans, isCorrect: true }};
            }});
            localStorage.setItem(STORAGE_KEY_EXAM_MCQ, JSON.stringify(examMCQAnswers));
            renderExamMCQs();
        }}

        function updateExamMCQScoreBadge() {{
            let answered = 0;
            let correct = 0;
            EXAM_MCQS.forEach((_, idx) => {{
                const a = examMCQAnswers[idx];
                if (a) {{
                    answered++;
                    if (a.isCorrect) correct++;
                }}
            }});
            const el = document.getElementById('examMCQScoreBadge');
            if (el) el.innerText = `${{correct}} / ${{EXAM_MCQS.length}} Correct (${{answered}}/${{EXAM_MCQS.length}} Solved)`;
        }}

        function updateAllStats() {{
            let answered = 0;
            let correct = 0;

            LECTURES_DATA.forEach((lec, lIdx) => {{
                lec.mcqs.forEach((_, qIdx) => {{
                    const a = userAnswers[`${{lIdx}}_${{qIdx}}`];
                    if (a) {{
                        answered++;
                        if (a.isCorrect) correct++;
                    }}
                }});
            }});

            const accuracy = answered > 0 ? Math.round((correct / answered) * 100) : 0;
            document.getElementById('headerCorrectCount').innerText = correct;
            document.getElementById('headerAccuracyLive').innerText = `${{accuracy}}% Acc`;
            document.getElementById('heroStreakDisplay').innerText = `${{currentStreak}}`;
            updateFloatingHUD();
        }}

        function updateFloatingHUD() {{
            let answered = 0;
            let correct = 0;
            let maxCount = 20;

            if (currentMode === 'lecture') {{
                const lec = LECTURES_DATA[currentLecIndex];
                maxCount = lec.mcqs.length;
                lec.mcqs.forEach((_, qIdx) => {{
                    const a = userAnswers[`${{currentLecIndex}}_${{qIdx}}`];
                    if (a) {{
                        answered++;
                        if (a.isCorrect) correct++;
                    }}
                }});
            }} else if (currentMode === 'simulator') {{
                maxCount = TOTAL_LEC_MCQS;
                LECTURES_DATA.forEach((lec, lIdx) => {{
                    lec.mcqs.forEach((_, qIdx) => {{
                        const a = userAnswers[`${{lIdx}}_${{qIdx}}`];
                        if (a) {{
                            answered++;
                            if (a.isCorrect) correct++;
                        }}
                    }});
                }});
            }} else {{
                maxCount = EXAM_MCQS.length;
                EXAM_MCQS.forEach((_, idx) => {{
                    const a = examMCQAnswers[idx];
                    if (a) {{
                        answered++;
                        if (a.isCorrect) correct++;
                    }}
                }});
            }}

            const acc = answered > 0 ? Math.round((correct / answered) * 100) : 0;
            document.getElementById('hudAnswered').innerText = `${{answered}}/${{maxCount}}`;
            document.getElementById('hudScore').innerText = `${{correct}}`;
            document.getElementById('hudAccuracy').innerText = `(${{acc}}%)`;
            document.getElementById('hudStreak').innerText = `${{currentStreak}} Streak`;

            const flame = document.getElementById('hudStreakFlame');
            flame.className = currentStreak >= 5 ? "text-accent" : "text-muted";
        }}

        function scrollToTop() {{
            window.scrollTo({{ top: 0, behavior: 'smooth' }});
        }}

        function openLightbox(src, caption) {{
            const modal = document.getElementById('imgLightboxModal');
            const img = document.getElementById('lightboxImg');
            const cap = document.getElementById('lightboxCaption');
            if (!modal || !img) return;
            img.src = src;
            cap.innerText = caption || '';
            modal.classList.remove('hidden');
            document.body.style.overflow = 'hidden';
        }}

        function closeLightbox() {{
            const modal = document.getElementById('imgLightboxModal');
            const img = document.getElementById('lightboxImg');
            if (!modal) return;
            modal.classList.add('hidden');
            if (img) img.removeAttribute('src');
            document.body.style.overflow = '';
        }}

        window.addEventListener('keydown', (e) => {{
            if (e.key === 'Escape') closeLightbox();
        }});

        function handleSearch(term) {{
            term = term.toLowerCase().trim();
            if (!term) return;

            const examKeywords = [
                'rainbow', '62^8', 'sha-256', 'sha-512', 'petabyte', 'cascade', 'restrict',
                'blp', 'bell-lapadula', 'diffie', 'hellman', 'rsa', 'chosen ciphertext',
                'kerberos', 'promiscuous', 'honeypot', 'inferential', 'ingres', 'egress',
                '2025', '2023', 'hr role', 'works_on', 'mgr_ssn'
            ];
            for (const kw of examKeywords) {{
                if (term.includes(kw)) {{
                    switchToExams();
                    return;
                }}
            }}

            for (let i = 0; i < LECTURES_DATA.length; i++) {{
                const lec = LECTURES_DATA[i];
                const content = (lec.title + " " + lec.summary_html + " " + (lec.memory_drills_html || "")).toLowerCase();
                if (content.includes(term)) {{
                    if (currentMode !== 'lecture' || currentLecIndex !== i) {{
                        switchLecture(i);
                    }}
                    break;
                }}
            }}
        }}

        window.addEventListener('keydown', (e) => {{
            if ((e.ctrlKey && e.key === 'k') || (e.key === '/' && document.activeElement.tagName !== 'INPUT')) {{
                e.preventDefault();
                document.getElementById('globalSearch')?.focus();
            }}
        }});

        window.addEventListener('DOMContentLoaded', () => {{
            initSimulatorData();
            switchLecture(0);
            updateTotalMasteredHero();
            updateAllStats();
            renderMath(document.body);
        }});
    </script>
</body>
</html>
"""

    output_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "index.html")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(html_content)
    print(f"Successfully built {output_path} with {len(LECTURES)} lectures, {total_lec_mcqs} simulator MCQs, and solved 2025+2023 Final Exams!")


if __name__ == "__main__":
    generate_html()
