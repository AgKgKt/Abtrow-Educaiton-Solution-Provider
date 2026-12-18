// Student portal content: stages, document checklist, intake calendar and email wording (Myanmar + English).
// Staff can edit this file: change wording or dates here, rebuild, publish. No route is created from this file.
// Myanmar wording is a first draft: please have a native-speaking counsellor review it.

export const STAGES = [
  { n: 1, code: 'enquiry',
    en: { title: 'Enquiry received', meaning: 'We have your details. A counsellor will contact you within 2 working days.', next: 'Book a free counselling session by phone, Viber or an office visit.' },
    my: { title: 'စုံစမ်းမှု လက်ခံရရှိပြီး', meaning: 'သင့်အချက်အလက်တွေ ရရှိပါပြီ။ အတိုင်ပင်ခံတစ်ဦးက အလုပ်ရက် ၂ ရက်အတွင်း ဆက်သွယ်ပေးပါမယ်။', next: 'ဖုန်း၊ Viber သို့မဟုတ် ရုံးကို လာရောက်ပြီး အခမဲ့ ဆွေးနွေးချိန် ချိန်းဆိုပါ။' } },
  { n: 2, code: 'counselling',
    en: { title: 'Counselling', meaning: 'We are choosing the right country, course and intake with you.', next: 'Agree your shortlist of universities and your intake.' },
    my: { title: 'အတိုင်ပင်ခံ ဆွေးနွေးခြင်း', meaning: 'သင့်အတွက် သင့်တော်တဲ့ နိုင်ငံ၊ ဘာသာရပ်နဲ့ ကျောင်းဝင်ချိန်ကို အတူတူ ရွေးချယ်နေပါတယ်။', next: 'တက္ကသိုလ်စာရင်းနဲ့ ကျောင်းဝင်ချိန်ကို အတည်ပြုပါ။' } },
  { n: 3, code: 'documents',
    en: { title: 'Preparing documents', meaning: 'Collect the documents on your checklist. We check each one before we apply.', next: 'Send or bring the missing documents to your counsellor.' },
    my: { title: 'စာရွက်စာတမ်း ပြင်ဆင်ခြင်း', meaning: 'စစ်ဆေးစာရင်းထဲက စာရွက်စာတမ်းတွေကို စုဆောင်းပါ။ မလျှောက်ခင် တစ်ခုချင်းစီကို စစ်ပေးပါမယ်။', next: 'မပြည့်စုံသေးတဲ့ စာရွက်တွေကို အတိုင်ပင်ခံထံ ပို့ပေးပါ (သို့) ရုံးကို ယူလာပါ။' } },
  { n: 4, code: 'applied',
    en: { title: 'Application submitted', meaning: 'Your application is with the university. Decisions usually take 2 to 8 weeks.', next: 'Wait for the decision and answer any email from the university quickly.' },
    my: { title: 'လျှောက်လွှာ တင်ပြီး', meaning: 'လျှောက်လွှာကို တက္ကသိုလ်ထံ တင်ပြီးပါပြီ။ ရလဒ်ကို ပုံမှန်အားဖြင့် ၂ ပတ်မှ ၈ ပတ်အတွင်း သိရပါမယ်။', next: 'ရလဒ်ကို စောင့်ပါ။ တက္ကသိုလ်က အီးမေးလ် ပို့လာရင် မြန်မြန် ပြန်ဖြေပါ။' } },
  { n: 5, code: 'offer',
    en: { title: 'Offer received', meaning: 'You have an offer. Your counsellor will go through any conditions with you.', next: 'Meet the offer conditions and decide which offer to accept.' },
    my: { title: 'ကျောင်းဝင်ခွင့် ရရှိပြီး', meaning: 'ကျောင်းဝင်ခွင့် ရပါပြီ။ ပါဝင်တဲ့ အခြေအနေ (conditions) တွေကို အတိုင်ပင်ခံက ရှင်းပြပေးပါမယ်။', next: 'အခြေအနေတွေ ပြည့်မီအောင် လုပ်ပြီး ဘယ်ကျောင်းကို လက်ခံမလဲ ဆုံးဖြတ်ပါ။' } },
  { n: 6, code: 'accepted',
    en: { title: 'Offer accepted / deposit', meaning: 'You have accepted the offer. Pay the deposit by the university’s deadline.', next: 'Pay the deposit and send us the receipt.' },
    my: { title: 'ကျောင်းဝင်ခွင့် လက်ခံ / စရံငွေ', meaning: 'ကျောင်းဝင်ခွင့်ကို လက်ခံပြီးပါပြီ။ တက္ကသိုလ် သတ်မှတ်ရက်မတိုင်ခင် စရံငွေ ပေးချေပါ။', next: 'စရံငွေ ပေးပြီး ပြေစာကို ပို့ပေးပါ။' } },
  { n: 7, code: 'cas',
    en: { title: 'CAS / COE / LOA issued', meaning: 'The university has issued the letter you need for your visa.', next: 'Prepare your visa documents.' },
    my: { title: 'CAS / COE / LOA ရရှိပြီး', meaning: 'ဗီဇာလျှောက်ဖို့ လိုအပ်တဲ့ စာကို တက္ကသိုလ်က ထုတ်ပေးပြီးပါပြီ။', next: 'ဗီဇာ စာရွက်စာတမ်းတွေ ပြင်ဆင်ပါ။' } },
  { n: 8, code: 'visa_applied',
    en: { title: 'Visa applied', meaning: 'Your visa application is with the embassy or immigration office.', next: 'Wait for the decision. Keep your passport and phone ready.' },
    my: { title: 'ဗီဇာ လျှောက်ပြီး', meaning: 'ဗီဇာလျှောက်လွှာကို သံရုံး (သို့) လူဝင်မှုကြီးကြပ်ရေးထံ တင်ပြီးပါပြီ။', next: 'ရလဒ်ကို စောင့်ပါ။ ပတ်စပို့နဲ့ ဖုန်းကို အသင့်ထားပါ။' } },
  { n: 9, code: 'visa_decision',
    en: { title: 'Visa decision', meaning: 'There is a decision on your visa. Your counsellor will explain it to you.', next: 'Read your counsellor’s message and plan the next step together.' },
    my: { title: 'ဗီဇာ ရလဒ်', meaning: 'ဗီဇာ ရလဒ် ထွက်ပါပြီ။ အတိုင်ပင်ခံက ရှင်းပြပေးပါမယ်။', next: 'အတိုင်ပင်ခံရဲ့ စာကို ဖတ်ပြီး နောက်တစ်ဆင့်ကို အတူ စီစဉ်ပါ။' } },
  { n: 10, code: 'predeparture',
    en: { title: 'Pre-departure', meaning: 'Get ready to travel: flight, accommodation and arrival plans.', next: 'Book your flight and accommodation and join our pre-departure briefing.' },
    my: { title: 'ခရီးမထွက်မီ ပြင်ဆင်ခြင်း', meaning: 'ခရီးထွက်ဖို့ ပြင်ဆင်ပါ - လေယာဉ်လက်မှတ်၊ နေရာထိုင်ခင်းနဲ့ ရောက်ရှိချိန် အစီအစဉ်။', next: 'လေယာဉ်လက်မှတ်နဲ့ နေရာ ဘိုကင်လုပ်ပြီး ခရီးမထွက်မီ ရှင်းလင်းပွဲကို တက်ပါ။' } },
  { n: 11, code: 'enrolled',
    en: { title: 'Enrolled', meaning: 'You have arrived and enrolled. Congratulations!', next: 'Tell us how you are settling in. We are here if you need help.' },
    my: { title: 'ကျောင်းအပ်ပြီး', meaning: 'ရောက်ရှိပြီး ကျောင်းအပ်ပြီးပါပြီ။ ဂုဏ်ယူပါတယ်!', next: 'နေသားကျနေလား ပြောပြပါ။ အကူအညီလိုရင် ကျွန်ုပ်တို့ ရှိပါတယ်။' } },
];

// from: the stage at which the item becomes needed. only: limit to these destinations.
export const CHECKLIST = [
  { code: 'passport', from: 1, en: 'Passport (valid at least 6 months after your course starts)', my: 'ပတ်စပို့ (သင်တန်းစပြီးနောက် အနည်းဆုံး ၆ လ သက်တမ်းရှိရမယ်)' },
  { code: 'transcripts', from: 1, en: 'Latest academic transcripts or mark sheets', my: 'နောက်ဆုံး အမှတ်စာရင်းများ' },
  { code: 'certificates', from: 3, en: 'Certificates (matriculation, diploma or degree)', my: 'အောင်လက်မှတ်များ (တက္ကသိုလ်ဝင်၊ ဒီပလိုမာ သို့မဟုတ် ဘွဲ့)' },
  { code: 'english_test', from: 3, en: 'English test result (IELTS, PTE, TOEFL or Duolingo)', my: 'အင်္ဂလိပ်စာ စာမေးပွဲ ရလဒ် (IELTS၊ PTE၊ TOEFL သို့မဟုတ် Duolingo)' },
  { code: 'cv', from: 3, en: 'CV', my: 'ကိုယ်ရေးရာဇဝင် (CV)' },
  { code: 'personal_statement', from: 3, en: 'Personal statement or statement of purpose', my: 'ကိုယ်ရေး ရည်ရွယ်ချက်စာ (Personal statement)' },
  { code: 'references', from: 3, en: 'Recommendation letters', my: 'ထောက်ခံစာများ' },
  { code: 'photo', from: 3, en: 'Passport-size photo', my: 'ပတ်စပို့ ဓာတ်ပုံ' },
  { code: 'deposit_receipt', from: 6, en: 'Deposit payment receipt', my: 'စရံငွေ ပေးချေမှု ပြေစာ' },
  { code: 'financial_proof', from: 7, en: 'Proof of funds (bank statement or sponsor documents)', my: 'ငွေကြေး အထောက်အထား (ဘဏ်စာရင်း သို့မဟုတ် ထောက်ပံ့သူ စာရွက်)' },
  { code: 'sponsor_letter', from: 7, en: 'Sponsor letter', my: 'ထောက်ပံ့သူ၏ စာ' },
  { code: 'tb_test', from: 7, only: ['united-kingdom'], en: 'TB test certificate (IOM clinic, Yangon)', my: 'တီဘီ စစ်ဆေးမှု လက်မှတ် (ရန်ကုန် IOM ဆေးခန်း)' },
  { code: 'blocked_account', from: 7, only: ['germany'], en: 'Blocked account confirmation', my: 'Blocked account အတည်ပြုစာ' },
  { code: 'health_insurance', from: 7, en: 'Health insurance', my: 'ကျန်းမာရေး အာမခံ' },
  { code: 'visa_form', from: 7, en: 'Visa application form', my: 'ဗီဇာ လျှောက်လွှာပုံစံ' },
  { code: 'flight', from: 10, en: 'Flight ticket', my: 'လေယာဉ်လက်မှတ်' },
  { code: 'accommodation', from: 10, en: 'Accommodation booking', my: 'နေရာထိုင်ခင်း ဘိုကင်' },
];

export const ITEM_STATUS = {
  missing: { en: 'Not yet', my: 'မရှိသေး' },
  received: { en: 'Received', my: 'လက်ခံရရှိ' },
  verified: { en: 'Checked', my: 'စစ်ဆေးပြီး' },
  fix: { en: 'Needs fixing', my: 'ပြင်ရန်လို' },
};

export const DESTINATIONS = {
  'united-kingdom': { en: 'United Kingdom', my: 'ယူကေ' }, germany: { en: 'Germany', my: 'ဂျာမနီ' }, hungary: { en: 'Hungary', my: 'ဟန်ဂေရီ' },
  thailand: { en: 'Thailand', my: 'ထိုင်း' }, singapore: { en: 'Singapore', my: 'စင်ကာပူ' }, vietnam: { en: 'Vietnam', my: 'ဗီယက်နမ်' },
  'new-zealand': { en: 'New Zealand', my: 'နယူးဇီလန်' }, malaysia: { en: 'Malaysia', my: 'မလေးရှား' }, canada: { en: 'Canada', my: 'ကနေဒါ' },
};

// Intake calendar. kind: 'official' = a published deadline; 'typical' = a common deadline, check each university;
// 'estimate' = Abtrow's suggested apply-by date (university deadlines vary). paused: do not count down.
// Checked 18 Dec 2026 (see reports/Student portal and notifications.md). Update every few months.
export const INTAKES = [
  { dest: 'united-kingdom', en: 'September 2027 undergraduate (UCAS)', my: '၂၀၂၇ စက်တင်ဘာ ဘွဲ့ကြို (UCAS)', deadline: '2027-01-13', kind: 'official',
    paused: true, note_en: 'Reported pause on new UK student visas for Myanmar nationals from 26 March 2026. Ask your counsellor before applying.',
    note_my: 'မြန်မာနိုင်ငံသားများအတွက် ယူကေ ကျောင်းသားဗီဇာအသစ်ကို ၂၀၂၆ မတ် ၂၆ မှစ၍ ရပ်ဆိုင်းထားကြောင်း သတင်းရှိပါတယ်။ မလျှောက်ခင် အတိုင်ပင်ခံကို မေးပါ။' },
  { dest: 'germany', en: 'Summer semester 2027 (April)', my: '၂၀၂၇ နွေရာသီ စာသင်နှစ် (ဧပြီ)', deadline: '2027-01-15', kind: 'typical',
    note_en: 'Common uni-assist deadline; each university sets its own.', note_my: 'uni-assist ၏ အများသုံး နောက်ဆုံးရက်ဖြစ်ပြီး တက္ကသိုလ်တစ်ခုချင်း ကွာနိုင်ပါတယ်။' },
  { dest: 'germany', en: 'Winter semester 2027/28 (October)', my: '၂၀၂၇/၂၈ ဆောင်းရာသီ စာသင်နှစ် (အောက်တိုဘာ)', deadline: '2027-07-15', kind: 'typical',
    note_en: 'Common uni-assist deadline; master’s courses are often earlier.', note_my: 'uni-assist ၏ အများသုံး နောက်ဆုံးရက်၊ မဟာဘွဲ့ သင်တန်းများ ပိုစောတတ်ပါတယ်။' },
  { dest: 'hungary', en: 'Stipendium Hungaricum scholarship, September 2027', my: 'Stipendium Hungaricum ပညာသင်ဆု၊ ၂၀၂၇ စက်တင်ဘာ', deadline: '2027-01-15', kind: 'official',
    note_en: 'Closes 15 January 2027, 14:00 CET. You also need a nomination, which may close earlier.', note_my: '၂၀၂၇ ဇန်နဝါရီ ၁၅၊ ၁၄:၀၀ (CET) ပိတ်ပါမယ်။ အမည်စာရင်းတင်သွင်းမှု (nomination) လည်း လိုပြီး စောပိတ်နိုင်ပါတယ်။' },
  { dest: 'hungary', en: 'Self-funded, September 2027', my: 'ကိုယ်ပိုင်ငွေ၊ ၂၀၂၇ စက်တင်ဘာ', deadline: '2027-05-31', kind: 'estimate',
    note_en: 'Suggested apply-by date; deadlines differ by university.', note_my: 'အကြံပြု လျှောက်ရမည့်ရက်ဖြစ်ပြီး တက္ကသိုလ်အလိုက် ကွာပါတယ်။' },
  { dest: 'canada', en: 'Summer 2027 (May), college', my: '၂၀၂၇ နွေရာသီ (မေ)၊ ကောလိပ်', deadline: '2027-01-31', kind: 'typical',
    note_en: 'Example college deadline; popular programmes fill earlier. Most students also need a PAL.', note_my: 'ကောလိပ်တစ်ခု၏ ဥပမာ နောက်ဆုံးရက်ဖြစ်ပြီး လူကြိုက်များသော သင်တန်းများ စောပြည့်တတ်ပါတယ်။ ကျောင်းသားအများစု PAL လိုပါတယ်။' },
  { dest: 'canada', en: 'Fall 2027 (September), college', my: '၂၀၂၇ ဆောင်းဦး (စက်တင်ဘာ)၊ ကောလိပ်', deadline: '2027-05-31', kind: 'typical',
    note_en: 'Example college deadline; apply early for a study permit.', note_my: 'ကောလိပ်တစ်ခု၏ ဥပမာ နောက်ဆုံးရက်ဖြစ်ပြီး ပညာသင်ခွင့်ပါမစ်ကို စောစော လျှောက်ပါ။' },
  { dest: 'new-zealand', en: 'July 2027 (Semester 2)', my: '၂၀၂၇ ဇူလိုင် (ဒုတိယ စာသင်နှစ်ဝက်)', deadline: '2027-03-31', kind: 'estimate',
    note_en: 'Suggested apply-by date: apply for the visa at least 3 months before travel.', note_my: 'အကြံပြု လျှောက်ရမည့်ရက်: ခရီးမထွက်မီ အနည်းဆုံး ၃ လ အလိုမှာ ဗီဇာ လျှောက်ပါ။' },
  { dest: 'new-zealand', en: 'February 2028 (Semester 1)', my: '၂၀၂၈ ဖေဖော်ဝါရီ (ပထမ စာသင်နှစ်ဝက်)', deadline: '2027-10-01', kind: 'estimate',
    note_en: 'Suggested apply-by date; October to March is the visa peak.', note_my: 'အကြံပြု လျှောက်ရမည့်ရက်၊ အောက်တိုဘာမှ မတ်လအထိ ဗီဇာ အများဆုံးကာလ ဖြစ်ပါတယ်။' },
  { dest: 'malaysia', en: 'March 2027', my: '၂၀၂၇ မတ်', deadline: '2027-01-15', kind: 'estimate',
    note_en: 'Suggested apply-by date; the student pass takes about 14 working days after the offer.', note_my: 'အကြံပြု လျှောက်ရမည့်ရက်၊ ကျောင်းဝင်ခွင့်ရပြီးနောက် ကျောင်းသားပါစ်အတွက် အလုပ်ရက် ၁၄ ရက်ခန့် ကြာပါတယ်။' },
  { dest: 'malaysia', en: 'May 2027', my: '၂၀၂၇ မေ', deadline: '2027-03-01', kind: 'estimate', note_en: 'Suggested apply-by date.', note_my: 'အကြံပြု လျှောက်ရမည့်ရက်။' },
  { dest: 'malaysia', en: 'September 2027', my: '၂၀၂၇ စက်တင်ဘာ', deadline: '2027-07-01', kind: 'estimate', note_en: 'Suggested apply-by date.', note_my: 'အကြံပြု လျှောက်ရမည့်ရက်။' },
  { dest: 'singapore', en: 'August 2027', my: '၂၀၂၇ ဩဂုတ်', deadline: '2027-03-01', kind: 'estimate',
    note_en: 'Suggested apply-by date; NUS and NTU publish their own dates.', note_my: 'အကြံပြု လျှောက်ရမည့်ရက်၊ NUS နဲ့ NTU တို့က သီးခြားရက်များ ထုတ်ပြန်ပါတယ်။' },
  { dest: 'thailand', en: 'August 2027', my: '၂၀၂၇ ဩဂုတ်', deadline: '2027-04-01', kind: 'estimate', note_en: 'Suggested apply-by date; universities run several rounds.', note_my: 'အကြံပြု လျှောက်ရမည့်ရက်၊ တက္ကသိုလ်များတွင် လျှောက်ထားမှု အကြိမ်များစွာ ရှိပါတယ်။' },
  { dest: 'vietnam', en: 'September 2027', my: '၂၀၂၇ စက်တင်ဘာ', deadline: '2027-06-01', kind: 'estimate', note_en: 'Suggested apply-by date; ask your counsellor for the university’s date.', note_my: 'အကြံပြု လျှောက်ရမည့်ရက်၊ တက္ကသိုလ်၏ ရက်ကို အတိုင်ပင်ခံကို မေးပါ။' },
];

export const KIND_LABEL = {
  official: { en: 'Deadline', my: 'နောက်ဆုံးရက်' },
  typical: { en: 'Usual deadline', my: 'ပုံမှန် နောက်ဆုံးရက်' },
  estimate: { en: 'Apply by (our advice)', my: 'လျှောက်သင့်သည့်ရက် (အကြံပြု)' },
};

// Words used in emails and the portal.
export const WORDS = {
  en: {
    hello: (n) => `Hello ${n},`,
    code_subject: 'Your ABTROW sign-in code',
    code_body: (c) => `Your sign-in code is ${c}. It works for 10 minutes. If you did not ask for it, ignore this email.`,
    welcome_subject: 'Welcome to your ABTROW student page',
    summary_subject: 'Your ABTROW study plan: where you are and what is next',
    stage_subject: (t) => `Update on your application: ${t}`,
    message_subject: 'New message from your ABTROW counsellor',
    checklist_subject: 'Your document checklist was updated',
    now: 'Where you are now', next: 'Your next step', prepared: (a, b) => `Documents ready: ${a} of ${b}`,
    to_prepare: 'Still to prepare', intake: 'Nearest intake closing', days: (d) => (d === 0 ? 'closes today' : d === 1 ? '1 day left' : `${d} days left`),
    paused: 'Paused for Myanmar nationals (reported)', counsellor_says: 'Your counsellor wrote:',
    open: 'Open your student page', footer: 'You get these emails because you registered with ABTROW. Reply to this email or call +95 9 891 118 887 to stop them.',
    none: 'Nothing missing right now.',
  },
  my: {
    hello: (n) => `မင်္ဂလာပါ ${n}၊`,
    code_subject: 'ABTROW အကောင့်ဝင်ရန် ကုဒ်',
    code_body: (c) => `သင့်အကောင့်ဝင်ကုဒ်မှာ ${c} ဖြစ်ပါတယ်။ ၁၀ မိနစ်အတွင်း အသုံးပြုပါ။ သင် မတောင်းခံခဲ့ရင် ဒီအီးမေးလ်ကို လျစ်လျူရှုပါ။`,
    welcome_subject: 'ABTROW ကျောင်းသား စာမျက်နှာမှ ကြိုဆိုပါတယ်',
    summary_subject: 'သင့် ပညာသင် အစီအစဉ်: လက်ရှိအဆင့်နဲ့ နောက်တစ်ဆင့်',
    stage_subject: (t) => `လျှောက်လွှာ အခြေအနေ အပ်ဒိတ်: ${t}`,
    message_subject: 'ABTROW အတိုင်ပင်ခံထံမှ စာအသစ်',
    checklist_subject: 'စာရွက်စာတမ်း စစ်ဆေးစာရင်း အပ်ဒိတ်',
    now: 'လက်ရှိ အဆင့်', next: 'နောက်တစ်ဆင့်', prepared: (a, b) => `အဆင်သင့်ဖြစ်ပြီးသော စာရွက်: ${b} ခုအနက် ${a} ခု`,
    to_prepare: 'ပြင်ဆင်ရန် ကျန်သေးသည်', intake: 'အနီးဆုံး ပိတ်မည့် ကျောင်းဝင်ချိန်', days: (d) => (d === 0 ? 'ယနေ့ ပိတ်မည်' : `${d} ရက် ကျန်`),
    paused: 'မြန်မာနိုင်ငံသားများအတွက် ရပ်ဆိုင်းထား (သတင်း)', counsellor_says: 'အတိုင်ပင်ခံ၏ စာ:',
    open: 'ကျောင်းသား စာမျက်နှာ ဖွင့်ရန်', footer: 'ABTROW တွင် စာရင်းသွင်းထားသောကြောင့် ဤအီးမေးလ်များ ရရှိခြင်း ဖြစ်ပါတယ်။ မလိုချင်တော့ရင် ဒီအီးမေးလ်ကို ပြန်ဖြေပါ (သို့) +95 9 891 118 887 ကို ဖုန်းဆက်ပါ။',
    none: 'လက်ရှိ မပြည့်စုံသေးတာ မရှိပါ။',
  },
};
