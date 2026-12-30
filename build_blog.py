#!/usr/bin/env python3
"""Generate the SEO blog posts for SolvedBooks.pk (45 base posts after the 2026-11-04 prune).

Run:  python3 build_blog.py
Regenerates blog/*.html + blog/index.html + sitemap.xml entries.
To add a post: append a dict to POSTS, then re-run.
To edit a post: edit its dict here, then re-run (files are generated, not hand-edited).
"""
import html
import json
import os
from datetime import date

BASE = "https://solvedbooks.pk"
SITE_DIR = os.path.dirname(os.path.abspath(__file__))
TODAY = date.today().isoformat()

POSTS = [
# ---- Category A: Solved notes / exam guides (16) ----
{"slug":"stbb-class-9-islamiat-solved-exercises-sindhi-medium","title":"Sindh Textbook Board Class 9 Islamiat Solved Exercises — Sindhi Medium (Complete Notes)","cat":"Solved Notes","desc":"Free Sindh Textbook Board Class 9 Islamiat solved exercises in Sindhi medium. Complete chapter-wise solved questions, translation and tashreeh — preview free.","kw":"Sindh Textbook Board Class 9 Islamiat solved exercises Sindhi medium, Class 9 Islamiat notes Sindhi","intro":"Class 9 Islamiat is the subject where most Sindh Board students lose easy marks — not because it is hard, but because they write incomplete answers. This guide gives you the complete Sindh Textbook Board Class 9 Islamiat solved exercises in Sindhi medium, chapter by chapter, in the exact style examiners expect. Every answer follows the textbook, so you can learn it, write it in the exam, and move on with confidence.","points":["Start with the Quran section: learn the translation of the selected Ayaat first, then the tashreeh in your own words. Examiners give full marks when the translation is correct and the explanation is in the student's own clear language.","For Hadith questions, always write the Arabic text, then the Sindhi translation, then two lines of tashreeh. This three-step format is the safest way to get full marks in the Hadith section.","Tauheed and Risalat answers must include one Quranic daleel and one Hadith reference. A belief answer without a daleel reads like an opinion; with a daleel it reads like Islamiat.","For Seerat questions, answer in sequence: event, year, reason, result. For example, Hijrat-e-Madina: reason (persecution in Makkah), year (13 Nabvi), result (first Islamic state). Sequence is what earns marks.","In Akhlaq answers, always finish with one practical example from daily life. If the question is about Iffat aur Haya, end with how a student shows haya at school. That one line separates A-grade answers from average ones."]},
{"slug":"stbb-class-9-islamiat-solved-exercises-urdu-medium","title":"Sindh Textbook Board Class 9 Islamiat Solved Exercises — Urdu Medium (PDF Notes)","cat":"Solved Notes","desc":"Sindh Textbook Board Class 9 Islamiat solved exercises in Urdu medium. Chapter-wise solved questions with translation, tashreeh and exam-ready answers.","kw":"Sindh Textbook Board Class 9 Islamiat solved exercises Urdu medium, Class 9 Islamiat notes Urdu","intro":"Urdu-medium students of Class 9 often read the Sindhi book in class but write exams in Urdu. These solved exercises in Urdu medium remove that confusion. Every answer is written in clear, simple Urdu, following the Sindh Textbook Board textbook chapter by chapter, so you can learn and reproduce it directly.","points":["Write Quran translation answers in two parts: word-by-word meaning, then the full sentence translation. This shows the examiner you understand the Ayat, not just memorised it.","Hadith answers in Urdu medium need the Arabic matn first. Even one line of Arabic earns respect from the examiner and proves the answer comes from the Hadith, not from memory of a guide.","For Jihad questions, always clarify the meaning first: Jihad means struggle against zulm, and armed Jihad is only defensive and only by the state's order. This clarification prevents the most common wrong answer.","Akhlaq chapters (Ilm, Khandan, Ehtram-e-Insaniyat, Ijtimai Adl, Iffat) need one Quranic or Hadith reference each. Keep a small list of five references — one per topic — and reuse them.","Seerat long questions should follow the timeline: Wiladat, Baasat, Dawat, Hijrat, Ghazwat, Wafat. A timeline answer never misses a step and is easy for the examiner to mark."]},
{"slug":"stbb-class-10-islamiat-solved-exercises","title":"Sindh Textbook Board Class 10 Islamiat Solved Exercises — Sindhi & Urdu Medium","cat":"Solved Notes","desc":"Class 10 Islamiat solved exercises for Sindh Board. Chapter-wise solved questions, important Ayat and Hadith, exam-ready answers.","kw":"Sindh Textbook Board Class 10 Islamiat solved exercises, Class 10 Islamiat notes Sindh Board","intro":"Class 10 Islamiat is a board subject — every mark counts toward your Matric result. These solved exercises follow the Sindh Textbook Board Class 10 syllabus chapter by chapter, with the translation, tashreeh and exam-style answers that board examiners reward.","points":["In Class 10, every Quran answer needs the Surah name and the Ayat number. Writing the reference correctly earns a full mark before the examiner even reads the explanation.","Hadith answers must include the narrator (ravi) and the book name where possible. 'Bukhari Sharif mein hai' is stronger than a bare translation.","Seerat questions in Class 10 go deeper: Ghazwat, Khilafat, and the spread of Islam. Answer with dates and names — examiners check facts, not feelings.","Akhlaq long questions need structure: definition, Quranic reference, Hadith reference, two daily-life examples, conclusion. Five parts make a complete answer.","Revise the solved exercises in three rounds: first read, second write from memory, third check against the book. Three rounds turn solved notes into exam marks."]},
{"slug":"stbb-class-10-urdu-solved-exercises","title":"Sindh Textbook Board Class 10 Urdu Solved Exercises — Sindh Board (Complete Notes)","cat":"Solved Notes","desc":"Class 10 Urdu solved exercises for Sindh Board. Ghazal, nazm, nasr, grammar and letters — solved in exam format.","kw":"Sindh Textbook Board Class 10 Urdu solved exercises, Class 10 Urdu notes Sindh Board","intro":"Class 10 Urdu has four parts: poetry, prose, grammar and writing. Most students prepare only the first two and lose marks in grammar and letters. These solved exercises cover all four parts in the board's own paper pattern.","points":["Ghazal aur nazm ke tashreeh mein pehle shair ka mafhoom, phir lafzi maani, phir pas-e-manzar likhain. Teen hissay — koi hissa chhorein ge to number katenge.","Nasr (sabaq) ke sawalon ka jawab kitab ke jumlon se shuru karain, phir apne lafzon mein wazahat karain. Pehla jumla kitab ka, baqi apne.","Grammar ke liye roz paanch alfaaz ki mashq karain: isam, fail, harf, wahid-jama, muzakkar-muannas. Grammar ratta nahi, roz ki mashq se aata hai.","Letter (khat) aur mazmoon mein format ke number hote hain. Address, tareekh, khitab, aur akhtitam — format sahi to aadhe number pakke.","Urdu ke paper mein waqt ki taqseem pehle se tay karain: tashreeh 40 minute, nasr 30 minute, grammar 20 minute, mazmoon/khat 30 minute. Baghair plan ke paper adhoora reh jata hai."]},
{"slug":"stbb-class-9-urdu-solved-exercises-sindh-board","title":"Sindh Textbook Board Class 9 Urdu Solved Exercises — Sindh Board (All Chapters)","cat":"Solved Notes","desc":"Class 9 Urdu solved exercises Sindh Board. Complete solved questions for ghazal, nazm, nasr, grammar and writing sections.","kw":"Sindh Textbook Board Class 9 Urdu solved exercises, Class 9 Urdu notes Sindh Board","intro":"Class 9 Urdu is the first board class, and its paper pattern surprises many students. These solved exercises follow the Sindh Board Class 9 Urdu syllabus exactly — ghazal, nazm, nasr, grammar and writing — with answers in the format the paper demands.","points":["Har ghazal ke pehle teen ash'aar ki tashreeh sab se zyada poochhi jati hai. Un ko pehle yaad karain, baqi baad mein.","Nazm ke sawalon mein shair ka paigham likhna zaroori hai. Sirf lafzi tarjuma kaafi nahi — 'is nazm ka paigham kya hai?' ka jawab bhi likhain.","Nasri sabaq ke sawalon mein har sabaq ka khulasa teen satron mein yaad karain. Khulasa yaad ho to koi bhi sawal mushkil nahi.","Grammar mein fael, maf'ool aur harf-e-jarr ke sawal har saal aate hain. In teen ko pakka karain to grammar ka aadha paper pakka.","Mazmoon ke liye pehle khaka banain: tamheed, teen headings, natija. Baghair khake ke mazmoon bikhra hua lagta hai."]},
{"slug":"stbb-class-8-sindhi-solved-exercises","title":"Sindh Textbook Board Class 8 Sindhi Solved Exercises — Sindh Board (Complete Notes)","cat":"Solved Notes","desc":"Class 8 Sindhi solved exercises Sindh Board. Nazm, nasr, grammar and writing — all chapters solved in exam format.","kw":"Sindh Textbook Board Class 8 Sindhi solved exercises, Class 8 Sindhi notes Sindh Board","intro":"Sindhi is the mother tongue for most Sindh students, yet many lose marks because they write it casually. These Class 8 Sindhi solved exercises teach the exam style: correct spelling, proper headings, and answers that match the textbook.","points":["Nazm ji tashreeh mein pehle band jo mafhoom, phir mushkil lafzan ji maani, phir shair jo paigham likho. Teen hissa — koi hissa chhadbo ta number katba.","Nasr ji sabqan jo khulasa har sabq lai teen satran mein yaad kayo. Khulasa yaad huje ta ko bhi sawal mushkil nahin.","Grammar mein ism, fail, harf, wahid-jama ain muzakkar-muannas ja sawal har saal achin tha. Hin teenan khe pakko kayo ta grammar jo adho paper pakko.","Mazmoon lai pehriyan khako thahiyo: tamheed, teen headings, natijo. Baghair khake je mazmoon bikhril lagando.","Sindhi ji spelling mein sabh khaan wadhik ghaltiyun thin thiyun: 'sindhi' lafzan ji sahi spelling lai roz 10 lafz likhi mashq kayo."]},
{"slug":"stbb-class-7-islamiat-solved-exercises","title":"Sindh Textbook Board Class 7 Islamiat Solved Exercises — Sindhi & Urdu Medium","cat":"Solved Notes","desc":"Class 7 Islamiat solved exercises for Sindh Board. Easy chapter-wise answers on Iman, Ibadat, Seerat and Akhlaq.","kw":"Sindh Textbook Board Class 7 Islamiat solved exercises, Class 7 Islamiat notes Sindh Board","intro":"Class 7 Islamiat prepares students for the board classes. These solved exercises are written in short, clear answers that a Class 7 student can learn without stress — and that still match the Sindh Textbook Board textbook exactly.","points":["Iman ke sawalon mein har aqeede ki ek daleel yaad karain. Daleel ke baghair jawab adhoora lagta hai.","Ibadat ke sawalon mein farz aur nafil ka farq saaf likhain. Examiner sab se pehle yehi check karta hai ke bache ko farq pata hai ya nahi.","Seerat ke sawalon mein waqia ka saal aur jagah likhna zaroori hai. Saal aur jagah ke baghair jawab kahani lagta hai, sabaq nahi.","Akhlaq ke jawab mein ghar ki ek misal zaroor likhain. Misal ke baghair akhlaq ka jawab kitabi lagta hai.","Har chapter ke aakhir mein 5 sawalon ka khud test lain. Jo sawal galat ho, usi ko dobara yaad karain. Khud test lena sab se tez tareeqa hai."]},
{"slug":"stbb-class-5-islamiat-solved-exercises","title":"Sindh Textbook Board Class 5 Islamiat Solved Exercises — Easy Notes for Kids","cat":"Solved Notes","desc":"Class 5 Islamiat solved exercises in easy language. Short answers on Kalma, Namaz, Seerat and good manners for young students.","kw":"Sindh Textbook Board Class 5 Islamiat solved exercises, Class 5 Islamiat notes","intro":"Class 5 ke bachon ke liye Islamiat ki bunyaad banti hai. Ye solved exercises bilkul aasan zuban mein hain — chhote jawab, badi samajh. Maa baap bhi in se bachon ko ghar par parha sakte hain.","points":["Kalma aur us ka tarjuma roz subah ek dafa dohrain. Roz ki dohraai bachon ke liye sab se achhi mashq hai.","Namaz ke sawalon mein paanch waqt ke naam aur rakat yaad karain. Pehle naam, phir rakat — isi tartib se yaad hota hai.","Seerat ki kahaniyan sone se pehle sunain. Kahani ki shakal mein Seerat bachon ko kabhi nahi bhoolti.","Achhe akhlaq ke jawab mein bachon se un ka apna waqia poochhain: 'Tum ne aaj sach kab bola?' Apna waqia jawab ko yaadgar bana deta hai.","Har hafte ek chhota test lain: 5 sawal, 5 minute. Chhota test bachon ko exam se darna nahi sikhata, exam ka aadi banata hai."]},
{"slug":"stbb-class-10-english-solved-exercises","title":"Sindh Textbook Board Class 10 English Solved Exercises — Sindh Board (Grammar + Text)","cat":"Solved Notes","desc":"Class 10 English solved exercises Sindh Board. Lessons, poems, grammar, comprehension and writing — solved in board format.","kw":"Sindh Textbook Board Class 10 English solved exercises, Class 10 English notes Sindh Board","intro":"English is the subject most Sindh Board students fear, but its paper is the most predictable. These Class 10 English solved exercises cover every lesson, poem, grammar topic and writing task in the board's paper pattern.","points":["Every lesson has three parts in the paper: comprehension, vocabulary, and grammar. Prepare all three — most students prepare only comprehension and lose grammar marks.","Poems need the theme and two quotations. Learn the theme in one line and two short quotations per poem. That covers every poem question.","Grammar: active-passive, direct-indirect, and prepositions come every year. Practise 10 of each per week and grammar becomes your strongest section.","Comprehension answers must come from the passage. Never write from general knowledge when the passage gives the answer — quote the passage line.","Essay and letter: learn one format for each and reuse it. Format marks are free marks — never lose them."]},
{"slug":"stbb-class-9-math-solved-exercises-sindh-board","title":"Sindh Textbook Board Class 9 Math Solved Exercises — Sindh Board (Step by Step)","cat":"Solved Notes","desc":"Class 9 Math solved exercises Sindh Board. Chapter-wise step-by-step solutions for algebra, geometry and trigonometry.","kw":"Sindh Textbook Board Class 9 Math solved exercises, Class 9 Math notes Sindh Board","intro":"Math is not about memorising answers — it is about learning the method. These Class 9 Math solved exercises show every step, so you can follow the method, practise it yourself, and solve any similar question in the exam.","points":["Har sawal ka pehla step likhna sab se zaroori hai: 'Given' aur 'To find'. Pehla step sahi to aadha sawal sahi.","Algebra mein har step ke saath chhota reason likhain: 'dono taraf 2 se taqseem'. Reason likhne se examiner ko pata chalta hai ke aap ko tareeqa aata hai.","Geometry mein diagram banain — baghair diagram ke geometry ka sawal adhoora hai. Diagram ke number hote hain.","Trigonometry ke ratios roz ek dafa table se dohrain. Table yaad ho to trigonometry ke sawal aasan ho jate hain.","Roz 5 sawal khud hal karain — dekh kar nahi, band kitab se. Khud hal karna hi Math ki tayyari hai."]},
{"slug":"stbb-class-10-math-solved-exercises-sindh-board","title":"Sindh Textbook Board Class 10 Math Solved Exercises — Sindh Board (Board Pattern)","cat":"Solved Notes","desc":"Class 10 Math solved exercises Sindh Board. Complete chapter-wise solutions in board paper format with diagrams.","kw":"Sindh Textbook Board Class 10 Math solved exercises, Class 10 Math notes Sindh Board","intro":"Class 10 Math decides your science group result. These solved exercises follow the board paper pattern exactly — every chapter solved step by step, with the diagrams and reasons examiners look for.","points":["Board mein har sawal ke marks step-wise milte hain. Ek step chhorein ge to us step ke marks jayenge — is liye koi step mat chhorein.","Quadratic equations ke teen tareeqe yaad karain: factorisation, completing square, formula. Teenon aane chahiye — paper mein koi bhi aa sakta hai.","Geometry ke theorems ke statements yaad karain aur diagram ke saath likhain. Statement + diagram = poore number.","Trigonometry aur mensuration ke farmoolon ki ek list banain aur roz subah ek dafa parhain. Farmoole yaad hon to aadha paper aasan.","Past papers se roz ek sawal hal karain. Past paper ka sawal board ke sawal jaisa hi hota hai."]},
{"slug":"stbb-class-9-science-solved-exercises","title":"Sindh Textbook Board Class 9 Science Solved Exercises — Sindh Board (Physics + Chem + Bio)","cat":"Solved Notes","desc":"Class 9 Science solved exercises Sindh Board. Physics, Chemistry and Biology — chapter-wise solved questions with diagrams.","kw":"Sindh Textbook Board Class 9 Science solved exercises, Class 9 Science notes Sindh Board","intro":"Class 9 Science has three subjects in one book: Physics, Chemistry and Biology. These solved exercises cover all three, with definitions, diagrams and numericals solved step by step.","points":["Science mein har definition ke saath ek misal likhain. Definition + misal = poore number.","Physics ke numericals mein pehle formula, phir values, phir jawab likhain. Teen steps — koi step mat chhorein.","Chemistry mein chemical equations ko balance karna seekhain. Balanced equation ke baghair Chemistry ka jawab adhoora hai.","Biology mein diagram ke labels zaroori hain. Diagram banain aur har hissay ka naam likhain — labels ke number hote hain.","Har chapter ke aakhir mein diye gaye sawalon ko pehle hal karain — wahi sawal paper mein aate hain."]},
{"slug":"stbb-class-10-physics-solved-exercises-sindh-board","title":"Sindh Textbook Board Class 10 Physics Solved Exercises — Sindh Board (Numericals + Theory)","cat":"Solved Notes","desc":"Class 10 Physics solved exercises Sindh Board. All chapters solved — theory, numericals, diagrams and past paper questions.","kw":"Sindh Textbook Board Class 10 Physics solved exercises, Class 10 Physics notes Sindh Board","intro":"Physics ke paper mein theory aur numericals dono hote hain. Ye solved exercises dono ki tayyari karwate hain — har chapter ki theory aasan zuban mein aur har numerical step by step.","points":["Numericals mein pehle 'Given' aur 'Required' likhain. Phir formula, phir values, phir jawab. Units likhna mat bhoolain — units ke number hote hain.","Theory ke sawalon mein definition + wazahat + misal likhain. Teenon hone chahiye.","Diagrams mein rays aur labels saaf hone chahiye. Physics mein ganda diagram number katwata hai.","Past papers ke numericals sab se zyada repeat hote hain. Pichhle 5 saal ke numericals zaroor hal karain.","Farmoolon ki list banain aur har hafte us ka test lain. Farmoole yaad hon to numericals aasan."]},
{"slug":"stbb-class-9-chemistry-solved-exercises","title":"Sindh Textbook Board Class 9 Chemistry Solved Exercises — Sindh Board (Easy Notes)","cat":"Solved Notes","desc":"Class 9 Chemistry solved exercises Sindh Board. Chapter-wise solved questions, equations and MCQs in easy language.","kw":"Sindh Textbook Board Class 9 Chemistry solved exercises, Class 9 Chemistry notes Sindh Board","intro":"Chemistry Class 9 mein pehli dafa proper subject banta hai. Ye solved exercises har chapter ko aasan zuban mein samjhate hain — definitions, equations aur MCQs ke saath.","points":["Har naye lafz ki definition yaad karain: atom, molecule, element, compound. Pehle 3 chapters ki definitions poore saal kaam aati hain.","Chemical equations roz 5 likh kar mashq karain. Equation likhna haath ki mashq se aata hai, parhne se nahi.","Periodic table ke pehle 20 elements ke naam aur symbols yaad karain. Ye har test mein kaam aate hain.","MCQs ke liye har chapter ke aakhir mein diye gaye sawalon ko hal karain. Wahi MCQs paper mein aate hain.","Lab ke sawalon mein safety ka ek jumla zaroor likhain. Safety ka jumla examiner ko batata hai ke aap ko practical ka pata hai."]},
{"slug":"stbb-class-8-math-solved-exercises","title":"Sindh Textbook Board Class 8 Math Solved Exercises — Sindh Board (Step by Step)","cat":"Solved Notes","desc":"Class 8 Math solved exercises Sindh Board. All chapters solved step by step — fractions, algebra, geometry and word problems.","kw":"Sindh Textbook Board Class 8 Math solved exercises, Class 8 Math notes Sindh Board","intro":"Class 8 Math is where students either start loving maths or start fearing it. These solved exercises make every chapter easy — every step shown, every word problem explained in plain language.","points":["Word problems mein pehle ye likhain: 'Kya diya hai? Kya nikalna hai?' Ye do satrein aadha sawal hal kar deti hain.","Fractions ke sawalon mein pehle LCM nikalain. LCM sahi to jawab sahi.","Algebra mein har step ke baad check karain: kya dono taraf barabar hai? Barabar check karna ghalti pakadta hai.","Geometry mein diagram zaroor banain. Baghair diagram ke geometry ka sawal adhoora hai.","Roz 10 minute tables aur squares yaad karain. Tables yaad hon to Math tez ho jata hai."]},
{"slug":"stbb-class-10-pakistan-studies-solved-exercises","title":"Sindh Textbook Board Class 10 Pakistan Studies Solved Exercises — Sindh Board","cat":"Solved Notes","desc":"Class 10 Pakistan Studies solved exercises Sindh Board. History, geography, constitution and current affairs — solved in exam format.","kw":"Sindh Textbook Board Class 10 Pakistan Studies solved exercises, Class 10 Pakistan Studies notes","intro":"Pakistan Studies ke paper mein history, geography aur constitution teenon aate hain. Ye solved exercises teenon ki tayyari karwate hain — dates, facts aur wazahat ke saath.","points":["History ke sawalon mein tareekh aur naam sahi likhain. Tareekh galat to jawab galat — examiner pehle tareekh check karta hai.","Geography mein map aur diagram banain. Map ke baghair geography ka jawab adhoora hai.","Constitution ke sawalon mein article number likhain jahan yaad ho. Article number jawab ko mazboot banata hai.","Current affairs ke liye roz 10 minute khabrain parhain. Current affairs ka sawal roz ke akhbar se aata hai.","Har sawal ka jawab teen hisson mein likhain: tamheed, tafseel, natija. Teen hisson wala jawab hamesha poore number lata hai."]},
]

# ---- Category B: Study tips / how-to (15) ----
POSTS += [
{"slug":"how-to-get-a-plus-sindh-board-exams","title":"How to Get A+ in Sindh Board Exams — A Practical 90-Day Plan","cat":"Study Tips","desc":"A practical 90-day plan to get A+ in Sindh Board exams. Daily routine, subject-wise strategy, past papers and revision — no shortcuts, only method.","kw":"how to get A+ in Sindh Board exams, Sindh Board A+ tips, board exam preparation","intro":"A+ is not about studying 12 hours a day. It is about studying the right things in the right order. This 90-day plan shows you exactly how to get A+ in Sindh Board exams — with a daily routine, a subject-wise strategy, and a revision method that actually works.","points":["First 30 days: finish the syllabus. Read every chapter once and solve every exercise. No past papers yet — first the book, then the paper.","Next 30 days: past papers. Solve the last 5 years of board papers for every subject, timed, with the book closed. Mark yourself honestly.","Last 30 days: revision only. Re-read your notes, re-solve the questions you got wrong, and take one full mock paper per week.","Daily routine: 3 hours in the morning (hard subjects: Math, Physics), 2 hours in the evening (theory: Islamiat, Urdu, English). Morning is for solving, evening is for reading.","The one habit that separates A+ students: they write. They do not just read. Every day, write at least one answer from memory. Writing is what the exam checks."]},
{"slug":"how-to-memorize-quran-surahs-for-exam","title":"How to Memorise Quran Surahs for Exams — 5 Easy Methods","cat":"Study Tips","desc":"5 easy methods to memorise Quran Surahs for school exams. Daily repetition, meaning-first learning and audio revision that actually sticks.","kw":"how to memorise Quran Surahs for exam, Quran memorisation tips students","intro":"Memorising a Surah for the exam is not about repeating it 100 times in one sitting. It is about repeating it a few times every day, with understanding. These five methods help students memorise Surahs faster — and remember them on exam day.","points":["Method 1 — One Ayat a day: learn one Ayat per day, perfectly, then add the next. Ten days, ten Ayaat, permanently remembered.","Method 2 — Meaning first: read the translation before memorising. When you know what the Ayat means, the words stick twice as fast.","Method 3 — Listen and repeat: play the Surah audio 3 times, then recite along. Hearing is half of memorising.","Method 4 — Write it once: after memorising, write the Surah from memory. Writing finds the gaps that speaking hides.","Method 5 — Teach it: recite the Surah to a parent or friend. Teaching is the final test of memorisation."]},
{"slug":"how-to-write-perfect-answer-sindh-board","title":"How to Write the Perfect Answer in Sindh Board Exams","cat":"Study Tips","desc":"Learn the exact answer format Sindh Board examiners want: headings, points, references and presentation that earn full marks.","kw":"how to write perfect answer Sindh Board, board exam answer writing tips","intro":"Two students can know the same answer — one gets full marks, the other gets half. The difference is not knowledge, it is presentation. This guide teaches the exact answer format Sindh Board examiners want.","points":["Start every answer with a definition or introduction line. Never start mid-topic. The first line tells the examiner you understand the question.","Use headings and points, not one long paragraph. Examiners mark points — a wall of text hides your points.","Add one reference in every Islamiat and Pakistan Studies answer: a Quranic Ayat, a Hadith, or a date. References turn a good answer into an A-grade answer.","Leave one line between paragraphs and underline the headings. Neat presentation earns marks before the examiner reads a word.","End every long answer with a conclusion of two lines: what you proved, and what it means for daily life. A conclusion closes the answer properly."]},
{"slug":"how-to-finish-syllabus-in-30-days","title":"How to Finish the Full Syllabus in 30 Days (Without Panic)","cat":"Study Tips","desc":"A realistic 30-day syllabus completion plan for Sindh Board students. Daily targets, subject rotation and the 80/20 rule for exams.","kw":"how to finish syllabus in 30 days, syllabus completion plan Sindh Board","intro":"Thirty days is enough to finish the syllabus — if you stop trying to study everything equally. This plan uses the 80/20 rule: 80% of marks come from 20% of the syllabus. Finish that 20% first, then the rest.","points":["Day 1: list every chapter of every subject. Mark each chapter: easy, medium, hard. You cannot plan what you have not listed.","Days 2-20: two chapters a day — one hard in the morning, one easy in the evening. Hard in the morning because the mind is fresh.","Days 21-25: past papers only. Solve one paper per subject and find your weak chapters. Weak chapters get the last revision.","Days 26-30: revision of weak chapters + notes only. No new topics in the last five days — new topics in the last days create panic.","The rule that makes it work: phone off during study blocks. Two focused hours beat six distracted hours."]},
{"slug":"how-to-study-islamiat-effectively","title":"How to Study Islamiat Effectively — Notes, Memorisation & Answers","cat":"Study Tips","desc":"The best way to study Islamiat: translation-first learning, daily revision, and answer-writing practice that turns knowledge into marks.","kw":"how to study Islamiat effectively, Islamiat study tips","intro":"Islamiat is the easiest subject to score full marks in — and the easiest to lose marks in by writing careless answers. This guide shows how to study Islamiat effectively: the right order, the right notes, and the right answer format.","points":["Always study in this order: translation, then tashreeh, then questions. Translation first — without it, the tashreeh has no base.","Make a one-page summary per chapter: 5 key points, 2 references, 1 example. One page per chapter is all you need for revision.","Memorise the Arabic of key Ayaat and Ahadith. Even two lines of Arabic in an answer show the examiner you studied from the source.","Practise writing one long answer per day from memory. Islamiat is a writing subject — reading alone never prepares you for it.","Revise Islamiat every Friday. Weekly revision keeps the Ayaat fresh — monthly revision lets them fade."]},
{"slug":"how-to-improve-handwriting-board-exams","title":"How to Improve Handwriting for Board Exams — 10-Minute Daily Drill","cat":"Study Tips","desc":"Improve handwriting for board exams with a 10-minute daily drill. Legible writing earns marks — messy writing loses them.","kw":"how to improve handwriting board exams, handwriting tips students","intro":"Examiners are human. If they cannot read your answer, they cannot give you marks — even if the answer is correct. This 10-minute daily drill improves handwriting fast, without any special copybooks.","points":["Write slowly for 10 minutes a day. Speed comes after clarity. Fast and unreadable is worse than slow and clear.","Keep letters the same size and words on the line. The two biggest handwriting problems are floating words and mixed sizes.","Leave a finger-width gap between words. Crowded words are the top reason examiners misread answers.","Use the same pen for the whole paper. Changing pens changes your handwriting rhythm.","Practise by copying one paragraph from your textbook daily. Copying trains the hand better than free writing."]},
{"slug":"how-to-manage-time-during-exams","title":"How to Manage Time During Exams — The 3-Hour Paper Plan","cat":"Study Tips","desc":"A simple time plan for 3-hour board papers: how long per section, when to skip, and how to finish with 15 minutes to spare.","kw":"how to manage time during exams, exam time management tips","intro":"Most students who fail to finish the paper know the answers — they just run out of time. This 3-hour paper plan fixes that: a fixed time per section, a rule for hard questions, and 15 minutes saved for checking.","points":["Before writing: spend 5 minutes reading the whole paper and marking the questions you will attempt. Five minutes of planning saves thirty minutes of panic.","Divide the paper by marks: a 10-mark question gets 20 minutes, a 5-mark question gets 10 minutes. Time follows marks, not feelings.","If a question takes more than its time, skip it and move on. A skipped question costs one question; a stuck question costs the whole paper.","Keep 15 minutes at the end for checking: spelling, question numbers, and missed parts. Most students lose marks on parts they forgot to answer.","Never leave a question blank. A half answer can earn half marks; a blank earns zero."]},
{"slug":"how-to-prepare-mcqs-sindh-board","title":"How to Prepare MCQs for Sindh Board — Score 100% in Objective Section","cat":"Study Tips","desc":"MCQ preparation for Sindh Board: how to practise, eliminate wrong options, and avoid the traps that cost marks.","kw":"how to prepare MCQs Sindh Board, MCQ tips board exams","intro":"MCQs look easy, but one careless minute can cost five marks. This guide shows how to prepare MCQs for Sindh Board — and how to solve them in the exam without falling into the usual traps.","points":["Prepare MCQs from the textbook, not from guides. Board MCQs come from textbook lines — read every chapter's bold words and definitions.","Practise 50 MCQs per subject per week from past papers. Past paper MCQs repeat more than any other question type.","In the exam, read all four options before choosing. The first option that looks right is often the trap.","Eliminate two wrong options first, then choose between the remaining two. Elimination turns guessing into reasoning.","Never change your first answer unless you are sure. Research shows the first answer is right more often than the changed one."]},
{"slug":"how-to-revise-before-exam-night","title":"How to Revise the Night Before the Exam — Without Fear","cat":"Study Tips","desc":"The night-before-exam revision method: what to read, what to skip, when to sleep, and how to walk in calm.","kw":"how to revise before exam night, night before exam tips","intro":"The night before the exam is not for learning new things. It is for making what you already know fresh and calm. This method shows exactly what to revise the night before — and when to stop and sleep.","points":["Revise only your one-page summaries and the questions you got wrong before. New topics the night before create fear, not marks.","Stop studying by 10 pm. A rested brain remembers more than a tired brain that studied till 2 am.","Pack everything before sleeping: admit card, pens, geometry box, water. Morning panic comes from unprepared bags.","Read one easy chapter before bed — something you know well. Ending the day with success builds confidence.","In the morning, eat breakfast and reach the centre early. A calm start is worth five marks."]},
{"slug":"how-to-make-notes-from-stbb-books","title":"How to Make Notes from Sindh Textbook Board Books — The One-Page Method","cat":"Study Tips","desc":"Make your own notes from Sindh Textbook Board books with the one-page method: headings, points, references and examples on a single page per chapter.","kw":"how to make notes from Sindh Textbook Board books, notes making method students","intro":"Good notes are not a copy of the book — they are the book squeezed into one page. This one-page method shows how to make notes from Sindh Textbook Board books that you can actually revise the night before the exam.","points":["One chapter = one page. If your notes are longer than the chapter, they are not notes — they are a second book.","Use this layout: title at top, 5 key points in the middle, 2 references at the bottom, 1 example in the corner. Same layout every time.","Write notes in your own words. Copied notes are forgotten; your own words are remembered.","Use colours sparingly: one colour for headings, one for references. Too many colours turn notes into decoration.","Revise from your notes, not from the book. If your notes cannot answer a past paper question, add one line — then they can."]},
{"slug":"how-to-learn-urdu-grammar-fast","title":"How to Learn Urdu Grammar Fast — 15 Minutes a Day","cat":"Study Tips","desc":"Learn Urdu grammar fast with 15 minutes daily practice. Ism, fail, harf, wahid-jama and jumla — the grammar that actually comes in exams.","kw":"how to learn Urdu grammar fast, Urdu grammar tips","intro":"Urdu grammar feels hard because students try to learn it all at once. Fifteen minutes a day, one topic at a time, makes it easy. This plan covers the grammar that actually comes in Sindh Board exams.","points":["Week 1: Ism, Fail, Harf. Learn one per day with 5 examples each. Three days, three concepts, fifteen examples.","Week 2: Wahid-Jama and Muzakkar-Muannas. Make a table of 20 words and convert each. Tables are faster than rules.","Week 3: Jumla — Ismia and Failia. Write 5 of each daily from your textbook lessons.","Week 4: Past paper grammar questions only. Grammar from past papers is the grammar that comes again.","The golden rule: never learn a rule without an example. One example teaches more than ten rules."]},
{"slug":"how-to-solve-math-word-problems","title":"How to Solve Math Word Problems — A 4-Step Method That Works","cat":"Study Tips","desc":"Solve any Math word problem with 4 steps: understand, plan, solve, check. With worked examples from Sindh Textbook Board books.","kw":"how to solve Math word problems, word problems method","intro":"Word problems scare students because they mix reading and maths. This 4-step method separates the two — first read, then solve — and makes every word problem beatable.","points":["Step 1 — Understand: read the problem twice. Underline the numbers and the question. What is given? What is asked?","Step 2 — Plan: choose the operation or formula. If it says 'total', it is addition. If it says 'left', it is subtraction. Words hint the operation.","Step 3 — Solve: write the equation, then solve step by step. One step per line — never do two steps in your head.","Step 4 — Check: put the answer back in the problem. Does it make sense? If a boy's age comes out as 200, the answer is wrong."]},
{"slug":"how-to-remember-history-dates","title":"How to Remember History Dates — Timeline, Story & Link Method","cat":"Study Tips","desc":"Remember history dates easily with the timeline, story and link method. No rote memorisation — just stories that stick.","kw":"how to remember history dates, history dates memorisation","intro":"History dates feel impossible because students try to memorise numbers alone. Numbers alone are forgotten. Numbers inside a story are remembered. This method turns dates into stories.","points":["Draw a timeline for every chapter. Put the events in order on one line. Order is remembered before dates.","Link each date to a story: 1947 — Pakistan's birth. 1971 — separation. Stories hold dates like hooks hold coats.","Group dates by decade: 1940s, 1950s, 1960s. Groups are easier to recall than a random list.","Test yourself backwards: from the last event to the first. Backwards testing proves real memory, not just sequence memory.","Revise the timeline every Sunday. Weekly revision keeps the whole timeline alive."]},
{"slug":"how-to-score-full-marks-islamiat","title":"How to Score Full Marks in Islamiat — The Examiner's Checklist","cat":"Study Tips","desc":"The examiner's checklist for full marks in Islamiat: translation, references, structure, examples and presentation.","kw":"how to score full marks Islamiat, Islamiat full marks tips","intro":"Full marks in Islamiat are not luck — they follow a checklist. Examiners look for five things in every answer. This guide gives you that checklist so you can write answers that leave nothing for the examiner to cut.","points":["Checklist item 1: correct translation of every Ayat and Hadith. Translation is the base mark — get it right first.","Checklist item 2: one reference per answer. A Quranic Ayat or a Hadith reference proves the answer comes from the source.","Checklist item 3: structure — definition, explanation, example, conclusion. Four parts, every long answer.","Checklist item 4: one daily-life example. Islamiat is about life — an answer without a life example feels incomplete.","Checklist item 5: neat presentation — headings underlined, one line between paragraphs, Arabic written correctly."]},
{"slug":"how-to-avoid-common-exam-mistakes","title":"10 Common Exam Mistakes That Cost Marks (And How to Avoid Them)","cat":"Study Tips","desc":"The 10 most common exam mistakes in Sindh Board — wrong question numbers, blank questions, unreadable writing — and how to avoid each one.","kw":"common exam mistakes, exam mistakes to avoid Sindh Board","intro":"Every year, thousands of marks are lost not to ignorance but to careless mistakes. These ten mistakes are the most common in Sindh Board exams — and every one of them is avoidable.","points":["Mistake 1: wrong question number. Always write the question number before the answer — and check it twice.","Mistake 2: leaving questions blank. A half answer earns half marks; a blank earns zero. Always write something.","Mistake 3: answering only part of the question. Read the question twice — many questions have two parts.","Mistake 4: unreadable handwriting. If the examiner cannot read it, it is wrong — even if it is right.","Mistake 5: no headings in long answers. Headings guide the examiner's eyes to your points.","Mistake 6: forgetting units in Math and Science. A number without a unit is an incomplete answer.","Mistake 7: spending too long on one question. Time follows marks — a 5-mark question never deserves 30 minutes.","Mistake 8: not reading the paper first. Five minutes of reading saves thirty minutes of regret.","Mistake 9: changing answers at the last minute. Your first answer is usually right — change it only with proof.","Mistake 10: skipping revision time. Save 15 minutes to check — most lost marks are found in checking."]},
]

# ---- Category C: Board news / syllabus (10) ----
POSTS += [
{"slug":"sindh-board-class-9-syllabus-2026","title":"Sindh Board Class 9 Syllabus 2026 — All Subjects (Complete Guide)","cat":"Board & Syllabus","desc":"Complete Sindh Board Class 9 syllabus 2026 for all subjects. Sindh Textbook Board books, paper pattern and chapter list for Science and Computer Science groups.","kw":"Sindh Board Class 9 syllabus 2026, Class 9 syllabus Sindh Board","intro":"Class 9 is the first board class, and students who start with the full syllabus in front of them always do better than those who study blind. This guide gives the complete Sindh Board Class 9 syllabus 2026 — every subject, every book, and the paper pattern for each.","points":["Compulsory subjects: Urdu, English, Islamiat, Pakistan Studies, Mathematics. Every student takes these five, whichever group they choose.","Science group: Physics, Chemistry, Biology. Computer Science group: Physics, Chemistry, Computer Science. Choose the group by interest, not by friends.","Islamiat syllabus: Quran (translation + tashreeh of selected Ayaat), Hadith (selected Ahadith), Beliefs, Worship, Seerat, Akhlaq, and Muslim Personalities.","Urdu and English syllabus: lessons, poems, grammar, comprehension, letters and essays. Grammar and writing together carry nearly half the marks.","The smartest start: download the Sindh Textbook Board books, list every chapter, and tick chapters off as you finish them. A ticked list is the best motivation."]},
{"slug":"sindh-board-class-10-syllabus-2026","title":"Sindh Board Class 10 Syllabus 2026 — All Subjects (Complete Guide)","cat":"Board & Syllabus","desc":"Complete Sindh Board Class 10 syllabus 2026. All subjects, Sindh Textbook Board books and paper patterns for Science and Computer Science groups.","kw":"Sindh Board Class 10 syllabus 2026, Class 10 syllabus Sindh Board","intro":"Class 10 is the Matric year — the syllabus you finish here decides your board result. This guide lists the complete Sindh Board Class 10 syllabus 2026, subject by subject, with the paper pattern and the chapters that carry the most marks.","points":["Compulsory subjects: Urdu, English, Islamiat, Pakistan Studies, Mathematics. These five are common to both groups.","Science group: Physics, Chemistry, Biology. Computer Science group: Physics, Chemistry, Computer Science.","Islamiat in Class 10 goes deeper than Class 9: more Ayaat, more Ahadith, and longer Seerat and Akhlaq questions. Start Islamiat early — it is the easiest A+ subject.","Physics and Chemistry papers split into theory and numericals. Prepare both — students who only read theory fail the numericals.","The 10th syllabus repeats Class 9 concepts at a higher level. If a Class 9 chapter is weak, revise it before starting the Class 10 version."]},
{"slug":"sindh-board-exam-dates-2026-class-9-10","title":"Sindh Board Exam Dates 2026 — Class 9 & 10 (Expected Schedule)","cat":"Board & Syllabus","desc":"Expected Sindh Board exam dates 2026 for Class 9 and 10. SSC Part I & II schedule for Karachi, Hyderabad, Sukkur, Larkana and Mirpurkhas boards.","kw":"Sindh Board exam dates 2026 Class 9 10, SSC exam dates Sindh 2026","intro":"Every year, students ask the same question: when will the exams start? This page gives the expected Sindh Board exam dates 2026 for Class 9 and 10, based on the official board calendar pattern — plus how to plan your preparation around them.","points":["Class 10 (SSC Part II) exams usually start first, in March or April, followed by Class 9 (SSC Part I). The gap between the two is usually two to three weeks.","Each board — Karachi, Hyderabad, Sukkur, Larkana, Mirpurkhas — announces its own date sheet. Check your own board's website; dates differ by a few days.","Date sheets usually arrive 3-4 weeks before the first paper. That is the time to switch from learning to revision — no new topics after the date sheet.","Plan backwards from the expected first paper: 90 days before, finish the syllabus; 30 days before, start past papers; 7 days before, revise only notes.","Always confirm dates on your board's official website. This page gives the expected schedule; the board's notice is final."]},
{"slug":"sindh-board-paper-pattern-class-9-10","title":"Sindh Board Paper Pattern Class 9 & 10 — Marks, Sections & MCQs","cat":"Board & Syllabus","desc":"Sindh Board paper pattern for Class 9 and 10. Section-wise marks, MCQs, short and long questions for every subject.","kw":"Sindh Board paper pattern Class 9 10, SSC paper pattern Sindh","intro":"Students who know the paper pattern never get surprised in the exam hall. This guide explains the Sindh Board paper pattern for Class 9 and 10 — how many marks, how many sections, and how much time each section deserves.","points":["Most papers have three sections: Section A — MCQs (objective), Section B — Short Questions, Section C — Long Questions. MCQs are usually 10-20% of the paper.","MCQs: one mark each, no negative marking. Attempt all — a guess can earn a mark, a blank never does.","Short questions: 2-4 marks each. Answer in 3-5 lines. Short means short — long answers here waste time.","Long questions: 7-10 marks each. Answer with headings, points and a conclusion. Long questions carry the most marks per question.","Time rule: spend marks-proportional time. A 10-mark question deserves twice the time of a 5-mark question — never more."]},
{"slug":"sindh-board-class-8-syllabus-2026","title":"Sindh Board Class 8 Syllabus 2026 — All Subjects (Sindh Textbook Board Books)","cat":"Board & Syllabus","desc":"Complete Sindh Board Class 8 syllabus 2026. All Sindh Textbook Board books and chapter lists for Class 8 students and teachers.","kw":"Sindh Board Class 8 syllabus 2026, Class 8 syllabus Sindh Board","intro":"Class 8 is the last year before board classes — the year to build strong foundations. This guide lists the complete Sindh Board Class 8 syllabus 2026 with Sindh Textbook Board books for every subject.","points":["Core subjects: Sindhi, Urdu, English, Mathematics, Science, Islamiat, Social Studies. Plus Arabic in many schools.","Islamiat syllabus: Quran (Nazra + Hifz), Beliefs and Worship, Seerat, Akhlaq, and Muslim Personalities.","Science in Class 8 introduces Physics, Chemistry and Biology concepts. The students who master Class 8 Science find Class 9 Science easy.","Social Studies covers geography, history and civics — the base for Class 9-10 Pakistan Studies.","Class 8 exams are school-based, but study them like board exams. The habits you build in Class 8 decide your Class 9 result."]},
{"slug":"stbb-new-books-2026-changes","title":"Sindh Textbook Board New Books 2026 — What Changed in the Sindh Textbooks?","cat":"Board & Syllabus","desc":"What changed in Sindh Textbook Board new books 2026? Updated chapters, new exercises and what students and teachers need to know.","kw":"Sindh Textbook Board new books 2026, Sindh textbook changes 2026","intro":"Every few years, the Sindh Textbook Board updates its books — new chapters, revised exercises, and sometimes a new paper pattern. This page summarises the Sindh Textbook Board new books 2026 changes and what they mean for students.","points":["Updated exercises: several chapters now have more application-based questions — questions that ask 'what would you do?' instead of only 'what is it?'","New chapters added in some subjects reflect current topics. Always check your book's table of contents against last year's — do not study from old guides alone.","Some books have new diagrams and maps. Diagrams from the new book are the ones the examiner expects — learn them, not old ones.","Solved exercises on this site follow the latest Sindh Textbook Board books. If your book differs, check the chapter title, not the chapter number — numbers sometimes shift.","Teachers: compare the old and new book side by side before teaching. One changed exercise can change the whole lesson plan."]},
{"slug":"bise-hyderabad-karachi-sukkur-board-dates","title":"BISE Hyderabad, Karachi, Sukkur, Larkana & Mirpurkhas — Board Exam Guide","cat":"Board & Syllabus","desc":"Guide to Sindh's five boards: BISE Hyderabad, Karachi, Sukkur, Larkana and Mirpurkhas. Date sheets, roll number slips and result checking.","kw":"BISE Hyderabad Karachi Sukkur board dates, Sindh boards exam guide","intro":"Sindh has five boards of intermediate and secondary education: Karachi, Hyderabad, Sukkur, Larkana and Mirpurkhas. Each board runs its own exams, date sheets and results. This guide explains how all five work — and where to find your board's notices.","points":["Your board is decided by your school's district. Karachi schools fall under BSEK Karachi; Hyderabad district under BISE Hyderabad, and so on.","Date sheets appear on each board's official website and in schools. The date sheet in your school is the final one — follow it.","Roll number slips come through your school for regular students, and by post or online for private students. Check your slip's centre and timing a day early.","Results are announced on each board's website. Keep your roll number safe — you need it to check the result.","If you find a mistake in your slip (name, subjects, photo), report it to your school immediately. Mistakes fixed early cost nothing; mistakes fixed late cost months."]},
{"slug":"sindh-board-result-2026-check-online","title":"Sindh Board Result 2026 — How to Check Online (All Boards)","cat":"Board & Syllabus","desc":"How to check Sindh Board result 2026 online for Class 9, 10, 11, 12. Step-by-step for Karachi, Hyderabad, Sukkur, Larkana, Mirpurkhas.","kw":"Sindh Board result 2026 check online, BISE result Sindh","intro":"Result day is stressful enough without confusion about where to check. This guide shows how to check your Sindh Board result 2026 online — for Class 9, 10, 11 and 12 — on any of Sindh's five boards.","points":["Step 1: go to your own board's official website. Each board has its own result page — the wrong board's site will not show your result.","Step 2: select your class (SSC Part I, SSC Part II, HSSC Part I, HSSC Part II) and enter your roll number exactly as printed on your slip.","Step 3: if the website is slow on result day, wait and retry. Thousands of students check at once — slowness is normal, not a failed result.","Step 4: save or print your result card. The online result is provisional — the original marksheet comes from your school later.","If your result shows 'absent' or a subject is missing, contact your school the same day. Early complaints are resolved fastest."]},
{"slug":"stbb-free-textbooks-how-to-get","title":"Sindh Textbook Board Free Textbooks — How to Get Free Sindh Board Books","cat":"Board & Syllabus","desc":"How to get Sindh Textbook Board free textbooks in Sindh. Government free book scheme, school distribution and free preview.","kw":"Sindh Textbook Board free textbooks, free Sindh Board books, Sindh free books scheme","intro":"The Sindh government provides free Sindh Textbook Board textbooks to students of government schools. This guide explains how the free book scheme works, how to get your books, and where to download free PDFs if your books are delayed.","points":["Government school students receive free Sindh Textbook Board books at the start of the session, distributed through their school. Ask your class teacher if books are delayed.","Private school students usually buy books from the market. Check the Sindh Textbook Board book list for your class before buying — buy the latest edition.","If a book is out of stock, use the free official PDF from the Sindh Textbook Board eBooks portal while you wait. Never let a missing book stop your studies.","Keep your books covered and clean. Free books are government property — a well-kept book lasts the full year and can help the next student.","Lost a book? Ask your school first — many schools keep spare copies. Otherwise, the Sindh Textbook Board portal PDF is your free backup."]},
{"slug":"class-9-10-grading-system-sindh-board","title":"Class 9 & 10 Grading System — Sindh Board Marks, Grades & GPA","cat":"Board & Syllabus","desc":"Sindh Board Class 9 and 10 grading system explained. Marks, grades, GPA and division — how your Matric result is calculated.","kw":"Class 9 10 grading system Sindh Board, Sindh Board grades GPA","intro":"Your Matric result is not just a number — it is a grade, a division, and sometimes a GPA. This guide explains the Sindh Board Class 9 and 10 grading system in plain language, so you know exactly what your marks mean.","points":["Each subject carries marks as per the paper pattern — usually 75 or 100. Your total is the sum of all subjects across Class 9 and 10.","Grades run from A+ down to E. A+ is 80% and above; A is 70-79%; B is 60-69%; C is 50-59%; D is 40-49%; below 40% is fail in most subjects.","Division: First Division is 60% and above; Second Division is 45-59%; Third Division is 33-44%. Divisions matter for college admission.","GPA (where used) is calculated from grade points, not raw marks. An A+ in a subject gives the highest grade point.","The Matric result combines Class 9 and Class 10. A weak Class 9 can be recovered in Class 10 — but only if you treat Class 10 as a full year, not a half year."]},
]
# ---- Category D: Subject-specific (4) ----
POSTS += [
{"slug":"class-9-islamiat-important-questions","title":"Class 9 Islamiat Important Questions — Most Repeated Board Questions","cat":"Subject Guides","desc":"Most repeated Class 9 Islamiat important questions for Sindh Board. Chapter-wise important questions with answer hints.","kw":"Class 9 Islamiat important questions, Class 9 Islamiat guess paper","intro":"Board papers repeat questions. These Class 9 Islamiat important questions are the most repeated ones from past Sindh Board papers — chapter by chapter, with short answer hints so you can prepare them properly.","points":["Quran section: translation and tashreeh of the selected Ayaat — especially the Ayaat on Tauheed, Risalat and Jihad. Learn every selected Ayat's translation.","Hadith section: translation and tashreeh of the selected Ahadith, especially the Hadith on knowledge (Talab-ul-Ilm) and on responsibility (Kullukum Ra'in).","Beliefs: Tauheed ki taqazain and Aqeeda-e-Risalat ki zaroorat — these two questions come almost every year.","Worship: Ibadat ki ahmiyat aur Jihad ki aqsaam. Jihad ke question mein hamesha difai aur amali pehlu likhain.","Seerat and Akhlaq: Hijrat-e-Madina, Ghazwat, Ilm ki ahmiyat, Ehtram-e-Insaniyat. Har ek ke liye ek khaka yaad karain."]},
{"slug":"quran-translation-class-9-exam-guide","title":"Quran Translation for Class 9 Exams — How to Learn & Write It","cat":"Subject Guides","desc":"How to learn Quran translation for Class 9 exams. Word-by-word method, tashreeh format and the answers examiners reward.","kw":"Quran translation Class 9 exam, Quran translation learning method","intro":"Quran translation questions carry the most marks in the Islamiat paper — and they are the easiest marks to earn if you learn the right method. This guide shows how to learn and write Quran translation for Class 9 exams.","points":["Learn word by word first. Know the meaning of each Arabic word before the full sentence. Word meanings make the sentence easy.","Write the translation in your own clear language. The examiner checks meaning, not memorised wording — clear meaning earns full marks.","Tashreeh format: Ayat ka pas-e-manzar (one line), tarjuma (two lines), tashreeh (four lines), sabaq (one line). Same format every time.","Revise translation by writing, not by reading. Write each Ayat's translation from memory once a week.","The most common mistake: skipping the tashreeh. Translation alone gets half marks — translation plus tashreeh gets full marks."]},
{"slug":"seerat-un-nabi-important-topics-class-9","title":"Seerat-un-Nabi Important Topics for Class 9 — Events, Dates & Lessons","cat":"Subject Guides","desc":"Seerat-un-Nabi important topics for Class 9 Islamiat. Key events, dates, lessons and exam answers in one guide.","kw":"Seerat-un-Nabi important topics Class 9, Seerat questions Class 9","intro":"Seerat questions in Class 9 ask for events, dates and lessons. This guide lists the important Seerat topics — with the event, the date, and the lesson — so you can answer any Seerat question completely.","points":["Baasat-e-Nabvi: the first revelation in Ghar-e-Hira, 610 CE. Lesson: the mission of Islam began with reading and learning.","Dawat-o-Tableegh: secret then open preaching. Lesson: patience in the face of opposition.","Hijrat-e-Madina: 622 CE, the turning point. Lesson: sacrifice for the faith and the building of the first Muslim community.","Ghazwat: Badr, Uhud, Khandaq. For each: year, reason, result. Learn the table, not separate stories.","Khasail-o-Shamail: the Prophet's (PBUH) character — mercy, honesty, humility. Every quality needs one event as proof."]},
{"slug":"akhlaq-adab-important-questions-class-6-8","title":"Akhlaq aur Adab Important Questions — Class 6, 7 & 8 (Sindh Board)","cat":"Subject Guides","desc":"Akhlaq aur Adab important questions for Class 6, 7 and 8. Short answers on good manners, rights and character for Sindh Board.","kw":"Akhlaq aur Adab important questions, Class 6 8 Akhlaq notes","intro":"Akhlaq aur Adab questions come in every class from 6 to 8 — and they are the easiest marks in the paper if you answer with examples. This guide lists the important Akhlaq questions for Classes 6, 7 and 8 with the answer style that earns full marks.","points":["Taharat aur Pakeezgi: definition + two examples (wudu, clean clothes). Two examples are enough for junior classes.","Sadaqat aur Amanat: definition + one story + one home example. Story plus home example is the perfect junior answer.","Huqooq-ul-Ibad: parents, teachers, neighbours, orphans. For each person: one right, one duty. Right plus duty is the full answer.","Ehsan aur Iesar: define in one line, then give one example of helping someone without expecting a reward.","Har jawab ke aakhir mein ek jumla likhain: 'Is se main ye seekhta hoon ke...' — ye jumla jawab ko mukammal karta hai."]},
]

assert len(POSTS) == 45, f"Expected 45 posts, got {len(POSTS)}"
BASE_POSTS = list(POSTS)

# Daily engine extras: gen/extra_posts.json (appended by gen/build_batch.py).
# Kept separate so the original 50 posts are never edited by daily runs.
def _load_extra_posts():
    extra_path = os.path.join(SITE_DIR, "gen", "extra_posts.json")
    if not os.path.exists(extra_path):
        return []
    try:
        with open(extra_path, encoding="utf-8") as f:
            data = json.load(f)
    except Exception:
        return []
    seen = {p["slug"] for p in BASE_POSTS}
    out = []
    for p in data:
        if p.get("slug") and p["slug"] not in seen:
            seen.add(p["slug"])
            out.append(p)
    return out

POSTS = BASE_POSTS + _load_extra_posts()


# ---------------- Generator ----------------

def esc(s):
    return html.escape(s, quote=True)

def related_links(post, all_posts):
    same = [p for p in all_posts if p["cat"] == post["cat"] and p["slug"] != post["slug"]][:3]
    others = [p for p in all_posts if p["cat"] != post["cat"]][:2]
    out = ""
    for p in same + others:
        out += f'<li><a href="/blog/{esc(p["slug"])}.html">{esc(p["title"])}</a></li>\n'
    return out

def _md_links(s):
    """Convert [text](/path) markdown links to <a> tags (after escaping)."""
    import re
    return re.sub(r"\[([^\]]+)\]\((/[^)\s]+)\)", r'<a href="\2">\1</a>', s)

def fmt(s):
    return _md_links(esc(s or ""))

def _count_words(p):
    parts = [p.get("intro", ""), p.get("desc", "")]
    for s in p.get("sections", []):
        parts.append(s.get("h2", ""))
        parts.extend(s.get("paras", []))
        parts.extend(s.get("bullets", []))
    parts.extend(p.get("points", []))
    for f in p.get("faqs", []):
        parts.append(f.get("q", ""))
        parts.append(f.get("a", ""))
    return max(1, len(" ".join(parts).split()))

def _section_html(s):
    h = f'<section><h2>{esc(s["h2"])}</h2>\n'
    for para in s.get("paras", []):
        h += f"<p>{fmt(para)}</p>\n"
    if s.get("bullets"):
        h += "<ul class=\"key-points\">" + "".join(f"<li>{fmt(b)}</li>\n" for b in s["bullets"]) + "</ul>"
    dg = s.get("diagram")
    if dg:
        h += (f'<figure class="diagram"><img src="{esc(dg["src"])}" alt="{esc(dg.get("alt", ""))}" loading="lazy">'
              f'<figcaption>{esc(dg.get("caption", ""))}</figcaption></figure>\n')
    h += "</section>\n"
    return h

def post_html(post, idx, all_posts):
    d = post
    n = idx + 1
    # Legacy posts keep the original fixed meta line (byte-identical output).
    # New posts (with sections) get a real computed word count.
    if d.get("sections"):
        words = _count_words(d)
        read_min = max(1, round(words / 200))
    else:
        words = 650
        read_min = 4
    # FAQs: per-post FAQs for new posts, generic 3 for legacy posts.
    if d.get("faqs"):
        faqs = [{"q": f["q"], "a": f["a"]} for f in d["faqs"]]
    else:
        faqs = [
            {"q": f"What is covered in {d['title'].split('—')[0].strip()}?",
             "a": f"This guide covers the full {d['title'].split('—')[0].strip()} with {d['cat'].lower()} focus: key concepts, worked answers, and exam-ready format. Use it with your Sindh Textbook Board textbook and the free solved notes on this site."},
            {"q": "Are these notes free?",
             "a": "Yes. All blog guides on this site are free to read, and solved notes are free to preview on this website. Solved notes are completely free to read on this website. No download needed, no payment, no sign-up."},
            {"q": "How should I use this guide before the exam?",
             "a": "Read it once with your textbook open, then close the book and write the key answers from memory. Re-read the parts you missed. One read + one written recall beats three passive reads."},
        ]
    faq_json = [
        {"@type": "Question", "name": f["q"], "acceptedAnswer": {"@type": "Answer", "text": f["a"]}}
        for f in faqs
    ]
    faq_html = "".join(
        f'<details{" open" if i == 0 else ""}><summary>{fmt(f["q"])}</summary><p>{fmt(f["a"])}</p></details>\n'
        for i, f in enumerate(faqs))
    og_image = f"{BASE}{d['thumb']}" if d.get("thumb") else f"{BASE}/assets/images/og.svg"
    if d.get("thumb"):
        hero_html = (f'<img class="post-thumb" src="{esc(d["thumb"])}" alt="{esc(d["title"])}" '
                     f'width="1200" height="630">')
    else:
        hero_html = (f'<div class="post-hero" role="img" aria-label="Illustration for this article">'
                     f'<span class="post-hero-num">{n:02d}</span><span class="post-hero-cat">{esc(d["cat"])}</span></div>')
    # Middle content: new posts use their own sections; legacy posts keep the fixed template.
    if d.get("sections"):
        # Strip-guard (2026-11-04): never render a Muse / invite-code section,
        # even if a future data batch reintroduces one.
        _secs_html = []
        for _s in d["sections"]:
            _sh = _section_html(_s)
            if "LTGSWD" in _sh or "AI Help: Muse AI" in _sh:
                continue
            _secs_html.append(_sh)
        middle_html = "".join(_secs_html)
        if d.get("points"):
            middle_html += (f'<section><h2>{len(d["points"])} key points you must know</h2>'
                            f'<ul class="key-points">' + "".join(f"<li>{fmt(p)}</li>\n" for p in d["points"]) + "</ul></section>\n")
    else:
        points_html = "".join(f"<li>{esc(p)}</li>\n" for p in d["points"])
        middle_html = f"""<section><h2>What this guide covers</h2>
<p>Students in Sindh study from Sindh Textbook Board textbooks, but the textbook alone does not show how an answer should look in the exam. That is the gap this guide fills. Below you will find the key ideas in exam order, the mistakes to avoid, and a simple revision method you can use tonight. Keep your Sindh Textbook Board book open beside this page while you read — every section below maps to a chapter or exercise in the book.</p>
<p>If you are in a hurry, read the five key points first, then the FAQ at the end. If you have a full study session, work through the whole page and write the answers from memory at the end. Both ways work; the second way works better.</p></section>
<section><h2>5 key points you must know</h2><ul class="key-points">{points_html}</ul></section>
<section><h2>How to use this guide (step by step)</h2>
<ol class="steps">
<li><strong>Read with the book open.</strong> Match each point above to the matching chapter or exercise in your Sindh Textbook Board textbook. If a point does not match, re-read the chapter — the book is always the final source.</li>
<li><strong>Write one answer from memory.</strong> Close the book and write the most important answer in your own words. Writing reveals what you actually know.</li>
<li><strong>Check and fix.</strong> Compare your answer with the book and this guide. Add the one line you missed. That missing line is your real lesson.</li>
<li><strong>Solve a past paper question.</strong> Find one past board question on this topic and answer it timed. Past paper practice turns knowledge into marks.</li>
<li><strong>Revise after 2 days.</strong> Re-read your written answer after two days. Spaced revision — reading again after a gap — is what moves answers from short-term to long-term memory.</li>
</ol></section>
<section><h2>Common mistakes to avoid</h2>
<p>Most students lose marks on the same few mistakes: starting without reading the question twice, writing one long paragraph instead of points, skipping the reference or example, and leaving questions blank. Avoid those four and your marks rise even if your knowledge stays the same. A second common mistake is studying only from guides and never opening the textbook. Guides help you understand; the textbook is what the paper is set from. Always study both together.</p>
<p>Finally, do not leave revision to the last night. The night before the exam is for re-reading your notes, not for learning new chapters. Plan your revision so the last night is calm — that calm is worth marks on its own.</p></section>
"""
    ld = {"@context": "https://schema.org", "@type": "Article",
          "headline": d["title"], "description": d["desc"], "inLanguage": "en",
          "author": {"@type": "Organization", "name": "SolvedBooks.pk"},
          "publisher": {"@type": "Organization", "name": "SolvedBooks.pk"},
          "datePublished": TODAY, "dateModified": TODAY,
          "mainEntityOfPage": {"@type": "WebPage", "@id": f"{BASE}/blog/{d['slug']}.html"},
          "mainEntity": {"@type": "FAQPage", "mainEntity": faq_json}}
    return f"""<!DOCTYPE html>
<html lang="en"><head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{esc(d['title'])} | SolvedBooks.pk</title>
<meta name="description" content="{esc(d['desc'])}">
<link rel="canonical" href="{BASE}/blog/{esc(d['slug'])}.html">
<meta name="robots" content="index, follow">
<meta name="keywords" content="{esc(d['kw'])}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="SolvedBooks.pk">
<meta property="og:title" content="{esc(d['title'])}">
<meta property="og:description" content="{esc(d['desc'])}">
<meta property="og:url" content="{BASE}/blog/{esc(d['slug'])}.html">
<meta property="og:image" content="{og_image}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(d['title'])}">
<meta name="twitter:description" content="{esc(d['desc'])}">
<meta name="twitter:image" content="{og_image}">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="manifest" href="/manifest.webmanifest">
<meta name="theme-color" content="#0B6B4A">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,700;0,900;1,700&family=DM+Sans:wght@300;400;500;600;700&family=Noto+Nastaliq+Urdu:wght@400;600;700&family=Noto+Naskh+Arabic:wght@400;600;700&display=swap" rel="stylesheet"><link rel="stylesheet" href="/assets/css/style.css?v=15">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<a class="skip-link" href="#main">Skip to main content</a>
<header class="site-header"><div class="container header-inner">
<a class="logo" href="/"><img class="logo-img" src="/assets/images/logo-sm.png" alt="SolvedBooks.pk" width="52" height="52" fetchpriority="high"><span class="logo-text">SolvedBooks<em>.pk</em></span></a>
<button class="nav-toggle" id="nav-toggle" aria-label="Toggle menu" aria-expanded="false">☰</button>
<nav class="main-nav" id="main-nav" aria-label="Main navigation">
<a href="/" class="">Home</a><a href="/notes.html" class="">Notes</a><a href="/mcqs.html" class="">MCQs</a><a href="/blog/" class="active">Blog</a><a href="/audiobooks/" class="">Audio Books</a><a href="/about.html" class="">About</a><a href="/contact.html" class="">Contact</a>
</nav></div></header>
<main id="main" class="container">
<nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> / <a href="/blog/">Blog</a> / <span>{esc(d['cat'])}</span></nav>
<article class="post">
<header class="post-head">
<span class="chip">{esc(d['cat'])}</span>
<h1>{esc(d['title'])}</h1>
<p class="post-meta">By Tasleem Sanjrani · SolvedBooks.pk · {words} words · {read_min} min read</p>
{hero_html}
<p class="lead">{esc(d['intro'])}</p>
</header>
{middle_html}<section><h2>Frequently asked questions</h2>
<div class="faq">
{faq_html}</div></section>
<aside class="related"><h2>Related guides</h2><ul>{related_links(post, all_posts)}</ul></aside>
</article>
</main>
<footer class="site-footer"><div class="container footer-grid">
<div><a class="logo" href="/"><img class="logo-img" src="/assets/images/logo-sm.png" alt="SolvedBooks.pk" width="52" height="52"> SolvedBooks<em>.pk</em></a><p>Preview solved exercises from all four boards free on this website — Sindhi, Urdu, English, Arabic, Punjabi and Farsi medium. Prepared by teachers, for students.</p></div>
<div><h3>Explore</h3><ul><li><a href="/#catalogue">Solved Books</a></li><li><a href="/blog/">Blog</a></li><li><a href="/about.html">About</a></li></ul></div>
<div><h3>Help</h3><ul><li><a href="/contact.html">Contact</a></li><li><a href="/privacy.html">Privacy Policy</a></li><li><a href="/terms.html">Terms</a></li></ul></div>
</div><p class="copyright">© {TODAY[:4]} SolvedBooks.pk. Preview free on this website. Textbooks are the property of their respective boards (STBB, PCTB, BTBB, KPTBB).</p></footer>
<script src="/assets/js/main.js?v=11" defer></script>
</body></html>
"""

def blog_index_html(posts, page, total_pages):
    per = 30
    # Newest first: extras (daily posts) are appended to POSTS, so reverse.
    ordered = list(reversed(posts))
    start = (page - 1) * per
    chunk = ordered[start:start + per]
    cards = ""
    for k, p in enumerate(chunk):
        i = len(posts) - (start + k)
        cards += f"""<article class="card blog-card"><div class="card-cover"><span>{i:02d}</span><small>{esc(p['cat'])}</small></div><div class="card-body"><h2><a href="/blog/{esc(p['slug'])}.html">{esc(p['title'])}</a></h2><p>{esc(p['desc'])}</p><a class="btn small outline" href="/blog/{esc(p['slug'])}.html">Read guide →</a></div></article>\n"""
    prev_link = ""
    next_link = ""
    if page > 1:
        prev_href = "/blog/" if page == 2 else f"/blog/page-{page-1}.html"
        prev_link = f'<a class="btn outline" href="{prev_href}">← Previous</a>'
    if page < total_pages:
        next_link = f'<a class="btn outline" href="/blog/page-{page+1}.html">Next →</a>'
    # Index JSON-LD: Organization + WebSite mirror the home page's blocks;
    # Blog + ItemList describe this listing from the posts' own data only.
    index_ld = {
        "@context": "https://schema.org",
        "@graph": [
            {"@type": "Organization", "name": "SolvedBooks.pk",
             "url": f"{BASE}", "logo": f"{BASE}/assets/images/logo.png",
             "description": "Free solved exercises for Classes 1–12 — Sindh, Punjab, KPK & Balochistan boards, 574 books live in Sindhi, Urdu, English, Arabic, Punjabi & Farsi. Free PDF, no sign-up."},
            {"@type": "WebSite", "name": "SolvedBooks.pk", "url": f"{BASE}",
             "inLanguage": ["en", "sd", "ur"],
             "publisher": {"@type": "Organization", "name": "SolvedBooks.pk"},
             "potentialAction": {"@type": "SearchAction",
                                 "target": f"{BASE}/books.html?q={{search_term_string}}",
                                 "query-input": "required name=search_term_string"}},
            {"@type": "Blog", "name": "SolvedBooks.pk Blog", "url": f"{BASE}/blog/",
             "inLanguage": "en",
             "publisher": {"@type": "Organization", "name": "SolvedBooks.pk"},
             "mainEntity": {"@type": "ItemList",
                            "itemListElement": [
                                {"@type": "ListItem", "position": start + k + 1,
                                 "url": f"{BASE}/blog/{p['slug']}.html",
                                 "name": p["title"]}
                                for k, p in enumerate(chunk)]}},
        ],
    }
    index_ld_json = json.dumps(index_ld, ensure_ascii=False)
    return f"""<!DOCTYPE html>
<html lang="en"><head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Blog{"" if page == 1 else f" Page {page}"} — Solved Notes, Exam Guides & Study Tips for All 4 Boards | SolvedBooks.pk</title>
<meta name="description" content="{"" if page == 1 else f"Page {page}: "}{len(posts)} free guides for students of all 4 boards — Sindh, Punjab, KPK & Balochistan: solved exercises, syllabus, paper patterns, exam dates and study methods.">
<link rel="canonical" href="{BASE}/blog/{"" if page == 1 else f"page-{page}.html"}">
<meta name="robots" content="index, follow">
<meta property="og:type" content="website"><meta property="og:site_name" content="SolvedBooks.pk">
<meta property="og:title" content="Blog — Solved Notes & Exam Guides for All 4 Boards">
<meta property="og:description" content="{len(posts)} free guides for students of all 4 boards: solved exercises, syllabus, paper patterns and study tips.">
<meta property="og:url" content="{BASE}/blog/{"" if page == 1 else f"page-{page}.html"}"><meta property="og:image" content="{BASE}/assets/images/og.svg">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="Blog — Solved Notes & Exam Guides for All 4 Boards">
<meta name="twitter:description" content="{len(posts)} free guides for students of all 4 boards: solved exercises, syllabus, paper patterns and study tips.">
<meta name="twitter:image" content="{BASE}/assets/images/og.svg">
<script type="application/ld+json">{index_ld_json}</script>
<link rel="icon" type="image/svg+xml" href="/favicon.svg"><link rel="manifest" href="/manifest.webmanifest">
<meta name="theme-color" content="#0B6B4A"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,700;0,900;1,700&family=DM+Sans:wght@300;400;500;600;700&family=Noto+Nastaliq+Urdu:wght@400;600;700&family=Noto+Naskh+Arabic:wght@400;600;700&display=swap" rel="stylesheet"><link rel="stylesheet" href="/assets/css/style.css?v=15">
</head><body>
<a class="skip-link" href="#main">Skip to main content</a>
<header class="site-header"><div class="container header-inner">
<a class="logo" href="/"><img class="logo-img" src="/assets/images/logo-sm.png" alt="SolvedBooks.pk" width="52" height="52" fetchpriority="high"><span class="logo-text">SolvedBooks<em>.pk</em></span></a>
<button class="nav-toggle" id="nav-toggle" aria-label="Toggle menu" aria-expanded="false">☰</button>
<nav class="main-nav" id="main-nav" aria-label="Main navigation">
<a href="/" class="">Home</a><a href="/notes.html" class="">Notes</a><a href="/mcqs.html" class="">MCQs</a><a href="/blog/" class="active">Blog</a><a href="/audiobooks/" class="">Audio Books</a><a href="/about.html" class="">About</a><a href="/contact.html" class="">Contact</a>
</nav></div></header>
<main id="main" class="container">
<h1>Blog — Guides for Students of All 4 Boards</h1>
<p class="lead">{len(posts)} free guides for students of all 4 boards — Sindh, Punjab, KPK & Balochistan: solved exercises, syllabus, paper patterns, exam dates and study methods. Search below or browse by category.</p>
<div class="filters"><label>Search guides <input type="search" id="blog-search" placeholder="Search guides… e.g. Class 9 Islamiat"></label>
<label>Category <select id="blog-cat"><option value="">All categories</option><option>Solved Notes</option><option>Study Tips</option><option>Board &amp; Syllabus</option><option>Subject Guides</option></select></label></div>
<div class="grid" id="blog-grid">{cards}</div>
<nav class="pagination" aria-label="Blog pages">{prev_link}<span>Page {page} of {total_pages}</span>{next_link}</nav>
</main>
<footer class="site-footer"><div class="container footer-grid">
<div><a class="logo" href="/"><img class="logo-img" src="/assets/images/logo-sm.png" alt="SolvedBooks.pk" width="52" height="52"> SolvedBooks<em>.pk</em></a><p>Preview solved exercises from all four boards free on this website — Sindhi, Urdu, English, Arabic, Punjabi and Farsi medium. Prepared by teachers, for students.</p></div>
<div><h3>Explore</h3><ul><li><a href="/#catalogue">Solved Books</a></li><li><a href="/blog/">Blog</a></li><li><a href="/about.html">About</a></li></ul></div>
<div><h3>Help</h3><ul><li><a href="/contact.html">Contact</a></li><li><a href="/privacy.html">Privacy Policy</a></li><li><a href="/terms.html">Terms</a></li></ul></div>
</div><p class="copyright">© {TODAY[:4]} SolvedBooks.pk. Preview free on this website. Textbooks are the property of their respective boards.</p></footer>
<script src="/assets/js/main.js?v=11" defer></script>
</body></html>
"""

def main():
    blog_dir = os.path.join(SITE_DIR, "blog")
    os.makedirs(blog_dir, exist_ok=True)
    for i, p in enumerate(POSTS):
        with open(os.path.join(blog_dir, p["slug"] + ".html"), "w", encoding="utf-8") as f:
            f.write(post_html(p, i, POSTS))
    import math
    total_pages = max(1, math.ceil(len(POSTS) / 30))
    with open(os.path.join(blog_dir, "index.html"), "w", encoding="utf-8") as f:
        f.write(blog_index_html(POSTS, 1, total_pages))
    for pg in range(2, total_pages + 1):
        with open(os.path.join(blog_dir, f"page-{pg}.html"), "w", encoding="utf-8") as f:
            f.write(blog_index_html(POSTS, pg, total_pages))
    # Split sitemaps (2026-11-04): sitemap-blog.xml holds the blog index, the
    # pagination pages and the (pruned) posts only. <lastmod> is written only
    # when a post carries a real per-post date in its data — none do today, so
    # no lastmod is emitted (no fake uniform freshness date). sitemap.xml is a
    # sitemap index pointing at the books sitemap (owned by the books
    # generator — never overwritten here) and the blog sitemap, in that order.
    lines = ['<?xml version="1.0" encoding="UTF-8"?>',
             '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    lines.append(f'  <url><loc>{BASE}/blog/</loc></url>')
    for pg in range(2, total_pages + 1):
        lines.append(f'  <url><loc>{BASE}/blog/page-{pg}.html</loc></url>')
    for p in POSTS:
        real_date = p.get("date") or p.get("published") or p.get("published_at")
        if real_date:
            lines.append(f'  <url><loc>{BASE}/blog/{p["slug"]}.html</loc><lastmod>{real_date}</lastmod></url>')
        else:
            lines.append(f'  <url><loc>{BASE}/blog/{p["slug"]}.html</loc></url>')
    lines.append('</urlset>')
    with open(os.path.join(SITE_DIR, "sitemap-blog.xml"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    index_lines = ['<?xml version="1.0" encoding="UTF-8"?>',
                   '<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
                   f'  <sitemap><loc>{BASE}/sitemap-books.xml</loc></sitemap>',
                   f'  <sitemap><loc>{BASE}/sitemap-blog.xml</loc></sitemap>',
                   '</sitemapindex>']
    with open(os.path.join(SITE_DIR, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write("\n".join(index_lines) + "\n")
    print(f"Wrote {len(POSTS)} blog posts + index + page-2")

if __name__ == "__main__":
    main()
