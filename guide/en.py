# -*- coding: utf-8 -*-
import sys; import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_guide import *

b = []
b += [P('Who this is for','h1'), RULEF(),
P('You made aliyah. You work in English, your Hebrew isn\'t at working level yet, and you\'ve '
  'spent weeks applying to roles that fit you perfectly without hearing back. This guide is '
  'for you.','lead'),
P('It isn\'t a list of generic job-hunting advice. It\'s the method left over after job-hunting '
  'seriously in the Israeli market, measuring what worked and what didn\'t, and correcting '
  'along the way. It\'s written backwards: it starts from the results and explains what '
  'produced them.'),
P('Everything data-based comes from one concrete sample: around 45 sales roles posted in '
  'Israel over a week, opened and classified one by one. It\'s one person\'s experience in one '
  'sector, not a market study. But the pattern that emerged is stark enough that it\'s worth '
  'knowing before you lose another month.'),

P('The finding that changes everything','h1'), RULEF(),
P('Of those 45 roles, <b>the large majority were rejected for one reason: they required fluent '
  'or native Hebrew.</b> Not experience. Not the CV. The language.'),
P('The breakdown looked roughly like this:'),
table([['Reason for rejection','Weight'],
       ['Fluent or native Hebrew mandatory','The large majority'],
       ['Asked for more years than I had','A handful'],
       ['Outside Israel, or already closed','The rest'],
       ['Lack of relevant experience','Almost none']],
      [110*mm, 55*mm]),
box('What this means for you',
    ['If you\'ve spent months thinking "my CV isn\'t good enough," you\'re probably misdiagnosing '
     'it. What you\'re missing is Hebrew, and that completely changes what you should do with '
     'your time.','',
     'A candidate with your exact CV plus working Hebrew would have had many more of these roles '
     'available. Your ceiling is not your experience.']),

P('The six principles','h1'), RULEF(),

P('1. Filter on language before anything else','h2'),
P('This is the filter that removed most of the work in my own search. Before reading responsibilities, before '
  'thinking about the CV, before getting excited: find the language requirement.'),
P('And learn to read it properly. These are not the same:'),
B('<b>"Fluent Hebrew", "Native Hebrew", "Hebrew – must"</b> → reject, don\'t waste the time.'),
B('<b>"Hebrew – an advantage", "basic Hebrew"</b> → this works, apply.'),
B('<b>The ad written in Hebrew</b> → the job is in Hebrew whatever the language field says. '
  'An English translation existing changes nothing.'),

P('2. One CV per posting. Never a generic one','h2'),
P('This moves the needle most, and it\'s where almost everyone saves effort for the wrong '
  'reason. Keep base versions per role type and tailor each send to the actual ad: the headline '
  'mirrors their title, the summary answers their first requirement, and the bullets use their '
  'vocabulary for things you genuinely did.'),
P('<b>If the ad asks for two things, the CV covers both explicitly.</b> A "Sales & Onboarding" '
  'role needs a CV where one half is prospecting and closing, and the other is training, '
  'adoption and retention. Splitting your own experience into the two halves they asked about '
  'is the highest-return edit available.'),
P('And the reverse holds: <b>never invent.</b> Not companies, titles, dates, metrics or '
  'languages. The honest version is also the better one: five years running your own business '
  'is real full-cycle sales — cold opening, pricing, negotiating, closing, collecting — and it '
  'survives the interview. An inflated title doesn\'t.'),

P('3. Verify the role is still live','h2'),
P('Aggregators serve undated cached copies. This happened repeatedly in a single week: roles '
  'that looked open and weren\'t, links that errored when opened, ads that no longer appeared '
  'on the company\'s own site.'),
P('Before investing an hour in a tailored CV, open the original posting on the company\'s site. '
  'Thirty seconds that save you the hour.'),

P('4. Record every rejection with the exact disqualifying line','h2'),
P('Not "they wanted Hebrew." Copy the line: <i>"Fluency in Hebrew and English, written and '
  'spoken"</i>.'),
P('Two reasons. First, you don\'t re-research the same role three weeks later. Second, and far '
  'more important: <b>after twenty rejections you can count the reasons and see what is '
  'actually closing doors.</b> That count is what tells you whether your problem is language, '
  'seniority, location or sector. Without it you\'re guessing.'),

P('5. Speed matters more than you think','h2'),
P('One role that fit perfectly — few years required, native Spanish wanted, Latin American '
  'territory — appeared and disappeared in under a day.'),
P('Set job alerts on LinkedIn, Secret Tel Aviv, Glassdoor and Indeed for your target titles. '
  'They arrive by email, you scan them in two minutes each morning, and a weekly sweep becomes '
  'same-day applications. In a small market, being early is half the game.'),

P('6. Know your differentiator and search for it by name','h2'),
P('As an oleh you have something most local candidates don\'t: another native language and the '
  'cultural context that comes with it. Spanish, French, Russian, Portuguese, native English.'),
P('There are roles where that language isn\'t a bullet on the nice-to-have list: <b>it is the '
  'reason they\'re hiring.</b> Search for them explicitly: "Spanish speaker", "LATAM", "Iberia", '
  '"French desk", "Russian speaking", whichever market is yours. They\'re rare, they come and go '
  'fast, and in those you compete against very few people.'),
box('An honest caveat',
    ['This niche is small. A week of intensive searching in one sector turned up almost nothing. '
     'Don\'t build your whole strategy on it — but keep an alert running, because when one '
     'appears you\'re among the few possible candidates.']),

PageBreak(),

P('The prompts, ready to copy','h1'), RULEF(),
P('These assume you\'re using the companion tool with an AI assistant. Paste them as they are.'),

P('1. First time, to set everything up','h2'),
P('Do this once: go to claude.ai/projects, click "+ New Project", name it "Job search Israel", '
  'and paste the first box below into the Project\'s <b>instructions</b> -- not the description, '
  'which the AI cannot see. Then open a chat inside that Project and paste the second box.'),
box('Into the Project instructions',
    ['<font face="Courier">Follow the method in https://github.com/noison15/israel-job-pipeline. '
     'Interview me, keep my profile in memory, and help me find work in Israel.</font>']),
box('Into the first chat, inside that Project',
    ['<font face="Courier">Let\'s start. I don\'t code and this is my first time using an AI for '
     'this, so go step by step and ask me whenever you need something.</font>','',
     '<font face="Courier">First tell me what you can and cannot do here: can you browse the web '
     'and open job forms, or will I have to send the applications myself? Say it plainly before '
     'we begin, not halfway through.</font>','',
     '<font face="Courier">Then interview me to build my profile: contact details, education, '
     'work history, what languages I speak and at what real level, and what roles I\'m after. '
     'Ask me everything, invent nothing. Ask my permission before saving any of it. Then set up '
     'my tracker and tell me what the first step is.</font>','',
     '<font face="Courier">If something can\'t be done, tell me straight.</font>']),

P('2. Every time you want to search','h2'),
box('Copy this',
    ['<font face="Courier">Find new openings that match my profile, posted in the last 3 days. '
     'Before applying to anything, show me what passed the filter and also what you rejected, '
     'with the exact disqualifying line for each.</font>']),

P('3. When a role looks right','h2'),
box('Copy this',
    ['<font face="Courier">Apply to the one at [COMPANY]. Build a CV specific to that posting, '
     'check it is ATS-readable if you are able to, and tell me if you are not, and tell me if anything is left for me to do.</font>']),

P('4. Every 20 or 30 applications — the important one','h2'),
box('Copy this',
    ['<font face="Courier">Look at all my accumulated rejections and group them by reason. What '
     'pattern do you see? What is actually closing the most doors on me, and what should I '
     'change about my strategy?</font>','',
     'This is the question that turns a pile of rejections into useful information. It\'s the '
     'one that made me understand my problem was Hebrew, not my CV.']),

P('5. Before an interview','h2'),
box('Copy this',
    ['<font face="Courier">I have an interview at [COMPANY] for [ROLE]. Using what\'s in my '
     'tracker for that row, prepare me: the likely hard questions based on the gaps, what to '
     'ask them about compensation structure, and anything I should disclose up front.</font>']),

P('6. If something breaks','h2'),
box('Copy the error and add',
    ['<font face="Courier">This failed. Fix it.</font>','',
     'Genuinely the fastest route. You don\'t need to understand what went wrong.']),

PageBreak(),

P('Where to look','h1'), RULEF(),
table([['Source','Why','Verdict'],
       ['jobs.secrettelaviv.com',
        'Aimed at English speakers, so far more of its ads are open to you. The Hebrew level is '
        'usually stated in the ad text, but it is not a field you can filter on, and the site '
        'needs a browser to read.',
        'Start here'],
       ['LinkedIn Jobs',
        'Maximum volume and ads hours old. Filter by date, sort by most recent.',
        'Essential'],
       ['The company\'s own careers page',
        'The only place the posting is guaranteed current. Many companies post roles there that never reach the aggregators.',
        'Always verify here'],
       ['nbn.org.il/jobboard',
        'Nefesh B\'Nefesh. Aimed at olim, higher share of Hebrew-free roles.',
        'Worth a pass'],
       ['janglo.net',
        'English-speaking community board. Low volume, little noise.',
        'Worth a pass'],
       ['Your university\'s board',
        'If you study or studied here: fewer applicants per posting, and roles built around studying.',
        'Underused'],
       ['AllJobs',
        'Needs a paid subscription to see the full ad.',
        'Paywalled'],
       ['Drushim, Jobmaster',
        'Mostly Hebrew.',
        'Little use without Hebrew'],
       ['Assorted aggregators',
        'Undated cached copies.',
        'Discovery only, never trust']],
      [42*mm, 86*mm, 37*mm]),

P('The mistakes I made','h1'), RULEF(),
P('All real, all avoidable:'),
NUM(1,'<b>Applying twice to the same company.</b> It\'s visible from their side. Keep a record '
      'and check it before every send. Two applications per company is the ceiling.'),
NUM(2,'<b>Filtering by "entry level".</b> That filter hides the roles asking for two or three '
      'years, which are exactly the ones you want if you\'ve worked a couple of years. Sweep '
      'wide, filter afterwards.'),
NUM(3,'<b>Rejecting for "native English".</b> In commercial roles that\'s more aspiration than '
      'requirement. Note it and apply anyway.'),
NUM(4,'<b>Rejecting a Monday-to-Friday week.</b> Israel\'s standard week is Sunday to Thursday, '
      'so Monday-Friday signals a company serving international markets — which is precisely '
      'where your English counts and your Hebrew doesn\'t block you. It\'s an interview topic, '
      'not a rejection.'),
NUM(5,'<b>Trusting a translation.</b> I accepted a role after reading it translated; the '
      'original was entirely in Hebrew and the job was for the local market. Always open the '
      'original.'),

PageBreak(),

P('The CV that works','h1'), RULEF(),
P('One page, always. In this order: name, a headline mirroring the role you\'re applying to, '
  'contact line, a four-to-six line summary written for that ad, experience with dates and '
  'bullets starting with a verb, additional experience, education, and languages with real '
  'levels.'),
P('<b>Make it machine-readable.</b> Before a person sees it, an automated system parses it. '
  'Real text, never an image. No tables, columns or text boxes, nothing important in headers or '
  'footers. Standard section headings. A beautiful CV the system can\'t parse does not exist.'),
P('<b>The filename is your name</b>, never the company\'s. Beyond giving away that you tailored '
  'it, that\'s how you end up sending the wrong file to the wrong company.'),
box('The languages line',
    ['State them precisely: native / fluent professional / conversational / basic.','',
     'Inflating your Hebrew is the most expensive mistake available in this whole process. You '
     'get screened out on the first phone call, nobody tells you why, and you repeat the cycle '
     'for weeks without understanding what\'s happening.'], WARNBG, WARNED),

P('When they reply','h1'), RULEF(),

P('The take-home assignment','h2'),
P('Several Israeli companies send an exercise before the first real interview. <b>Write it '
  'yourself.</b> Get help thinking it through, get your English corrected, have someone argue '
  'with your reasoning — but the work is yours, because they will make you defend it live, and '
  'defending something you didn\'t write shows within thirty seconds.'),

P('What each stage actually means','h2'),
P('<b>A number over WhatsApp is not an offer.</b> Until it\'s in writing with a start date, it\'s '
  'an indication. And if you still have a CEO interview pending, you haven\'t been chosen: that '
  'meeting is part of the selection, not the negotiation.'),
P('Spend that meeting understanding the role and putting your constraints on the table. '
  'Negotiate afterwards, with the written offer in hand.'),

P('Constraints versus asks','h2'),
P('If you have a fixed commitment — classes, notice period, a day you can\'t work — that\'s a '
  '<b>disclosure</b>, not a bargaining chip. Say it early, framed as a solved problem: "I have '
  'class Fridays this semester; here\'s how I cover it." Hiding it until after you sign turns a '
  'non-problem into a problem.'),
P('And don\'t stack a pay increase and a reduction in availability into the same sentence. '
  'Asking for more money and fewer hours at once sounds like negotiating the job downward '
  'before starting it.'),

P('Questions worth gold at offer stage','h2'),
B('What\'s the average first-year revenue per client?'),
B('How many deals does a ramped rep close per month, today?'),
B('Is commission paid on signed or on collected revenue?'),
B('Is there a ramp-up period or a guarantee for the first months?'),
B('What share of the team hits quota?'),
P('If they answer with potential instead of numbers from people already working there, that is '
  'also an answer.'),

PageBreak(),

P('When to change strategy','h1'), RULEF(),
P('This is the part nobody tells you. <b>The pool of English-language, Hebrew-free roles at your '
  'level is finite, and it runs dry within a few weeks of intensive searching.</b>'),
P('You\'ll notice because the sweeps start returning what you already reviewed. When that '
  'happens, generating more volume stops working. Two real levers remain:'),
box('1. Remote for foreign companies',
    ['Removes the Hebrew requirement entirely and opens markets where your other language goes '
     'from a footnote to the reason they hire you. It\'s the fastest strategic shift available.']),
box('2. Hebrew to working level',
    ['It is, literally, what was closing most of the doors in my search. Serious study is the slow '
     'door-opener here. I am not going to put a number of months on it, because I do not have one '
     '-- counting rejections tells you what the wall is, not how long it takes to climb. '
     'That is not consolation: it is the conclusion from counting the rejections.']),
P('Choosing between them is yours. But choose with the rejection count in front of you, not with '
  'a feeling that "it\'s tough out there." That\'s why principle four matters so much.'),

P('The tool','h1'), RULEF(),
P('All of this is implemented and free. It filters the Hebrew wall automatically, generates a CV '
  'tailored to each posting, and -- once it has a browser it can drive -- fills in the '
  'application forms of the systems most common in Israel. Without a browser it still finds '
  'and shortlists the roles and writes the CVs, and you send them yourself.'),
P('<b>github.com/noison15/israel-job-pipeline</b>'),
P('It ships with a step-by-step setup guide written for someone who has '
  'never used an AI for this. No coding and nothing to install: you make a Claude Project, '
  'paste in one line, and the AI interviews you. For the applying half you also need a browser '
  'it can drive, which the guide explains.'),
box('What the tool does not do',
    ['It won\'t get you a job: it removes the mechanical work of searching and applying.',
     'It won\'t lie for you: if you don\'t have the years they want, the CV won\'t invent them.',
     'It won\'t solve Hebrew: it shows you the problem with data, it doesn\'t fix it.',
     'It won\'t run unattended: captchas, salary and interviews are yours.'],
    WARNBG, WARNED),

P('About this guide','h1'), RULEF(),
P('Written by <b>Natan Israel Ratner</b>, an oleh hadash in Ramat Gan, from his own job search '
  'in the Israeli market during December 2026.'),
P('<b>Free to share, copy and adapt</b>, including commercially, with attribution. If it helps '
  'someone else, pass it on. If you improve it with your own experience, better still.'),
P('The companion tool is open source under the MIT licence: '
  '<b>github.com/noison15/israel-job-pipeline</b>'),
Spacer(1,6), RULEF(),
P('<i>The data comes from one person\'s experience looking for commercial roles in Israel. The '
  'sample is small and from a single sector. The method holds generally; check the exact '
  'proportions yourself.</i>','foot'),
]

build('Finding-work-in-Israel-without-Hebrew.pdf',
      'Finding work in Israel<br/>without Hebrew',
      'A guide for olim hadashim<br/><font size="10">by Natan Israel Ratner</font>',
      'What I learned filtering 45 job postings in one week,<br/>and why almost all of them failed for the same reason',
      b,
      'Finding work in Israel without Hebrew — A guide for olim hadashim',
      meta_title='Finding work in Israel without Hebrew')
print('PDF EN listo')
