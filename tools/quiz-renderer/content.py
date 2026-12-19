"""Content plan for Examwise posts, Dec 19-31, 2026.
Run: python3 content.py  -> writes content.json
Markup in explanations: **text** = red highlight.
"""
import json, datetime

CZ_TAGS = "#canadiancitizenship #citizenshiptest #canadiancitizenshiptest #newcomerstocanada"
CP_TAGS = "#celpipgeneral #celpipgeneralpractice #canadapr #expressentry #canadaimmigration"
CZ_FOOT = ("Want 20 more? Free 20-question practice test, no sign-up: examwise.ca (link in bio).\n\n"
           "Independent practice. Not affiliated with IRCC.")
CP_FOOT = ("Mock 1 free with an account: link in bio → examwise.ca/celpip\n\n"
           "Independent. Not affiliated with Paragon Testing Enterprises.")

def tf(statement, answer, explain):
    return {"statement": statement, "answer": answer, "explain": explain}

# ---------------- Citizenship reels (4 p.m.) ----------------
cz = {
"2026-12-19": dict(kind="tf3", slug="tf-provinces-senate-1949",
  items=[tf("Canada has 10 provinces and 3 territories.", True, "**10 provinces** and **3 territories**."),
         tf("Elected Members of Parliament sit in the Senate.", False, "MPs sit in the **House of Commons**. Senators are appointed."),
         tf("Newfoundland and Labrador joined Canada in 1949.", True, "It was the **last province** to join.")],
  hook="True or false x3 🇨🇦 Provinces, the Senate and 1949.",
  yt="True or false x3: provinces, Senate, 1949 | Canadian citizenship test quiz"),
"2026-12-20": dict(kind="tf3", slug="tf-remembrance-flag-toronto",
  items=[tf("Remembrance Day is on November 11.", True, "Canadians remember those who **served and died** in wars."),
         tf("Canada's maple leaf flag was first raised in 1867.", False, "It was first raised in **1965**."),
         tf("Toronto is Canada's largest city.", True, "Toronto is the **largest city** in Canada.")],
  hook="True or false x3 🇨🇦 Remembrance Day, the flag and Canada's largest city.",
  yt="True or false x3: Remembrance Day, the flag, Toronto | Canadian citizenship test quiz"),
"2026-12-21": dict(kind="abcd", slug="nunavut-year", label="CANADIAN HISTORY",
  question="When did Nunavut become a territory?",
  options=["1867", "1949", "1982", "1999"], answer=3,
  explain="Nunavut, meaning **\u201cour land\u201d** in Inuktitut, became Canada's newest territory in **1999**.",
  hook="When did Nunavut become a territory? 🇨🇦 Comment A, B, C or D before the timer runs out 👇",
  yt="When did Nunavut become a territory? | Canadian citizenship test quiz"),
"2026-12-22": dict(kind="tf3", slug="tf-voting",
  items=[tf("By law, Canadian citizens must vote in federal elections.", False, "Voting is a **right and a responsibility**, but not required by law."),
         tf("You must be 18 or older to vote in a federal election.", True, "Citizens **18 and older** can vote."),
         tf("Each Member of Parliament represents an electoral district, also called a riding.", True, "There is **one MP per riding**.")],
  hook="True or false x3 🇨🇦 Voting and elections.",
  yt="True or false x3: voting and elections | Canadian citizenship test quiz"),
"2026-12-23": dict(kind="tf3", slug="tf-vimy-vote-railway",
  items=[tf("The Battle of Vimy Ridge was fought in 1917.", True, "**April 1917**, during the First World War."),
         tf("Most Canadian women won the right to vote in federal elections in 1918.", True, "**1918** for most women in federal elections."),
         tf("The Canadian Pacific Railway was completed in 1905.", False, "The last spike was driven in **1885**.")],
  hook="True or false x3 🇨🇦 Vimy Ridge, the vote and the railway.",
  yt="True or false x3: Vimy Ridge, women's vote, the railway | Canadian citizenship test quiz"),
"2026-12-24": dict(kind="abcd", slug="first-prime-minister", label="CANADIAN HISTORY",
  question="Who was Canada's first Prime Minister?",
  options=["Sir Wilfrid Laurier", "Sir John A. Macdonald", "Lester B. Pearson", "Sir George-\u00c9tienne Cartier"], answer=1,
  explain="**Sir John A. Macdonald** became Canada's first Prime Minister in **1867**.",
  hook="Who was Canada's first Prime Minister? 🇨🇦 Comment A, B, C or D before the timer runs out 👇",
  yt="Who was Canada's first Prime Minister? | Canadian citizenship test quiz"),
"2026-12-25": dict(kind="tf3", slug="tf-champlain-gg-ottawa",
  items=[tf("Samuel de Champlain founded Quebec City in 1608.", True, "Quebec City was founded in **1608**."),
         tf("The Governor General is elected by Canadians.", False, "The Governor General is **appointed by the King** on the Prime Minister's advice."),
         tf("Queen Victoria chose Ottawa as the capital.", True, "She chose Ottawa in **1857**.")],
  hook="True or false x3 🇨🇦 Champlain, the Governor General and Ottawa.",
  yt="True or false x3: Champlain, Governor General, Ottawa | Canadian citizenship test quiz"),
"2026-12-26": dict(kind="tf3", slug="tf-head-of-state-court-bc",
  items=[tf("The Prime Minister is Canada's head of state.", False, "The **King** is head of state. The Prime Minister is head of government."),
         tf("The Supreme Court of Canada is the country's highest court.", True, "It is Canada's **final court of appeal**."),
         tf("British Columbia joined Canada in 1871.", True, "BC joined in **1871**.")],
  hook="True or false x3 🇨🇦 Head of state, the Supreme Court and BC.",
  yt="True or false x3: head of state, Supreme Court, BC | Canadian citizenship test quiz"),
"2026-12-27": dict(kind="abcd", slug="king-representative", label="GOVERNMENT",
  question="Who represents the King in Canada?",
  options=["The Prime Minister", "The Governor General", "The Chief Justice", "The Speaker of the House"], answer=1,
  explain="The **Governor General** represents the King in Canada. In each province, it's the **Lieutenant Governor**.",
  hook="Who represents the King in Canada? 🇨🇦 Comment A, B, C or D before the timer runs out 👇",
  yt="Who represents the King in Canada? | Canadian citizenship test quiz"),
"2026-12-28": dict(kind="tf3", slug="tf-confederation-dates",
  items=[tf("The Charlottetown Conference took place in 1864.", True, "It led to **Confederation in 1867**."),
         tf("Manitoba joined Canada in 1870.", True, "Manitoba joined in **1870**."),
         tf("Alberta and Saskatchewan joined Canada in 1867.", False, "They joined in **1905**.")],
  hook="True or false x3 🇨🇦 Charlottetown, Manitoba, Alberta and Saskatchewan.",
  yt="True or false x3: when provinces joined | Canadian citizenship test quiz"),
"2026-12-29": dict(kind="tf3", slug="tf-rights-languages",
  items=[tf("Habeas corpus is the right to challenge unlawful detention by the state.", True, "It is one of Canada's **oldest legal rights**."),
         tf("Serving on a jury is a responsibility of citizenship.", True, "Serving on a jury is a **responsibility** when called."),
         tf("English is Canada's only official language.", False, "English and **French** are both official languages.")],
  hook="True or false x3 🇨🇦 Rights, responsibilities and official languages.",
  yt="True or false x3: rights and responsibilities | Canadian citizenship test quiz"),
"2026-12-30": dict(kind="abcd", slug="senators-chosen", label="GOVERNMENT",
  question="How are senators chosen?",
  options=["Elected by voters", "Appointed by the Governor General", "Chosen by the provinces", "Elected by MPs"], answer=1,
  explain="Senators are **appointed by the Governor General** on the Prime Minister's advice. They serve until **age 75**.",
  hook="How are senators chosen? 🇨🇦 Comment A, B, C or D before the timer runs out 👇",
  yt="How are senators chosen? | Canadian citizenship test quiz"),
"2026-12-31": dict(kind="tf3", slug="tf-railroad-inuit-anthem",
  items=[tf("The Underground Railroad helped people escaping slavery in the US reach Canada.", True, "Thousands found **freedom in Canada**."),
         tf("Inuit means \u201cthe people\u201d in Inuktitut.", True, "Inuit means **\u201cthe people\u201d**."),
         tf("Canada's national anthem is \u201cGod Save the King\u201d.", False, "The national anthem is **\u201cO Canada\u201d**. \u201cGod Save the King\u201d is the royal anthem.")],
  hook="True or false x3 🇨🇦 The Underground Railroad, Inuit and the anthem.",
  yt="True or false x3: Underground Railroad, Inuit, the anthem | Canadian citizenship test quiz"),
}

# ---------------- CELPIP-General reels (5 p.m.) ----------------
cp = {
"2026-12-19": dict(slug="level-9-clb", label="CELPIP-GENERAL SCORES",
  question="You get CELPIP-General level 9 in listening. What CLB level is that?",
  options=["CLB 7", "CLB 8", "CLB 9", "CLB 10"], answer=2,
  explain="CELPIP-General levels 3 to 12 match **CLB levels one to one**. Level 9 = **CLB 9**.",
  extra="Levels 3 to 12 match CLB one to one.",
  yt="Level 9 to CLB | CELPIP-General practice quiz"),
"2026-12-20": dict(slug="reading-questions", label="CELPIP-GENERAL READING",
  question="How many questions are in CELPIP-General Reading?",
  options=["24", "32", "38", "45"], answer=2,
  explain="**38 questions** in **4 parts**, in about 43 to 56 minutes.",
  extra="38 questions, 4 parts, about 43 to 56 minutes.",
  yt="How many Reading questions? | CELPIP-General practice quiz"),
"2026-12-21": dict(slug="lowest-clb", label="CELPIP-GENERAL SCORES",
  question="Listening 8, Reading 7, Writing 6, Speaking 9. What is your lowest CLB?",
  options=["CLB 6", "CLB 7", "CLB 7.5", "CLB 8"], answer=0,
  explain="Each skill gets its own level. Many IRCC programs set a **minimum for every skill**, so your **lowest one** counts.",
  extra="Each skill is scored on its own, and many IRCC programs set a minimum for every skill.",
  yt="What is your lowest CLB? | CELPIP-General practice quiz"),
"2026-12-22": dict(slug="speaking-tasks", label="CELPIP-GENERAL SPEAKING",
  question="How many speaking tasks are in CELPIP-General?",
  options=["4", "6", "8", "10"], answer=2,
  explain="**8 tasks** in about **15 minutes**, from Giving Advice to Describing an Unusual Situation.",
  extra="8 tasks in about 15 minutes.",
  yt="How many Speaking tasks? | CELPIP-General practice quiz"),
"2026-12-23": dict(slug="results-days", label="CELPIP-GENERAL RESULTS",
  question="CELPIP-General scores are online how soon after your test?",
  options=["Same day", "2\u20134 business days", "2 weeks", "1 month"], answer=1,
  explain="Scores are online in **2\u20134 business days**. Weekends and **holidays don't count**.",
  extra="2-4 business days, and weekends and holidays don't count. Testing this week? Plan for that.",
  yt="How fast are results? | CELPIP-General practice quiz"),
"2026-12-24": dict(slug="citizenship-level-4", label="CELPIP-GENERAL SCORES",
  question="For citizenship, IRCC asks for CLB 4 in speaking and listening. Which CELPIP-General level is that?",
  options=["Level 2", "Level 3", "Level 4", "Level 7"], answer=2,
  explain="CELPIP-General **level 4 = CLB 4**. For citizenship, that's in **speaking and listening**.",
  extra="CELPIP-General levels match CLB levels one to one, skill by skill.",
  yt="Citizenship and CLB 4 | CELPIP-General practice quiz"),
"2026-12-25": dict(slug="writing-time", label="CELPIP-GENERAL WRITING",
  question="CELPIP-General Writing has 2 tasks. How much time do you get in total?",
  options=["30 min", "45 min", "53 min", "60 min"], answer=2,
  explain="**53 minutes** for both tasks: an email and survey questions.",
  extra="53 minutes for an email and a survey response.",
  yt="How long is Writing? | CELPIP-General practice quiz"),
"2026-12-26": dict(slug="fsw-clb-7", label="CELPIP-GENERAL SCORES",
  question="Express Entry, Federal Skilled Worker: what's the minimum language level?",
  options=["CLB 4", "CLB 5", "CLB 7", "CLB 9"], answer=2,
  explain="Federal Skilled Worker asks for at least **CLB 7 in all 4 skills**. In CELPIP-General, that's **level 7** in each.",
  extra="Federal Skilled Worker asks for at least CLB 7 in all 4 skills.",
  yt="Federal Skilled Worker minimum CLB | CELPIP-General practice quiz"),
"2026-12-27": dict(slug="listening-parts", label="CELPIP-GENERAL LISTENING",
  question="How many parts are in CELPIP-General Listening?",
  options=["3", "4", "6", "8"], answer=2,
  explain="**6 parts**, **38 questions**, in about 46 to 55 minutes.",
  extra="6 parts, 38 questions, about 46 to 55 minutes.",
  yt="How many Listening parts? | CELPIP-General practice quiz"),
"2026-12-28": dict(slug="score-validity", label="CELPIP-GENERAL SCORES",
  question="How long are CELPIP-General scores valid?",
  options=["6 months", "1 year", "2 years", "5 years"], answer=2,
  explain="Scores are valid for **two years** from the date your **score report** is issued.",
  extra="Valid for two years from the date the score report is issued.",
  yt="How long are scores valid? | CELPIP-General practice quiz"),
"2026-12-29": dict(slug="speaking-task-3", label="CELPIP-GENERAL SPEAKING",
  question="What is CELPIP-General Speaking Task 3?",
  options=["Giving Advice", "Describing a Scene", "Expressing Opinions", "Making Predictions"], answer=1,
  explain="Task 1 is Giving Advice. Task 3 is **Describing a Scene**. Task 4 is Making Predictions.",
  extra="Task 1 Giving Advice, Task 3 Describing a Scene, Task 4 Making Predictions.",
  yt="What is Speaking Task 3? | CELPIP-General practice quiz"),
"2026-12-30": dict(slug="writing-task-2", label="CELPIP-GENERAL WRITING",
  question="What is CELPIP-General Writing Task 2?",
  options=["Writing an essay", "Responding to Survey Questions", "Summarizing an article", "Writing a letter"], answer=1,
  explain="Task 1 is Writing an Email. Task 2 is **Responding to Survey Questions**.",
  extra="Task 1 is Writing an Email. Task 2 is Responding to Survey Questions.",
  yt="What is Writing Task 2? | CELPIP-General practice quiz"),
"2026-12-31": dict(slug="test-length", label="CELPIP-GENERAL TEST DAY",
  question="How long is the full CELPIP-General test?",
  options=["About 1 hour", "About 2 hours", "About 3 hours", "Two separate days"], answer=2,
  explain="All 4 skills in **one sitting of about 3 hours**, all on a computer.",
  extra="All 4 skills, one sitting, about 3 hours, all on a computer.",
  yt="How long is the test? | CELPIP-General practice quiz"),
}

# ---------------- Carousels (11 a.m.) ----------------
carousels = [
 dict(date="2026-12-20", exam="cz", slug="k1-who-runs-canada", slides=[
   dict(t="cover", kicker="GOVERNMENT BASICS", title="Who runs [Canada?]", sub="5 roles to know for the test. Quick check on slide 4."),
   dict(t="rows", kicker="WHO'S WHO", rows=[["The King","Canada's head of state"],["Governor General","Represents the King in Canada"],["Prime Minister","Head of government"],["House of Commons","Elected Members of Parliament"],["Senate","Appointed senators who review bills"]]),
   dict(t="steps", kicker="HOW A BILL BECOMES LAW", rows=[["1","Debated and voted on in the House of Commons"],["2","Reviewed and voted on in the Senate"],["3","Royal Assent from the Governor General"]], note="After Royal Assent, the bill becomes law."),
   dict(t="quiz", kicker="QUICK CHECK", question="Who is Canada's head of government?", options=["The King","The Governor General","The Prime Minister","The Chief Justice"]),
   dict(t="answer", answer=2, options=["The King","The Governor General","The Prime Minister","The Chief Justice"], note="The King is head of state. Free 20-question practice test: link in bio."),
 ], caption="Who runs Canada? Swipe through, then test yourself on slide 4 👉"),
 dict(date="2026-12-22", exam="cp", slug="k2-celpip-general-in-numbers", slides=[
   dict(t="cover", kicker="TEST OVERVIEW", title="CELPIP-General [in numbers]", sub="4 skills, about 3 hours, one sitting."),
   dict(t="rows", kicker="THE 4 SKILLS", rows=[["Listening","6 parts · 38 questions · 46–55 min"],["Reading","4 parts · 38 questions · 43–56 min"],["Writing","2 tasks · 53 min"],["Speaking","8 tasks · about 15 min"]]),
   dict(t="rows", kicker="AFTER THE TEST", rows=[["Results","Online in 2–4 business days"],["Levels","Match CLB levels one to one"],["Valid","Two years from your score report date"]], note="Weekends and holidays don't count as business days."),
   dict(t="cta", kicker="MOCK 1 FREE", title="Practise the full test", sub="Full CELPIP-General mock tests with test-day timers. Mock 1 is free with an account.", button="Link in bio → examwise.ca/celpip"),
 ], caption="CELPIP-General in numbers: 4 skills, about 3 hours, one sitting. Save this for test prep 📌"),
 dict(date="2026-12-24", exam="cz", slug="k3-when-provinces-joined", slides=[
   dict(t="cover", kicker="CANADIAN HISTORY", title="When did they [join Canada?]", sub="From 4 provinces to 10 provinces and 3 territories. Quick check on slide 4."),
   dict(t="timeline", kicker="1867 TO 1873", rows=[["1867","Ontario, Quebec, Nova Scotia, New Brunswick"],["1870","Manitoba and the Northwest Territories"],["1871","British Columbia"],["1873","Prince Edward Island"]]),
   dict(t="timeline", kicker="1898 TO 1999", rows=[["1898","Yukon"],["1905","Alberta and Saskatchewan"],["1949","Newfoundland and Labrador"],["1999","Nunavut"]]),
   dict(t="quiz", kicker="QUICK CHECK", question="Which province was the last to join Canada?", options=["Alberta","British Columbia","Newfoundland and Labrador","Prince Edward Island"]),
   dict(t="answer", answer=2, options=["Alberta","British Columbia","Newfoundland and Labrador","Prince Edward Island"], note="Newfoundland and Labrador joined in 1949. Free 20-question practice test: link in bio."),
 ], caption="When did each province and territory join Canada? Swipe through, then test yourself on slide 4 👉"),
 dict(date="2026-12-26", exam="cp", slug="k4-levels-and-clb", slides=[
   dict(t="cover", kicker="SCORES", title="Your level [is your CLB]", sub="What CELPIP-General levels mean for PR and citizenship."),
   dict(t="rows", kicker="CELPIP-GENERAL LEVEL → CLB", rows=[["Level 9","CLB 9"],["Level 7","CLB 7"],["Level 4","CLB 4"]], note="Levels 3 to 12 match CLB levels one to one, skill by skill."),
   dict(t="rows", kicker="WHAT IRCC ASKS FOR", rows=[["Citizenship","CLB 4 in speaking and listening"],["Federal Skilled Worker","CLB 7 in all 4 skills"],["Express Entry","Higher CLB adds CRS points"]], note="Check your own program's rules on canada.ca."),
   dict(t="cta", kicker="MOCK 1 FREE", title="Find your weakest skill", sub="Full CELPIP-General mock tests with test-day timers. Mock 1 is free with an account.", button="Link in bio → examwise.ca/celpip"),
 ], caption="Your CELPIP-General level is your CLB level, skill by skill. Here's what IRCC asks for 👉"),
 dict(date="2026-12-28", exam="cz", slug="k5-canadian-symbols", slides=[
   dict(t="cover", kicker="CANADIAN SYMBOLS", title="6 symbols [on the test]", sub="Know these before test day. Quick check on slide 4."),
   dict(t="rows", kicker="SYMBOLS 1–3", rows=[["Maple leaf flag","First raised in 1965"],["\u201cO Canada\u201d","National anthem since 1980"],["Motto","A Mari Usque ad Mare: from sea to sea"]]),
   dict(t="rows", kicker="SYMBOLS 4–6", rows=[["The Crown","A symbol of the state in Canada"],["Hockey","National winter sport"],["Lacrosse","National summer sport"]]),
   dict(t="quiz", kicker="QUICK CHECK", question="What is Canada's national summer sport?", options=["Hockey","Lacrosse","Baseball","Soccer"]),
   dict(t="answer", answer=1, options=["Hockey","Lacrosse","Baseball","Soccer"], note="Hockey is the national winter sport. Free 20-question practice test: link in bio."),
 ], caption="6 Canadian symbols to know for the citizenship test. Swipe through, then test yourself on slide 4 👉"),
 dict(date="2026-12-30", exam="cp", slug="k6-listening-6-parts", slides=[
   dict(t="cover", kicker="LISTENING", title="The 6 parts, [in order]", sub="38 questions, about 46–55 minutes."),
   dict(t="rows", kicker="PARTS 1–3", rows=[["Part 1","Listening to Problem Solving · 8 questions"],["Part 2","Listening to a Daily Life Conversation · 5 questions"],["Part 3","Listening for Information · 6 questions"]]),
   dict(t="rows", kicker="PARTS 4–6", rows=[["Part 4","Listening to a News Item · 5 questions"],["Part 5","Listening to a Discussion · 8 questions"],["Part 6","Listening to Viewpoints · 6 questions"]]),
   dict(t="cta", kicker="MOCK 1 FREE", title="Practise all 6 parts", sub="Full CELPIP-General mock tests with test-day timers. Mock 1 is free with an account.", button="Link in bio → examwise.ca/celpip"),
 ], caption="CELPIP-General Listening: the 6 parts, in order. Save this for your next practice 📌"),
]

LETTERS = "ABCD"
reels = []
music = ["a1-sunday", "a2-morning", "a3-steady", "a4-focus"]
for i, d in enumerate(sorted(cz)):
    r = dict(cz[d]); r.update(date=d, time="16:03", exam="cz", id=f"{d[5:7]}{d[8:10]}-cz-{r['slug']}", music=music[i % 4])
    if r["kind"] == "abcd":
        r["comment"] = "Comment A, B, C or D 👇"
    r["caption"] = f"{r['hook']}\n\n" + ("How many did you get right? Comment 0, 1, 2 or 3 👇\n\n" if r["kind"] == "tf3" else "") + f"{CZ_FOOT}\n\n{CZ_TAGS}"
    reels.append(r)
for i, d in enumerate(sorted(cp)):
    r = dict(cp[d]); r.update(date=d, time="17:03", exam="cp", kind="abcd", id=f"{d[5:7]}{d[8:10]}-cp-{r['slug']}", music=music[(i + 2) % 4])
    r["comment"] = "Comment A, B, C or D 👇"
    r["caption"] = f"{r['question']} Comment A, B, C or D 👇\n\n{r['extra']}\n\n{CP_FOOT}\n\n{CP_TAGS}"
    reels.append(r)
for k in carousels:
    k["id"] = f"{k['date'][5:7]}{k['date'][8:10]}-{k['exam']}-{k['slug']}"
    k["time"] = "11:03"
    foot = ("Free 20-question practice test, no sign-up: link in bio.\n\nIndependent practice. Not affiliated with IRCC.\n\n" + CZ_TAGS) if k["exam"] == "cz" else (CP_FOOT + "\n\n" + CP_TAGS)
    k["caption_full"] = k["caption"] + "\n\n" + foot

json.dump(dict(reels=reels, carousels=carousels), open("content.json", "w"), ensure_ascii=False, indent=1)
print(len(reels), "reels,", len(carousels), "carousels")
