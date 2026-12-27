# -*- coding: utf-8 -*-
"""
Builds the complete single-page CyberTutor portal in D:\\Tech\\Summariez\\Cyber\\index.html
Features:
- All 10 Lectures (L1 - L10) with Arabic explanations + preserved English terminology
- Per-lecture Memorization Toolkit: 3D recall flashcards + Mnemonics & 3-Min Active Recall Drills
- Per-lecture Exam Hotspots mapped from the 2023 & 2025 Official Final Exams
- Instant feedback on every English MCQ with Arabic+English mixed explanations
- Dedicated "All-Lectures Simulator (200 Qs Shuffled)" with reshuffle & filters
- Dedicated "Solved Final Exams" tab covering Final 11/01/2025, Final 23/01/2023, and BLP Bonus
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
        f'''                    <button onclick="switchLecture({i})" id="nav-btn-{i}" class="lec-nav-btn whitespace-nowrap px-2.5 py-1.5 rounded-lg text-[11px] font-mono font-medium transition-all duration-200 text-slate-400 hover:text-slate-200 hover:bg-slate-800/60 border border-transparent">
                        L{lec["number"]}: {lec["short_label"]}
                    </button>'''
        for i, lec in enumerate(LECTURES)
    )

    nav_buttons_mobile = "\n".join(
        f'''                <button onclick="switchLecture({i})" id="m-nav-btn-{i}" class="m-lec-btn whitespace-nowrap px-3 py-1 rounded-md text-xs font-mono text-slate-400 hover:bg-slate-800">L{lec["number"]}: {lec["short_label"]}</button>'''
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
    <title>CyberTutor — Cybersecurity Exam Coach &amp; Memory Portal (10 Lectures + Solved Finals)</title>
    <!-- Tailwind CSS CDN -->
    <script src="https://cdn.tailwindcss.com"></script>
    <script>
        tailwind.config = {{
            darkMode: 'class',
            theme: {{
                extend: {{
                    colors: {{
                        cyber: {{
                            950: '#050811',
                            900: '#090f1f',
                            850: '#0d152b',
                            800: '#121d3a',
                            750: '#182548',
                            700: '#1e2e58',
                            cyan: '#00f0ff',
                            rose: '#ff3366',
                            emerald: '#00ffaa',
                            amber: '#ffb703',
                            indigo: '#818cf8',
                            purple: '#a855f7'
                        }}
                    }},
                    fontFamily: {{
                        mono: ['"JetBrains Mono"', 'ui-monospace', 'monospace'],
                        sans: ['"Inter"', '"Cairo"', 'system-ui', 'sans-serif'],
                        arabic: ['"Cairo"', '"Inter"', 'system-ui', 'sans-serif']
                    }},
                    animation: {{
                        'pulse-glow': 'pulseGlow 2s cubic-bezier(0.4, 0, 0.6, 1) infinite',
                        'slide-down': 'slideDown 0.25s ease-out forwards',
                        'pop-in': 'popIn 0.2s cubic-bezier(0.175, 0.885, 0.32, 1.275) forwards',
                    }},
                    keyframes: {{
                        pulseGlow: {{
                            '0%, 100%': {{ opacity: '1', filter: 'drop-shadow(0 0 12px rgba(0,240,255,0.4))' }},
                            '50%': {{ opacity: '.7', filter: 'drop-shadow(0 0 4px rgba(0,240,255,0.15))' }},
                        }},
                        slideDown: {{
                            '0%': {{ opacity: '0', transform: 'translateY(-8px)' }},
                            '100%': {{ opacity: '1', transform: 'translateY(0)' }},
                        }},
                        popIn: {{
                            '0%': {{ opacity: '0', transform: 'scale(0.96)' }},
                            '100%': {{ opacity: '1', transform: 'scale(1)' }},
                        }}
                    }}
                }}
            }}
        }}
    </script>
    <!-- Google Fonts -->
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Cairo:wght@400;500;600;700;800&family=Inter:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;500;600;700&display=swap" rel="stylesheet">
    <style>
        :root {{
            color-scheme: dark;
        }}
        body {{
            font-family: 'Inter', 'Cairo', sans-serif;
            background-color: #050811;
            color: #e2e8f0;
            overflow-x: hidden;
        }}
        .font-mono {{
            font-family: 'JetBrains Mono', monospace;
        }}
        .ar-block {{
            font-family: 'Cairo', 'Inter', sans-serif;
            direction: rtl;
            text-align: right;
            line-height: 1.8;
        }}
        .en-inline {{
            direction: ltr;
            unicode-bidi: isolate;
            display: inline-block;
            font-family: 'JetBrains Mono', 'Inter', sans-serif;
        }}
        /* Perspective for 3D flip card */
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
        /* Cyber glow & border utilities */
        .glow-cyan {{
            box-shadow: 0 0 25px -4px rgba(0, 240, 255, 0.28);
        }}
        .glow-purple {{
            box-shadow: 0 0 25px -4px rgba(168, 85, 247, 0.3);
        }}
        .glow-emerald {{
            box-shadow: 0 0 20px -3px rgba(0, 255, 170, 0.25);
        }}
        .glow-border-cyan {{
            border-color: rgba(0, 240, 255, 0.45);
            box-shadow: 0 0 15px -3px rgba(0, 240, 255, 0.2);
        }}
        /* Custom scrollbar */
        ::-webkit-scrollbar {{
            width: 7px;
            height: 7px;
        }}
        ::-webkit-scrollbar-track {{
            background: #090f1f;
        }}
        ::-webkit-scrollbar-thumb {{
            background: #1e293b;
            border-radius: 4px;
        }}
        ::-webkit-scrollbar-thumb:hover {{
            background: #0ea5e9;
        }}
        .scrollbar-none::-webkit-scrollbar {{
            display: none;
        }}
        .option-card {{
            transition: all 0.2s cubic-bezier(0.4, 0, 0.2, 1);
        }}
        .option-card:hover:not(.locked) {{
            transform: translateY(-1px);
        }}
        .concept-fig {{
            background: rgba(15, 23, 42, 0.85);
            border: 1px solid rgba(51, 65, 85, 0.8);
            border-radius: 0.75rem;
            padding: 0.5rem;
            cursor: zoom-in;
            transition: transform 0.2s ease, border-color 0.2s ease, box-shadow 0.2s ease;
        }}
        .concept-fig:hover {{
            transform: translateY(-2px);
            border-color: rgba(0, 240, 255, 0.55);
            box-shadow: 0 8px 20px -6px rgba(0, 240, 255, 0.25);
        }}
        .concept-fig img {{
            background: #ffffff;
            border-radius: 0.5rem;
            width: 100%;
            max-height: 220px;
            object-fit: contain;
            display: block;
        }}
        .concept-fig figcaption {{
            margin-top: 0.4rem;
            font-size: 11px;
            color: #94a3b8;
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 0.5rem;
        }}
        #floatingHUD {{
            transition: transform 0.3s cubic-bezier(0.16, 1, 0.3, 1), opacity 0.3s ease;
        }}
        @media print {{
            header, #floatingHUD, .lec-nav-btn, .tab-btn, button {{
                display: none !important;
            }}
            body {{
                background: white !important;
                color: black !important;
            }}
            .tab-panel {{
                display: block !important;
            }}
        }}
    </style>
</head>
<body class="bg-[#050811] text-slate-200 min-h-screen flex flex-col antialiased selection:bg-cyan-500/30 selection:text-cyan-200">

    <!-- Top Sticky Header -->
    <header class="sticky top-0 z-50 bg-[#050811]/95 backdrop-blur-xl border-b border-slate-800/80 shadow-lg shadow-black/40">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <div class="flex items-center justify-between h-16 gap-3">
                <!-- Brand / Logo -->
                <div class="flex items-center gap-3 cursor-pointer shrink-0" onclick="switchLecture(0)">
                    <div class="w-10 h-10 rounded-xl bg-gradient-to-br from-cyan-400 via-blue-600 to-indigo-600 flex items-center justify-center font-bold text-white shadow-lg shadow-cyan-500/25 font-mono text-lg border border-cyan-300/40 transform hover:scale-105 transition-transform">
                        🛡️
                    </div>
                    <div>
                        <div class="flex items-center gap-2">
                            <span class="font-extrabold text-lg tracking-tight text-white font-mono">Cyber<span class="text-cyan-400">Tutor</span></span>
                            <span class="text-[10px] uppercase font-mono px-1.5 py-0.5 rounded bg-cyan-950/90 border border-cyan-500/50 text-cyan-300">10 Lecs</span>
                        </div>
                        <p class="text-[11px] text-slate-400 hidden sm:block">INF423 · Ain Shams University</p>
                    </div>
                </div>

                <!-- Special Mode Tabs + Search + Live Score -->
                <div class="flex items-center gap-2 sm:gap-3 overflow-x-auto scrollbar-none">
                    <button onclick="switchToSimulator()" id="nav-btn-sim" class="lec-nav-btn whitespace-nowrap px-3 py-1.5 rounded-lg text-xs font-mono font-semibold transition-all duration-200 text-purple-300 hover:text-white bg-purple-950/40 hover:bg-purple-900/60 border border-purple-500/40 flex items-center gap-1.5">
                        <span>🎲</span>
                        <span>{total_lec_mcqs}Q Simulator</span>
                    </button>

                    <button onclick="switchToExams()" id="nav-btn-exams" class="lec-nav-btn whitespace-nowrap px-3 py-1.5 rounded-lg text-xs font-mono font-semibold transition-all duration-200 text-emerald-300 hover:text-white bg-emerald-950/40 hover:bg-emerald-900/60 border border-emerald-500/40 flex items-center gap-1.5">
                        <span>📝</span>
                        <span>Solved Finals (2025 &amp; 2023)</span>
                    </button>

                    <div class="relative hidden lg:block w-48 xl:w-56">
                        <input type="text" id="globalSearch" placeholder="Search (BLP, Evil Twin, RSA)..."
                            class="w-full bg-slate-900/90 border border-slate-700/80 rounded-lg pl-3 pr-8 py-1.5 text-xs text-slate-200 placeholder-slate-500 focus:outline-none focus:border-cyan-500 focus:ring-1 focus:ring-cyan-500/50 font-mono"
                            oninput="handleSearch(this.value)">
                        <span class="absolute right-2.5 top-2 text-slate-500 text-xs">🔍</span>
                    </div>

                    <!-- Live Overall Answered Counter -->
                    <div id="headerOverallStats" class="px-3 py-1 bg-slate-900/90 rounded-lg border border-slate-800 text-[11px] font-mono hidden sm:flex items-center gap-2 cursor-pointer shrink-0" onclick="switchToSimulator()" title="Click to view full exam simulator">
                        <span class="flex items-center gap-1 text-emerald-400 font-bold" id="headerScoreLive">
                            <span>⚡</span> <span id="headerCorrectCount">0</span>/{total_lec_mcqs}
                        </span>
                        <span class="text-slate-500">|</span>
                        <span class="text-cyan-400 font-medium" id="headerAccuracyLive">0% Acc</span>
                    </div>
                </div>
            </div>

            <!-- Desktop 10-Lecture Strip -->
            <nav class="hidden md:flex items-center gap-1 py-2 border-t border-slate-800/70 overflow-x-auto scrollbar-none" id="lectureNav">
{nav_buttons_desktop}
            </nav>

            <!-- Mobile lecture scroll bar -->
            <div class="flex md:hidden overflow-x-auto py-2 gap-1.5 border-t border-slate-800/60 -mx-4 px-4 scrollbar-none" id="mobileLectureNav">
{nav_buttons_mobile}
                <button onclick="switchToSimulator()" id="m-nav-btn-sim" class="m-lec-btn whitespace-nowrap px-3 py-1 rounded-md text-xs font-mono bg-purple-950/60 text-purple-300 border border-purple-500/40 font-semibold">🎲 {total_lec_mcqs}Q Exam</button>
                <button onclick="switchToExams()" id="m-nav-btn-exams" class="m-lec-btn whitespace-nowrap px-3 py-1 rounded-md text-xs font-mono bg-emerald-950/60 text-emerald-300 border border-emerald-500/40 font-semibold">📝 Solved Finals</button>
            </div>
        </div>
    </header>

    <!-- Hero / Course Banner -->
    <div class="relative bg-gradient-to-b from-[#090f1f] via-[#070c1a] to-[#050811] border-b border-slate-800/80 py-6 px-4 sm:px-6 lg:px-8 overflow-hidden">
        <div class="absolute -right-20 -top-20 w-80 h-80 bg-cyan-500/10 rounded-full blur-3xl pointer-events-none"></div>
        <div class="absolute -left-20 -bottom-20 w-80 h-80 bg-purple-500/10 rounded-full blur-3xl pointer-events-none"></div>

        <div class="max-w-7xl mx-auto relative z-10">
            <div class="flex flex-col lg:flex-row lg:items-center justify-between gap-6">
                <div>
                    <div class="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-cyan-950/70 border border-cyan-500/40 text-cyan-300 text-xs font-mono mb-2">
                        <span class="w-2 h-2 rounded-full bg-cyan-400 animate-ping"></span>
                        <span>🎓 Ain Shams University · FCIS · INF423 Cyber Security</span>
                    </div>
                    <h1 class="text-2xl sm:text-3xl lg:text-4xl font-extrabold tracking-tight text-white mb-2">
                        Cybersecurity <span class="text-transparent bg-clip-text bg-gradient-to-r from-cyan-400 via-sky-300 to-indigo-400">Complete 10-Lecture Coach</span>
                    </h1>
                    <p class="ar-block text-slate-300 text-xs sm:text-sm max-w-3xl">
                        شرح مبسط بالعربي لكل المفاهيم مع الحفاظ على المصطلحات الإنجليزية (<span class="en-inline text-cyan-300">English Terminology</span>) كما هي، + طرق حفظ سريعة وخطوات عملية في كل محاضرة + حل كامل ومبسط لامتحاني <span class="en-inline text-emerald-300 font-bold">Final 2025 &amp; Final 2023</span> وتحديد أهم نقاط الامتحان في كل محاضرة.
                    </p>
                </div>

                <!-- Quick Exam Metrics Cards -->
                <div class="grid grid-cols-4 gap-2 text-center shrink-0">
                    <div class="p-2.5 sm:p-3 bg-slate-900/80 border border-slate-800 rounded-xl hover:border-cyan-500/40 transition-colors">
                        <div class="text-lg sm:text-xl font-bold font-mono text-cyan-400">{len(LECTURES)}</div>
                        <div class="text-[9px] sm:text-[10px] text-slate-400 uppercase tracking-wider mt-0.5">Lectures</div>
                    </div>
                    <div class="p-2.5 sm:p-3 bg-slate-900/80 border border-slate-800 rounded-xl hover:border-emerald-500/40 transition-colors">
                        <div class="text-lg sm:text-xl font-bold font-mono text-emerald-400">{total_mcqs}</div>
                        <div class="text-[9px] sm:text-[10px] text-slate-400 uppercase tracking-wider mt-0.5">Total MCQs</div>
                    </div>
                    <div class="p-2.5 sm:p-3 bg-slate-900/80 border border-slate-800 rounded-xl hover:border-purple-500/40 transition-colors">
                        <div class="text-lg sm:text-xl font-bold font-mono text-purple-400" id="heroStreakDisplay">🔥 0</div>
                        <div class="text-[9px] sm:text-[10px] text-slate-400 uppercase tracking-wider mt-0.5">Best Streak</div>
                    </div>
                    <div class="p-2.5 sm:p-3 bg-slate-900/80 border border-slate-800 rounded-xl hover:border-amber-500/40 transition-colors">
                        <div class="text-lg sm:text-xl font-bold font-mono text-amber-400" id="heroMasteredCount">0/{total_cards}</div>
                        <div class="text-[9px] sm:text-[10px] text-slate-400 uppercase tracking-wider mt-0.5">Mastered</div>
                    </div>
                </div>
            </div>
        </div>
    </div>

    <!-- Main Container -->
    <main class="flex-1 max-w-7xl w-full mx-auto px-4 sm:px-6 lg:px-8 py-7 pb-24">

        <!-- ========================================== -->
        <!-- VIEW 1: INDIVIDUAL LECTURE MODE (L1 - L10) -->
        <!-- ========================================== -->
        <div id="view-lecture" class="space-y-6">

            <!-- Current Lecture Header Card -->
            <div class="p-5 sm:p-6 rounded-2xl bg-gradient-to-r from-slate-900 via-slate-900/90 to-[#0d162d] border border-slate-800 glow-border-cyan relative overflow-hidden">
                <div class="absolute right-0 top-0 bottom-0 w-1/3 bg-gradient-to-l from-cyan-500/10 to-transparent pointer-events-none"></div>

                <div class="flex flex-col md:flex-row md:items-center justify-between gap-5 relative z-10">
                    <div>
                        <span id="currentLecBadge" class="inline-block px-3 py-1 rounded-md bg-cyan-950/80 border border-cyan-500/50 text-cyan-300 font-mono text-xs font-semibold mb-2">
                            L1: Foundations
                        </span>
                        <h2 id="currentLecTitle" class="text-2xl sm:text-3xl font-extrabold text-white tracking-tight">
                            Lecture 1: Introduction to Cybersecurity
                        </h2>
                        <p id="currentLecMeta" class="text-xs text-slate-400 font-mono mt-1">
                            Instructor: Dr. Alshaimaa Abo-alian · Ain Shams University
                        </p>
                    </div>

                    <!-- Lecture Content Switcher Tabs (Summary / Memory / Quiz) -->
                    <div class="flex items-center gap-1.5 p-1.5 bg-slate-950/80 border border-slate-800 rounded-xl shrink-0 self-start md:self-auto">
                        <button onclick="switchTab('summary')" id="tab-btn-summary" class="tab-btn px-4 py-2 rounded-lg text-xs font-semibold transition-all duration-200 bg-cyan-500 text-slate-950 shadow-md">
                            📖 الشرح والملخص
                        </button>
                        <button onclick="switchTab('memory')" id="tab-btn-memory" class="tab-btn px-4 py-2 rounded-lg text-xs font-semibold transition-all duration-200 text-slate-300 hover:text-white hover:bg-slate-800">
                            🧠 طرق الحفظ
                        </button>
                        <button onclick="switchTab('mcq')" id="tab-btn-mcq" class="tab-btn px-4 py-2 rounded-lg text-xs font-semibold transition-all duration-200 text-slate-300 hover:text-white hover:bg-slate-800 flex items-center gap-1.5">
                            <span>🎯 Quiz</span>
                            <span id="tabQuizPill" class="px-1.5 py-0.2 bg-cyan-950 text-cyan-300 border border-cyan-600/40 rounded text-[10px] font-mono">20 Qs</span>
                        </button>
                    </div>
                </div>
            </div>

            <!-- TAB 1: SIMPLIFIED ARABIC+ENGLISH SUMMARY & EXAM HOTSPOTS -->
            <section id="panel-summary" class="tab-panel">
                <div id="summaryContainer"></div>
            </section>

            <!-- TAB 2: MEMORY & MEMORIZATION AIDS -->
            <section id="panel-memory" class="tab-panel hidden space-y-6">
                <!-- Flashcard Controls Toolbar -->
                <div class="p-4 sm:p-5 rounded-2xl bg-slate-900/90 border border-slate-800 flex flex-col sm:flex-row sm:items-center justify-between gap-4">
                    <div>
                        <div class="flex items-center gap-2">
                            <h3 class="text-lg font-bold text-cyan-400 flex items-center gap-2">
                                <span>⚡</span> High-Speed Recall Flashcards
                            </h3>
                            <span id="flashcardMasteryPill" class="px-2.5 py-0.5 rounded-full text-xs font-mono font-bold bg-amber-950/80 text-amber-300 border border-amber-500/40">
                                0 Mastered
                            </span>
                        </div>
                        <p class="ar-block text-xs text-slate-400 mt-0.5">اضغط على أي كارت علشان تقلبه وتفتكر المفهوم، واضغط ⭐ عشان تعلمه كـ <span class="en-inline text-amber-300">Mastered</span>.</p>
                    </div>
                    <div class="flex items-center gap-2 shrink-0">
                        <button onclick="flipAllCards()" class="px-3.5 py-1.5 rounded-lg bg-slate-800 hover:bg-slate-700 text-xs font-mono text-cyan-300 border border-slate-700 transition-colors">
                            🔄 Flip All
                        </button>
                        <button onclick="resetAllCards()" class="px-3.5 py-1.5 rounded-lg bg-slate-800 hover:bg-slate-700 text-xs font-mono text-slate-300 border border-slate-700 transition-colors">
                            ↩️ Reset Flips
                        </button>
                    </div>
                </div>

                <!-- Flashcards Grid -->
                <div id="flashcardsGrid" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4"></div>

                <!-- Memorization Hacks, Mnemonics & Active Recall Drills -->
                <div id="memoryDrillsContainer"></div>
            </section>

            <!-- TAB 3: MULTIPLE CHOICE QUESTIONS (ENGLISH MCQS WITH ARABIC+ENGLISH EXPLANATIONS) -->
            <section id="panel-mcq" class="tab-panel hidden space-y-6">
                <div class="p-5 rounded-2xl bg-slate-900/90 border border-slate-800 flex flex-col md:flex-row md:items-center justify-between gap-4">
                    <div>
                        <div class="flex items-center gap-3">
                            <h3 class="text-xl font-bold text-white flex items-center gap-2">
                                <span class="text-cyan-400">20 High-Yield English MCQs</span>
                            </h3>
                            <span id="lecQuizLiveScore" class="px-3 py-1 rounded-full text-xs font-mono font-bold bg-emerald-950/80 text-emerald-300 border border-emerald-500/40">
                                0 / 20 Correct (0%)
                            </span>
                        </div>
                        <p class="text-xs text-slate-400 mt-1">
                            <span class="text-emerald-400 font-semibold">⚡ Instant Feedback:</span> Questions &amp; options in English (exam format) with concise Arabic+English explanations.
                        </p>
                    </div>
                    <div class="flex items-center gap-2">
                        <button onclick="resetCurrentLectureQuiz()" class="px-4 py-2 rounded-xl bg-slate-800 hover:bg-slate-700 font-semibold text-slate-300 text-xs font-mono border border-slate-700 transition-colors flex items-center gap-1.5">
                            <span>🔄 Reset Quiz</span>
                        </button>
                        <button onclick="revealAllLectureExplanations()" class="px-4 py-2 rounded-xl bg-slate-800/80 hover:bg-slate-700 font-semibold text-cyan-300 text-xs font-mono border border-cyan-500/30 transition-colors flex items-center gap-1.5">
                            <span>👀 Reveal All Explanations</span>
                        </button>
                    </div>
                </div>

                <!-- Quick Jump Question Navigator Pills (1 to 20) -->
                <div class="p-4 rounded-xl bg-slate-950/80 border border-slate-800">
                    <div class="flex items-center justify-between mb-2.5">
                        <span class="text-xs font-mono text-slate-400 uppercase tracking-wider font-semibold">Quick Jump Navigator (20 Questions):</span>
                        <div class="flex items-center gap-3 text-[11px] font-mono">
                            <span class="flex items-center gap-1"><span class="w-2.5 h-2.5 rounded-full bg-emerald-400 inline-block"></span> Correct</span>
                            <span class="flex items-center gap-1"><span class="w-2.5 h-2.5 rounded-full bg-rose-500 inline-block"></span> Incorrect</span>
                            <span class="flex items-center gap-1"><span class="w-2.5 h-2.5 rounded-full bg-slate-700 inline-block"></span> Unanswered</span>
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
            <div class="p-6 rounded-2xl bg-gradient-to-r from-purple-950/60 via-slate-900 to-indigo-950/50 border border-purple-500/40 glow-purple relative overflow-hidden">
                <div class="absolute right-0 top-0 bottom-0 w-1/3 bg-gradient-to-l from-purple-500/10 to-transparent pointer-events-none"></div>

                <div class="flex flex-col lg:flex-row lg:items-center justify-between gap-5 relative z-10">
                    <div>
                        <div class="inline-flex items-center gap-2 px-3 py-1 rounded-md bg-purple-950/90 border border-purple-500/50 text-purple-300 font-mono text-xs font-semibold mb-2">
                            <span>🎲 All {len(LECTURES)} Lectures Aggregated</span>
                            <span>•</span>
                            <span id="simulatorSeedBadge">Randomized Exam Order</span>
                        </div>
                        <h2 class="text-2xl sm:text-3xl font-extrabold text-white tracking-tight flex items-center gap-3">
                            <span>All-Lectures Grand Exam Simulator ({total_lec_mcqs} Qs)</span>
                        </h2>
                        <p class="text-xs sm:text-sm text-slate-300 font-mono mt-1 max-w-2xl">
                            {total_lec_mcqs} high-yield English MCQs across Lectures 1 through 10 with instant feedback, lecture source badges, and concise Arabic+English justifications.
                        </p>
                    </div>

                    <div class="flex items-center gap-2.5 shrink-0 self-start lg:self-auto">
                        <button onclick="reshuffleSimulatorQuestions()" class="px-4 py-2.5 rounded-xl bg-gradient-to-r from-purple-600 to-indigo-600 hover:from-purple-500 hover:to-indigo-500 text-white font-bold text-xs font-mono shadow-lg shadow-purple-600/25 transition-all flex items-center gap-2">
                            <span>🔀 Reshuffle Order</span>
                        </button>
                        <button onclick="resetSimulatorProgress()" class="px-4 py-2.5 rounded-xl bg-slate-800 hover:bg-slate-700 text-slate-300 font-semibold text-xs font-mono border border-slate-700 transition-colors flex items-center gap-1.5">
                            <span>🔄 Reset All</span>
                        </button>
                    </div>
                </div>
            </div>

            <!-- Simulator Filter & Stats Toolbar -->
            <div class="p-4 sm:p-5 rounded-2xl bg-slate-900/90 border border-slate-800 flex flex-col md:flex-row md:items-center justify-between gap-4">
                <div class="flex flex-wrap items-center gap-1.5" id="simFilterChips">
                    <button onclick="setSimFilter('all')" id="sim-flt-all" class="px-3 py-1.5 rounded-lg text-xs font-mono font-medium transition-all bg-cyan-500 text-slate-950 font-bold">
                        All (<span id="simCountAll">{total_lec_mcqs}</span>)
                    </button>
                    <button onclick="setSimFilter('unanswered')" id="sim-flt-unanswered" class="px-3 py-1.5 rounded-lg text-xs font-mono font-medium transition-all text-slate-400 hover:bg-slate-800 border border-slate-800">
                        Unanswered (<span id="simCountUnanswered">{total_lec_mcqs}</span>)
                    </button>
                    <button onclick="setSimFilter('incorrect')" id="sim-flt-incorrect" class="px-3 py-1.5 rounded-lg text-xs font-mono font-medium transition-all text-rose-400 hover:bg-slate-800 border border-slate-800">
                        Missed / Review (<span id="simCountIncorrect">0</span>)
                    </button>
                    <button onclick="setSimFilter('correct')" id="sim-flt-correct" class="px-3 py-1.5 rounded-lg text-xs font-mono font-medium transition-all text-emerald-400 hover:bg-slate-800 border border-slate-800">
                        Correct (<span id="simCountCorrect">0</span>)
                    </button>
                </div>

                <div class="flex items-center gap-2">
                    <span class="text-xs font-mono text-slate-400">Source:</span>
                    <select id="simLecFilterSelect" onchange="setSimLectureFilter(this.value)" class="bg-slate-950 border border-slate-700 rounded-lg px-3 py-1.5 text-xs font-mono text-slate-200 focus:outline-none focus:border-cyan-500">
                        <option value="all">All Lectures (1 - 10)</option>
{sim_lecture_options}
                    </select>
                </div>
            </div>

            <!-- Simulator Jump Matrix -->
            <div class="p-4 rounded-xl bg-slate-950/80 border border-slate-800">
                <div class="flex items-center justify-between mb-3">
                    <div class="flex items-center gap-2">
                        <span class="text-xs font-mono text-slate-300 font-semibold uppercase tracking-wider">Exam Matrix ({total_lec_mcqs} Questions):</span>
                        <span id="simMatrixProgress" class="text-xs font-mono text-cyan-400">0 answered</span>
                    </div>
                    <button onclick="toggleMatrixExpand()" id="matrixToggleBtn" class="text-xs font-mono text-slate-400 hover:text-cyan-300">
                        ▲ Collapse Matrix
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
            <div class="p-6 sm:p-7 rounded-2xl bg-gradient-to-r from-emerald-950/70 via-slate-900 to-cyan-950/60 border border-emerald-500/40 glow-emerald relative overflow-hidden">
                <div class="absolute right-0 top-0 bottom-0 w-1/3 bg-gradient-to-l from-emerald-500/10 to-transparent pointer-events-none"></div>

                <div class="flex flex-col lg:flex-row lg:items-center justify-between gap-5 relative z-10">
                    <div>
                        <div class="inline-flex items-center gap-2 px-3 py-1 rounded-md bg-emerald-950/90 border border-emerald-500/50 text-emerald-300 font-mono text-xs font-semibold mb-2.5">
                            <span>🎓 Ain Shams University · FCIS · Official Final Exams</span>
                        </div>
                        <h2 class="text-2xl sm:text-3xl font-extrabold text-white tracking-tight">
                            Solved Final Exams (11/01/2025 &amp; 23/01/2023)
                        </h2>
                        <p class="ar-block text-xs sm:text-sm text-slate-300 mt-1.5 max-w-3xl">
                            حلول نموذجية مختصرة ومباشرة لكل سؤال في امتحاني الفاينال (<span class="en-inline text-cyan-300">Final 2025</span> و <span class="en-inline text-amber-300">Final 2023</span>) مع شرح واضح بالعربي للمفاهيم والخطوات الرياضية و<span class="en-inline text-emerald-300">SQL DCL</span>، بالإضافة لمسألة <span class="en-inline text-purple-300">Bell-LaPadula</span>.
                        </p>
                    </div>

                    <div class="grid grid-cols-3 gap-2.5 text-center shrink-0">
                        <div class="p-3 bg-slate-900/90 border border-slate-800 rounded-xl">
                            <div class="text-xl font-bold font-mono text-emerald-400">2</div>
                            <div class="text-[10px] text-slate-400 uppercase tracking-wider mt-0.5">Full Finals</div>
                        </div>
                        <div class="p-3 bg-slate-900/90 border border-slate-800 rounded-xl">
                            <div class="text-xl font-bold font-mono text-cyan-400">20</div>
                            <div class="text-[10px] text-slate-400 uppercase tracking-wider mt-0.5">T/F + MCQs</div>
                        </div>
                        <div class="p-3 bg-slate-900/90 border border-slate-800 rounded-xl">
                            <div class="text-xl font-bold font-mono text-amber-400">7</div>
                            <div class="text-[10px] text-slate-400 uppercase tracking-wider mt-0.5">Written Qs</div>
                        </div>
                    </div>
                </div>
            </div>

            <!-- Quick Jump Anchor Pills -->
            <div class="sticky top-24 z-30 bg-[#050811]/95 backdrop-blur-md p-2.5 rounded-xl border border-slate-800 flex flex-wrap items-center gap-2">
                <span class="text-xs font-mono text-slate-400 px-2 font-semibold">Jump to:</span>
                <a href="#exam2025-q1" class="px-2.5 py-1 rounded-lg text-[11px] font-mono bg-slate-900 hover:bg-slate-800 text-cyan-300 border border-slate-800">2025 Q1: 10 T/F</a>
                <a href="#exam2025-q2" class="px-2.5 py-1 rounded-lg text-[11px] font-mono bg-slate-900 hover:bg-slate-800 text-cyan-300 border border-slate-800">2025 Q2: Auth Protocol</a>
                <a href="#exam2025-q3" class="px-2.5 py-1 rounded-lg text-[11px] font-mono bg-slate-900 hover:bg-slate-800 text-cyan-300 border border-slate-800">2025 Q3: 62⁸ Rainbow</a>
                <a href="#exam2025-q4" class="px-2.5 py-1 rounded-lg text-[11px] font-mono bg-slate-900 hover:bg-slate-800 text-cyan-300 border border-slate-800">2025 Q4: DB Matrix &amp; SQL</a>
                <a href="#exam2023-q1" class="px-2.5 py-1 rounded-lg text-[11px] font-mono bg-slate-900 hover:bg-slate-800 text-amber-300 border border-slate-800">2023 Q1: 10 MCQs</a>
                <a href="#exam2023-q2" class="px-2.5 py-1 rounded-lg text-[11px] font-mono bg-slate-900 hover:bg-slate-800 text-amber-300 border border-slate-800">2023 Q2: RSA Math</a>
                <a href="#exam2023-q3" class="px-2.5 py-1 rounded-lg text-[11px] font-mono bg-slate-900 hover:bg-slate-800 text-amber-300 border border-slate-800">2023 Q3: Diffie-Hellman</a>
                <a href="#exam2023-q4" class="px-2.5 py-1 rounded-lg text-[11px] font-mono bg-slate-900 hover:bg-slate-800 text-amber-300 border border-slate-800">2023 Q4: Schema SQL DCL</a>
                <a href="#exam2023-q5" class="px-2.5 py-1 rounded-lg text-[11px] font-mono bg-slate-900 hover:bg-slate-800 text-amber-300 border border-slate-800">2023 Q5: Auth Protocol</a>
                <a href="#exam-sec-blp" class="px-2.5 py-1 rounded-lg text-[11px] font-mono bg-slate-900 hover:bg-slate-800 text-emerald-300 border border-slate-800">Bonus: BLP Matrix</a>
            </div>

            {exams_sections_html}
        </div>

    </main>

    <!-- FLOATING REAL-TIME HUD -->
    <div id="floatingHUD" class="fixed bottom-4 left-1/2 -translate-x-1/2 z-40 bg-slate-950/95 backdrop-blur-md border border-slate-800 rounded-2xl px-5 py-3 shadow-2xl shadow-black/80 flex items-center gap-4 sm:gap-6 max-w-[95vw]">
        <div class="flex items-center gap-2 font-mono text-xs">
            <span class="text-slate-400">Solved:</span>
            <span id="hudAnswered" class="font-bold text-white">0/20</span>
        </div>
        <div class="w-px h-5 bg-slate-800"></div>
        <div class="flex items-center gap-2 font-mono text-xs">
            <span class="text-slate-400">Score:</span>
            <span id="hudScore" class="font-bold text-emerald-400">0</span>
            <span id="hudAccuracy" class="text-cyan-400 text-[11px]">(0%)</span>
        </div>
        <div class="w-px h-5 bg-slate-800"></div>
        <div class="flex items-center gap-1.5 font-mono text-xs">
            <span id="hudStreakFlame" class="text-sm">🔥</span>
            <span id="hudStreak" class="font-bold text-amber-400">0 Streak</span>
        </div>
        <div class="w-px h-5 bg-slate-800 hidden sm:block"></div>
        <button onclick="scrollToTop()" class="hidden sm:flex items-center gap-1 text-[11px] font-mono text-slate-400 hover:text-cyan-300 transition-colors">
            <span>↑ Top</span>
        </button>
    </div>

    <!-- IMAGE LIGHTBOX MODAL (Click-to-Zoom for Concept Visuals) -->
    <div id="imgLightboxModal" onclick="closeLightbox()" class="fixed inset-0 z-[100] hidden bg-black/90 backdrop-blur-md flex items-center justify-center p-4 sm:p-8 cursor-zoom-out">
        <div onclick="event.stopPropagation()" class="relative max-w-5xl w-full bg-slate-900 border border-cyan-500/40 rounded-2xl p-3 sm:p-5 shadow-2xl cursor-default">
            <div class="flex items-center justify-between gap-3 mb-3">
                <span id="lightboxCaption" class="ar-block text-xs sm:text-sm font-bold text-cyan-300"></span>
                <button onclick="closeLightbox()" class="px-3 py-1 rounded-lg bg-slate-800 hover:bg-rose-600 text-xs font-mono text-white transition-colors shrink-0">✕ Close (ESC)</button>
            </div>
            <div class="bg-white rounded-xl p-2 flex items-center justify-center max-h-[78vh] overflow-auto">
                <img id="lightboxImg" src="" alt="Concept Visual" class="max-h-[74vh] w-auto object-contain rounded" />
            </div>
        </div>
    </div>

    <!-- Footer -->
    <footer class="mt-16 border-t border-slate-800/80 bg-slate-950/90 py-8 px-4 sm:px-6 lg:px-8 text-xs text-slate-400">
        <div class="max-w-7xl mx-auto flex flex-col sm:flex-row items-center justify-between gap-4">
            <div class="flex items-center gap-2">
                <span class="font-mono text-cyan-400 font-bold">CyberTutor Portal</span>
                <span>•</span>
                <span>Faculty of Computers &amp; Information Sciences, Ain Shams University</span>
            </div>
            <div>
                INF423 Cyber Security · <strong class="text-slate-300">Dr. Alshaimaa Abo-alian &amp; Prof. Walaa Khaled</strong>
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
            document.getElementById('currentLecMeta').innerText = `Instructor: ${{lec.instructor}} · ${{lec.faculty}}`;
            document.getElementById('tabQuizPill').innerText = `${{lec.mcqs.length}} Qs`;

            updateNavPills();
            renderSummary();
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
            updateAllStats();
            window.scrollTo({{ top: 0, behavior: 'smooth' }});
        }}

        function updateNavPills() {{
            for (let i = 0; i < LECTURES_DATA.length; i++) {{
                const btn = document.getElementById(`nav-btn-${{i}}`);
                const mBtn = document.getElementById(`m-nav-btn-${{i}}`);
                if (currentMode === 'lecture' && i === currentLecIndex) {{
                    if (btn) btn.className = "lec-nav-btn whitespace-nowrap px-2.5 py-1.5 rounded-lg text-[11px] font-mono font-semibold transition-all duration-200 bg-cyan-500/20 text-cyan-300 border border-cyan-500/40 shadow-sm";
                    if (mBtn) mBtn.className = "m-lec-btn whitespace-nowrap px-3 py-1 rounded-md text-xs font-mono bg-cyan-500/20 text-cyan-300 border border-cyan-500/40";
                }} else {{
                    if (btn) btn.className = "lec-nav-btn whitespace-nowrap px-2.5 py-1.5 rounded-lg text-[11px] font-mono font-medium transition-all duration-200 text-slate-400 hover:text-slate-200 hover:bg-slate-800/60 border border-transparent";
                    if (mBtn) mBtn.className = "m-lec-btn whitespace-nowrap px-3 py-1 rounded-md text-xs font-mono text-slate-400 hover:bg-slate-800";
                }}
            }}

            const simBtn = document.getElementById('nav-btn-sim');
            const mSimBtn = document.getElementById('m-nav-btn-sim');
            if (currentMode === 'simulator') {{
                simBtn.className = "lec-nav-btn whitespace-nowrap px-3 py-1.5 rounded-lg text-xs font-mono font-bold transition-all duration-200 text-white bg-purple-600 border border-purple-400 shadow-md shadow-purple-500/30 flex items-center gap-1.5";
                if (mSimBtn) mSimBtn.className = "m-lec-btn whitespace-nowrap px-3 py-1 rounded-md text-xs font-mono bg-purple-600 text-white border border-purple-400 font-bold";
            }} else {{
                simBtn.className = "lec-nav-btn whitespace-nowrap px-3 py-1.5 rounded-lg text-xs font-mono font-semibold transition-all duration-200 text-purple-300 hover:text-white bg-purple-950/40 hover:bg-purple-900/60 border border-purple-500/40 flex items-center gap-1.5";
                if (mSimBtn) mSimBtn.className = "m-lec-btn whitespace-nowrap px-3 py-1 rounded-md text-xs font-mono bg-purple-950/60 text-purple-300 border border-purple-500/40 font-semibold";
            }}

            const examsBtn = document.getElementById('nav-btn-exams');
            const mExamsBtn = document.getElementById('m-nav-btn-exams');
            if (currentMode === 'exams') {{
                examsBtn.className = "lec-nav-btn whitespace-nowrap px-3 py-1.5 rounded-lg text-xs font-mono font-bold transition-all duration-200 text-white bg-emerald-600 border border-emerald-400 shadow-md shadow-emerald-500/30 flex items-center gap-1.5";
                if (mExamsBtn) mExamsBtn.className = "m-lec-btn whitespace-nowrap px-3 py-1 rounded-md text-xs font-mono bg-emerald-600 text-white border border-emerald-400 font-bold";
            }} else {{
                examsBtn.className = "lec-nav-btn whitespace-nowrap px-3 py-1.5 rounded-lg text-xs font-mono font-semibold transition-all duration-200 text-emerald-300 hover:text-white bg-emerald-950/40 hover:bg-emerald-900/60 border border-emerald-500/40 flex items-center gap-1.5";
                if (mExamsBtn) mExamsBtn.className = "m-lec-btn whitespace-nowrap px-3 py-1 rounded-md text-xs font-mono bg-emerald-950/60 text-emerald-300 border border-emerald-500/40 font-semibold";
            }}
        }}

        function switchTab(tabId) {{
            currentTab = tabId;
            const tabs = ['summary', 'memory', 'mcq'];
            tabs.forEach(t => {{
                const panel = document.getElementById(`panel-${{t}}`);
                const btn = document.getElementById(`tab-btn-${{t}}`);
                if (t === tabId) {{
                    panel.classList.remove('hidden');
                    btn.className = "tab-btn px-4 py-2 rounded-lg text-xs font-semibold transition-all duration-200 bg-cyan-500 text-slate-950 shadow-md";
                }} else {{
                    panel.classList.add('hidden');
                    btn.className = "tab-btn px-4 py-2 rounded-lg text-xs font-semibold transition-all duration-200 text-slate-300 hover:text-white hover:bg-slate-800";
                }}
            }});
            updateFloatingHUD();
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
                    <div class="card-inner relative w-full h-full duration-500 transform-style-3d rounded-xl transition-transform border ${{isMastered ? 'border-amber-500/60' : 'border-slate-800'}} group-hover:border-cyan-500/50">
                        <!-- Front -->
                        <div class="absolute inset-0 w-full h-full bg-slate-900/90 rounded-xl p-5 flex flex-col justify-between backface-hidden border border-slate-800" onclick="toggleCardFlip(this.parentElement)">
                            <div>
                                <div class="flex items-center justify-between mb-2">
                                    <span class="text-[10px] font-mono text-cyan-400 uppercase tracking-widest">Card #${{idx + 1}}</span>
                                    <button onclick="event.stopPropagation(); toggleMasterCard('${{cardKey}}')" class="text-xs p-1 rounded hover:bg-slate-800 transition-colors" title="${{isMastered ? 'Unmark Mastered' : 'Mark as Mastered'}}">
                                        <span class="${{isMastered ? 'text-amber-400' : 'text-slate-600 hover:text-amber-300'}}">★</span>
                                    </button>
                                </div>
                                <h4 class="text-sm font-bold text-white group-hover:text-cyan-300 transition-colors">${{aid.title}}</h4>
                            </div>
                            <div class="text-[11px] text-slate-500 font-mono flex items-center justify-between">
                                <span>Click to flip</span>
                                <span>↻</span>
                            </div>
                        </div>
                        <!-- Back -->
                        <div class="absolute inset-0 w-full h-full bg-[#091224] rounded-xl p-4 flex flex-col justify-between rotate-y-180 backface-hidden border border-cyan-500/40 glow-border-cyan overflow-y-auto" onclick="toggleCardFlip(this.parentElement)">
                            <div>
                                <div class="flex items-center justify-between mb-1.5">
                                    <span class="text-[10px] font-mono text-emerald-400 uppercase tracking-widest font-semibold">حفظ سريع</span>
                                    <button onclick="event.stopPropagation(); toggleMasterCard('${{cardKey}}')" class="text-xs p-1 rounded hover:bg-slate-800 transition-colors">
                                        <span class="${{isMastered ? 'text-amber-400' : 'text-slate-600 hover:text-amber-300'}}">★</span>
                                    </button>
                                </div>
                                <p class="ar-block text-xs text-slate-200 leading-relaxed">${{aid.content}}</p>
                            </div>
                            <div class="text-[10px] text-slate-500 font-mono text-right mt-2">Click to flip back ↻</div>
                        </div>
                    </div>
                `;
                container.appendChild(card);
            }});

            if (drillsContainer) {{
                drillsContainer.innerHTML = lec.memory_drills_html || '';
            }}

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
                navBtn.id = `lec-nav-pill-${{qIdx}}`;
                let pillColor = "bg-slate-800 text-slate-400 hover:bg-slate-700";
                if (answeredData) {{
                    pillColor = answeredData.isCorrect ? "bg-emerald-600 text-white font-bold" : "bg-rose-600 text-white font-bold";
                }}
                navBtn.className = `w-8 h-8 rounded-lg text-xs font-mono flex items-center justify-center transition-all ${{pillColor}}`;
                navBtn.innerText = qIdx + 1;
                navBtn.onclick = () => {{
                    document.getElementById(`lec_q_${{currentLecIndex}}_${{qIdx}}`).scrollIntoView({{ behavior: 'smooth', block: 'center' }});
                }};
                navGrid.appendChild(navBtn);
            }});

            updateLectureQuizScoreBadge();
        }}

        function buildQuestionCardHtml(props) {{
            const {{ globalKey, displayNum, mcq, answeredData, sourceBadge, cardPrefix }} = props;
            const card = document.createElement('div');
            card.id = cardPrefix;
            card.className = "p-5 rounded-2xl bg-slate-900/90 border border-slate-800 transition-all duration-300 relative";

            const letters = ['A', 'B', 'C', 'D'];
            let optionsHtml = '';

            letters.forEach((letter, optIdx) => {{
                const optText = mcq.options[optIdx];
                let cardStyle = "border-slate-800 bg-slate-800/40 text-slate-300 hover:border-slate-700 hover:bg-slate-800/80";
                let badgeHtml = `<span class="w-6 h-6 rounded-md bg-slate-800 border border-slate-700 font-mono text-xs flex items-center justify-center font-bold text-slate-400">${{letter}}</span>`;
                let cursorStyle = "cursor-pointer";

                if (answeredData) {{
                    cursorStyle = "cursor-default pointer-events-none";
                    if (letter === mcq.ans) {{
                        cardStyle = "border-emerald-500 bg-emerald-950/60 text-emerald-200 font-medium ring-1 ring-emerald-500/60 glow-emerald";
                        badgeHtml = `<span class="w-6 h-6 rounded-md bg-emerald-500 text-slate-950 font-mono text-xs flex items-center justify-center font-bold">✓</span>`;
                    }} else if (answeredData.ans === letter && !answeredData.isCorrect) {{
                        cardStyle = "border-rose-500 bg-rose-950/60 text-rose-200 ring-1 ring-rose-500/60";
                        badgeHtml = `<span class="w-6 h-6 rounded-md bg-rose-500 text-white font-mono text-xs flex items-center justify-center font-bold">✗</span>`;
                    }} else {{
                        cardStyle = "border-slate-850 bg-slate-900/40 text-slate-500 opacity-60";
                    }}
                }}

                optionsHtml += `
                    <div onclick="handleInstantAnswer('${{globalKey}}', '${{letter}}', '${{cardPrefix}}')"
                         class="option-card p-3 rounded-xl border ${{cardStyle}} ${{cursorStyle}} flex items-center gap-3 text-xs sm:text-sm select-none">
                        ${{badgeHtml}}
                        <span class="flex-1">${{optText}}</span>
                        ${{answeredData && letter === mcq.ans ? '<span class="text-[10px] font-mono uppercase bg-emerald-500 text-slate-950 px-2 py-0.5 rounded font-bold">Correct</span>' : ''}}
                        ${{answeredData && answeredData.ans === letter && !answeredData.isCorrect ? '<span class="text-[10px] font-mono uppercase bg-rose-500 text-white px-2 py-0.5 rounded font-bold">Your Choice</span>' : ''}}
                    </div>
                `;
            }});

            let explanationHtml = '';
            if (answeredData) {{
                const isCorrect = answeredData.isCorrect;
                explanationHtml = `
                    <div class="mt-4 p-4 rounded-xl ${{isCorrect ? 'bg-emerald-950/30 border border-emerald-500/40' : 'bg-rose-950/30 border border-rose-500/40'}} animate-slide-down text-xs sm:text-sm">
                        <div class="flex items-center justify-between gap-2 mb-1.5">
                            <span class="font-mono font-bold ${{isCorrect ? 'text-emerald-400' : 'text-rose-400'}} flex items-center gap-1.5">
                                <span>${{isCorrect ? '✅ Correct!' : '❌ Incorrect.'}}</span>
                                <span>Correct Answer: [${{mcq.ans}}]</span>
                            </span>
                            <button onclick="retryQuestion('${{globalKey}}', '${{cardPrefix}}')" class="text-[11px] font-mono text-slate-400 hover:text-cyan-300 underline">
                                Try Again
                            </button>
                        </div>
                        <p class="ar-block text-slate-200 leading-relaxed">${{mcq.explanation}}</p>
                    </div>
                `;
            }}

            card.innerHTML = `
                <div class="flex items-start justify-between gap-3 mb-3">
                    <div class="flex items-center gap-2">
                        <span class="px-2 py-0.5 rounded bg-slate-800 border border-slate-700 font-mono text-xs font-bold text-cyan-400">
                            #${{displayNum}}
                        </span>
                        <span class="text-[11px] font-mono text-slate-400">${{sourceBadge}}</span>
                    </div>
                    ${{answeredData ? (answeredData.isCorrect ? '<span class="text-xs font-mono text-emerald-400 font-bold bg-emerald-950/80 px-2 py-0.5 rounded border border-emerald-500/40">✓ Solved</span>' : '<span class="text-xs font-mono text-rose-400 font-bold bg-rose-950/80 px-2 py-0.5 rounded border border-rose-500/40">✗ Missed</span>') : '<span class="text-[10px] font-mono text-slate-500">Not Answered</span>'}}
                </div>
                <h4 class="text-sm sm:text-base font-semibold text-slate-100 mb-3 leading-snug">${{mcq.q}}</h4>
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
                const displayNum = oldCard.querySelector('span.text-cyan-400')?.innerText?.replace('#', '') || (qIdx + 1);
                const sourceBadge = oldCard.querySelector('span.text-slate-400')?.innerText || `Question #${{mcq.id}}`;
                const newCard = buildQuestionCardHtml({{
                    globalKey: globalKey,
                    displayNum: displayNum,
                    mcq: mcq,
                    answeredData: userAnswers[globalKey],
                    sourceBadge: sourceBadge,
                    cardPrefix: cardPrefix
                }});
                oldCard.replaceWith(newCard);
            }}

            if (currentMode === 'lecture') {{
                const pill = document.getElementById(`lec-nav-pill-${{qIdx}}`);
                if (pill) pill.className = `w-8 h-8 rounded-lg text-xs font-mono flex items-center justify-center transition-all ${{isCorrect ? 'bg-emerald-600 text-white font-bold' : 'bg-rose-600 text-white font-bold'}}`;
                updateLectureQuizScoreBadge();
            }} else if (currentMode === 'simulator') {{
                const simPill = document.getElementById(`sim-matrix-pill-${{globalKey}}`);
                if (simPill) simPill.className = `w-7 h-7 rounded text-[10px] font-mono flex items-center justify-center transition-all ${{isCorrect ? 'bg-emerald-600 text-white font-bold' : 'bg-rose-600 text-white font-bold'}}`;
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
                const displayNum = oldCard.querySelector('span.text-cyan-400')?.innerText?.replace('#', '') || (qIdx + 1);
                const sourceBadge = oldCard.querySelector('span.text-slate-400')?.innerText || `Question #${{mcq.id}}`;
                const newCard = buildQuestionCardHtml({{
                    globalKey: globalKey,
                    displayNum: displayNum,
                    mcq: mcq,
                    answeredData: null,
                    sourceBadge: sourceBadge,
                    cardPrefix: cardPrefix
                }});
                oldCard.replaceWith(newCard);
            }}

            if (currentMode === 'lecture') {{
                const pill = document.getElementById(`lec-nav-pill-${{qIdx}}`);
                if (pill) pill.className = "w-8 h-8 rounded-lg text-xs font-mono flex items-center justify-center transition-all bg-slate-800 text-slate-400 hover:bg-slate-700";
                updateLectureQuizScoreBadge();
            }} else if (currentMode === 'simulator') {{
                const simPill = document.getElementById(`sim-matrix-pill-${{globalKey}}`);
                if (simPill) simPill.className = "w-7 h-7 rounded text-[10px] font-mono flex items-center justify-center transition-all bg-slate-800 text-slate-400 hover:bg-slate-700";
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
            if (scoreEl) scoreEl.innerText = `${{correct}} / ${{totalQ}} Correct (${{pct}}%) · ${{answered}}/${{totalQ}} Answered`;
        }}

        // ==========================================
        // 200-QUESTION SHUFFLED SIMULATOR LOGIC
        // ==========================================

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
                let pillColor = "bg-slate-850 text-slate-500 border border-slate-800";
                if (answeredData) {{
                    pillColor = answeredData.isCorrect ? "bg-emerald-600 text-white font-bold" : "bg-rose-600 text-white font-bold";
                }}
                const pill = document.createElement('button');
                pill.id = `sim-matrix-pill-${{item.globalKey}}`;
                pill.className = `w-7 h-7 rounded text-[10px] font-mono flex items-center justify-center transition-all ${{pillColor}} hover:scale-110`;
                pill.innerText = idx + 1;
                pill.title = `Q${{idx + 1}} (L${{item.lecNumber}}): ${{item.q.substring(0, 45)}}...`;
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
                if (t === filterType) btn.className = "px-3 py-1.5 rounded-lg text-xs font-mono transition-all bg-cyan-500 text-slate-950 font-bold shadow-md";
                else btn.className = "px-3 py-1.5 rounded-lg text-xs font-mono transition-all text-slate-400 hover:bg-slate-800 border border-slate-800";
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
                btn.innerText = "▲ Collapse Matrix";
            }} else {{
                mat.classList.add('hidden');
                btn.innerText = "▼ Expand Matrix";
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

        // ==========================================
        // FINAL EXAMS INTERACTIVE T/F (2025) & MCQs (2023)
        // ==========================================

        function renderExamTF() {{
            const container = document.getElementById('examTF2025Container');
            if (!container) return;
            container.innerHTML = '';

            EXAM_TF_2025.forEach((item, idx) => {{
                const answeredData = examTFAnswers[idx];
                const card = document.createElement('div');
                card.className = "p-4 rounded-xl bg-slate-950/80 border border-slate-800 space-y-3";

                const opts = ['True', 'False'];
                const optsHtml = opts.map(opt => {{
                    let cls = "border-slate-800 bg-slate-900/60 text-slate-300 hover:border-slate-700 cursor-pointer";
                    if (answeredData) {{
                        cls = "cursor-default pointer-events-none ";
                        if (opt === item.ans) cls += "border-emerald-500 bg-emerald-950/60 text-emerald-200 font-bold";
                        else if (answeredData.ans === opt && !answeredData.isCorrect) cls += "border-rose-500 bg-rose-950/60 text-rose-200";
                        else cls += "border-slate-850 bg-slate-900/30 text-slate-500 opacity-60";
                    }}
                    return `<button onclick="handleExamTFSelect(${{idx}}, '${{opt}}')" class="px-4 py-2 rounded-lg border text-xs font-mono transition-all ${{cls}}">${{opt}}</button>`;
                }}).join('');

                let expHtml = '';
                if (answeredData) {{
                    const ok = answeredData.isCorrect;
                    expHtml = `
                        <div class="p-3 rounded-lg ${{ok ? 'bg-emerald-950/30 border border-emerald-500/40' : 'bg-rose-950/30 border border-rose-500/40'}} text-xs space-y-1">
                            <div class="flex items-center justify-between">
                                <span class="font-mono font-bold ${{ok ? 'text-emerald-400' : 'text-rose-400'}}">${{ok ? '✅ Correct!' : '❌ Incorrect'}} (Answer: ${{item.ans}})</span>
                                <span class="text-[10px] font-mono text-cyan-300">${{item.lecture_ref}}</span>
                            </div>
                            <p class="ar-block text-slate-200">${{item.explanation}}</p>
                        </div>
                    `;
                }}

                card.innerHTML = `
                    <div class="flex items-start justify-between gap-2">
                        <div class="text-xs sm:text-sm font-semibold text-slate-100">
                            <span class="font-mono text-cyan-400 mr-2">${{item.id}}.</span>${{item.q}}
                        </div>
                        <span class="text-[10px] font-mono text-slate-400 shrink-0">${{item.lecture_ref}}</span>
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
                card.className = "p-5 rounded-2xl bg-slate-950/80 border border-slate-800 transition-all duration-300";

                const letters = ['A', 'B', 'C', 'D'];
                let optionsHtml = '';

                letters.forEach((letter, optIdx) => {{
                    const optText = mcq.options[optIdx];
                    let cardStyle = "border-slate-800 bg-slate-900/60 text-slate-300 hover:border-slate-700 hover:bg-slate-850";
                    let badgeHtml = `<span class="w-6 h-6 rounded-md bg-slate-800 border border-slate-700 font-mono text-xs flex items-center justify-center font-bold text-slate-400">${{letter}}</span>`;
                    let cursorStyle = "cursor-pointer";

                    if (answeredData) {{
                        cursorStyle = "cursor-default pointer-events-none";
                        if (letter === mcq.ans) {{
                            cardStyle = "border-emerald-500 bg-emerald-950/60 text-emerald-200 font-medium ring-1 ring-emerald-500/60 glow-emerald";
                            badgeHtml = `<span class="w-6 h-6 rounded-md bg-emerald-500 text-slate-950 font-mono text-xs flex items-center justify-center font-bold">✓</span>`;
                        }} else if (answeredData.ans === letter && !answeredData.isCorrect) {{
                            cardStyle = "border-rose-500 bg-rose-950/60 text-rose-200 ring-1 ring-rose-500/60";
                            badgeHtml = `<span class="w-6 h-6 rounded-md bg-rose-500 text-white font-mono text-xs flex items-center justify-center font-bold">✗</span>`;
                        }} else {{
                            cardStyle = "border-slate-850 bg-slate-900/30 text-slate-500 opacity-60";
                        }}
                    }}

                    optionsHtml += `
                        <div onclick="handleExamMCQSelect(${{idx}}, '${{letter}}')"
                             class="option-card p-3 rounded-xl border ${{cardStyle}} ${{cursorStyle}} flex items-center gap-3 text-xs sm:text-sm select-none">
                            ${{badgeHtml}}
                            <span class="flex-1">${{optText}}</span>
                            ${{answeredData && letter === mcq.ans ? '<span class="text-[10px] font-mono uppercase bg-emerald-500 text-slate-950 px-2 py-0.5 rounded font-bold">Correct</span>' : ''}}
                            ${{answeredData && answeredData.ans === letter && !answeredData.isCorrect ? '<span class="text-[10px] font-mono uppercase bg-rose-500 text-white px-2 py-0.5 rounded font-bold">Your Choice</span>' : ''}}
                        </div>
                    `;
                }});

                let explanationHtml = '';
                if (answeredData) {{
                    const isCorrect = answeredData.isCorrect;
                    explanationHtml = `
                        <div class="mt-4 p-4 rounded-xl ${{isCorrect ? 'bg-emerald-950/30 border border-emerald-500/40' : 'bg-rose-950/30 border border-rose-500/40'}} animate-slide-down text-xs sm:text-sm">
                            <div class="flex items-center justify-between gap-2 mb-2">
                                <span class="font-mono font-bold ${{isCorrect ? 'text-emerald-400' : 'text-rose-400'}} flex items-center gap-1.5">
                                    <span>${{isCorrect ? '✅ Correct Answer!' : '❌ Incorrect.'}}</span>
                                    <span>(Official Answer: [${{mcq.ans}}])</span>
                                </span>
                                <button onclick="retryExamMCQ(${{idx}})" class="text-[11px] font-mono text-slate-400 hover:text-cyan-300 underline">
                                    Try Again
                                </button>
                            </div>
                            <div class="ar-block text-slate-200 leading-relaxed mb-2">${{mcq.explanation}}</div>
                            <div class="text-[11px] font-mono text-cyan-400 bg-cyan-950/50 p-2 rounded border border-cyan-800/40">
                                <strong>Tested Concept:</strong> ${{mcq.concept}}
                            </div>
                        </div>
                    `;
                }}

                card.innerHTML = `
                    <div class="flex items-start justify-between gap-3 mb-2">
                        <div class="flex items-center gap-2">
                            <span class="px-2 py-0.5 rounded bg-slate-800 border border-slate-700 font-mono text-xs font-bold text-amber-400">
                                2023 Q1 (${{mcq.id}})
                            </span>
                            <span class="text-[11px] font-mono text-slate-400">${{mcq.concept}}</span>
                        </div>
                        ${{answeredData ? (answeredData.isCorrect ? '<span class="text-xs font-mono text-emerald-400 font-bold bg-emerald-950 px-2 py-0.5 rounded border border-emerald-500/40">✓ Solved</span>' : '<span class="text-xs font-mono text-rose-400 font-bold bg-rose-950 px-2 py-0.5 rounded border border-rose-500/40">✗ Missed</span>') : '<span class="text-[10px] font-mono text-slate-500">Not Answered</span>'}}
                    </div>
                    <h4 class="text-sm sm:text-base font-semibold text-slate-100 mb-3 leading-snug">${{mcq.q}}</h4>
                    <div class="grid grid-cols-1 sm:grid-cols-2 gap-2.5">
                        ${{optionsHtml}}
                    </div>
                    ${{explanationHtml}}
                `;

                container.appendChild(card);
            }});

            updateExamMCQScoreBadge();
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

        // ==========================================
        // GLOBAL LIVE STATS & FLOATING HUD
        // ==========================================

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
            document.getElementById('heroStreakDisplay').innerText = `🔥 ${{currentStreak}}`;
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
            flame.className = currentStreak >= 5 ? "text-base animate-bounce" : "text-sm";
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
            if (!modal) return;
            modal.classList.add('hidden');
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
