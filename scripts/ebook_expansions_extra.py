"""Per-unit follow-up Q&As and Korean-learner trap fixes for Page B of the PDF ebooks."""

UNIT_EXTRAS = {
    # ── OPIC EDITION ──────────────────────────────────────────────────────
    "u01": {
        "traps": [
            ("I am working at IT company for 3 years.", "I've worked at an IT firm for three years."),
            ("I practice to speak English after work.", "I practice speaking English after work."),
        ],
        "followups": [
            ("What do you enjoy most about your job?", "I love turning messy numbers into clear insights that immediately help my team."),
            ("What is your goal for this year?", "I'm aiming to get OPIc AL and lead an English presentation at work."),
        ],
    },
    "u03": {
        "traps": [
            ("My house is near from the subway.", "My place is right near a subway station."),
            ("My neighborhood has many cafe.", "There's a lively street with cozy cafes nearby."),
        ],
        "followups": [
            ("Is there anything you'd like to change about your home?", "Honestly, I wish my kitchen were a bit bigger since I enjoy cooking on weekends."),
            ("How long have you lived in this area?", "I've lived here for about two years, and I really love the quiet atmosphere."),
        ],
    },
    "u11": {
        "traps": [
            ("I go to cafe every weekend.", "I drop by a cozy cafe near home every weekend."),
            ("The staffs is very kind to me.", "The staff stay super friendly and welcoming."),
        ],
        "followups": [
            ("Who do you usually go to that cafe with?", "I often go alone to recharge, or meet a close friend there on Sunday afternoons."),
            ("When is the best time to visit?", "Weekday mornings are ideal because it's quiet and you can easily grab a window seat."),
        ],
    },
    "u04": {
        "traps": [
            ("I do exercise at the gym on weekend.", "I hit the gym on weekends to recharge."),
            ("I meet with my friends for dinner.", "I meet up with close friends for dinner."),
        ],
        "followups": [
            ("Did you have the same weekend routine in college?", "Not at all—back then I stayed out late, whereas now I value quiet rest much more."),
            ("What do you do if it rains on the weekend?", "I usually stay in, brew some coffee, and binge-watch a good series at home."),
        ],
    },
    "u13": {
        "traps": [
            ("Walking makes my head clear.", "Walking in the park clears my head after work."),
            ("I reduce late night snacks recently.", "I've cut back on late snacks and drink more water."),
        ],
        "followups": [
            ("What motivated you to start working out?", "I noticed my energy dropping every afternoon, so I decided to build a steady habit."),
            ("How do you stay consistent when you're tired?", "Even on busy days, I do a quick ten-minute stretch so I don't break my streak."),
        ],
    },
    "u05": {
        "traps": [
            ("I went to Jeju Island with friend.", "I took a weekend getaway to Jeju Island with two friends."),
            ("We took many pictures and ate many food.", "We took tons of photos and tried fresh local seafood."),
        ],
        "followups": [
            ("Would you like to visit that place again?", "Definitely! Next time I want to stay longer and explore the quieter eastern coast."),
            ("What do you always pack when traveling?", "I never forget a portable charger and comfortable sneakers since I walk a lot."),
        ],
    },
    "u12": {
        "traps": [
            ("I access to files using cloud.", "I access files anywhere using cloud storage."),
            ("Notifications are too many, so I turn off.", "I turn on silent mode when alerts pile up."),
        ],
        "followups": [
            ("What app do you use the most every day?", "Probably my calendar and notes app—they keep my entire work schedule organized."),
            ("Do you think people rely too much on phones?", "A little bit, yes, which is why I make a habit of putting screens away before bed."),
        ],
    },
    "u14": {
        "traps": [
            ("Rain came suddenly yesterday.", "Rain poured suddenly, so I grabbed an umbrella nearby."),
            ("I almost was late for my meeting.", "The bus ran late, so I nearly missed my meeting."),
        ],
        "followups": [
            ("Which season do you dislike the most?", "Probably mid-summer because the humidity makes commuting feel twice as tiring."),
            ("How do you prepare for sudden weather changes?", "I always check the forecast in the morning and keep a foldable umbrella in my bag."),
        ],
    },
    "u06": {
        "traps": [
            ("I met a big problem before presentation.", "I ran into a stressful issue right before a presentation."),
            ("It made me to check backups always.", "It taught me to always double-check backups beforehand."),
        ],
        "followups": [
            ("How did you feel once the problem was solved?", "Honestly, I felt huge relief—and proud that our team stayed calm under pressure."),
            ("Have you faced a similar issue since then?", "Thankfully no, because I now save an offline copy the night before every event."),
        ],
    },
    "u07": {
        "traps": [
            ("Can I change my reservation to Tuesday?", "Would it be possible to reschedule for next Tuesday?"),
            ("Please tell me how much is the fee.", "Could you let me know how much the total fee is?"),
        ],
        "followups": [
            ("[Q13 과거 경험] Have you ever had to cancel a reservation?", "Yes, last winter I caught a bad cold and had to reschedule a hotel stay—luckily they waived the fee."),
            ("What do you check first before booking anywhere?", "I always check the cancellation policy and real customer reviews first."),
        ],
    },
    "u15": {
        "traps": [
            ("Many more people work at home now.", "Far more people work remotely than a few years ago."),
            ("I think eco habits will spread more.", "I expect eco-friendly habits to spread even further."),
        ],
        "followups": [
            ("Do you prefer online shopping or visiting stores?", "Mostly online for speed, though I still visit stores when buying clothes or shoes."),
            ("What change surprised you the most recently?", "How fast AI tools became part of everyday work—it saves hours every single week."),
        ],
    },
    "u21": {
        "traps": [
            ("I like thriller movie very much.", "I am drawn to gripping thrillers and light comedies."),
            ("I see trailer before I buy ticket.", "I always check a short trailer before booking tickets."),
        ],
        "followups": [
            ("Do you prefer theaters or streaming at home?", "Streaming at home for comfort, though I love theaters for big sound and action scenes."),
            ("Who is your favorite actor or director?", "I love Bong Joon-ho because his films mix dark humor with sharp social commentary."),
        ],
    },
    "u22": {
        "traps": [
            ("I listen pop music when I go to work.", "I listen to upbeat pop music on my way to work."),
            ("Music makes my mood good when stressed.", "My favorite songs lift my mood whenever I feel stressed."),
        ],
        "followups": [
            ("Has your taste in music changed over time?", "Definitely—I used to listen mostly to loud hip-hop, but now I prefer calm indie and jazz."),
            ("Do you play any musical instruments?", "I don't play one well yet, though I'd love to learn acoustic guitar someday."),
        ],
    },
    "u23": {
        "traps": [
            ("I walk in riverside park every evening.", "I stroll through a riverside park near home every evening."),
            ("The park has many trees and big road.", "The park is packed with shady trees and wide trails."),
        ],
        "followups": [
            ("How does the park change with the seasons?", "In spring it's covered in cherry blossoms, while in autumn the golden leaves look amazing."),
            ("Do you ever go to the park alone?", "Yes, solo walks with a podcast are my favorite way to clear my head after work."),
        ],
    },
    "u24": {
        "traps": [
            ("I buy clothes when season changes.", "I shop for comfy clothes whenever the season changes."),
            ("If size is not good, I change it.", "I swap it right away with free returns if it doesn't fit."),
        ],
        "followups": [
            ("Do you follow fashion trends closely?", "Not really—I prefer timeless basics that I can mix and match for years."),
            ("What was a shopping mistake you made recently?", "I bought a sweater online without checking the fabric, and it turned out way too itchy."),
        ],
    },
    "u25": {
        "traps": [
            ("I order delivery food when I am tired.", "I order in through a delivery app on exhausting days."),
            ("I cooked dinner by myself from zero.", "I invited friends over and cooked dinner from scratch."),
        ],
        "followups": [
            ("What is your signature dish to cook?", "Probably garlic olive oil pasta—it takes fifteen minutes and always tastes great."),
            ("How often do you eat out?", "Usually once or twice on weekends to try new restaurants with friends."),
        ],
    },
    "u26": {
        "traps": [
            ("I went to hospital for cold last month.", "I went to a neighborhood clinic for a bad cold."),
            ("Waiting my turn is very boring.", "Waiting for my number to be called feels endless."),
        ],
        "followups": [
            ("Have you ever had a problem with mobile banking?", "Once my transfer limit was locked, so I had to visit a branch with my ID to reset it."),
            ("What do you look for in a good clinic?", "Short wait times, friendly doctors, and clear explanations without rushing."),
        ],
    },
    "u27": {
        "traps": [
            ("I separate plastic and paper before throw.", "I sort out plastic, paper, and cans before tossing them."),
            ("We must wash bottle and remove label.", "We have to rinse bottles and peel off the labels."),
        ],
        "followups": [
            ("What is the hardest part about recycling?", "Figuring out mixed packaging—like delivery boxes with tape and plastic coating."),
            ("Have recycling rules gotten stricter recently?", "Yes, our complex added separate bins for clear PET bottles, which actually works really well."),
        ],
    },
    "u28": {
        "traps": [
            ("All family meet and eat traditional food.", "My whole family gathers to share traditional dishes."),
            ("We departed early morning to avoid jam.", "We left at dawn to avoid heavy holiday traffic."),
        ],
        "followups": [
            ("What is your favorite holiday food?", "Definitely crispy Korean pancakes and warm rice cake soup—they always feel nostalgic."),
            ("What do you do during the rest of the holiday?", "After seeing relatives, I usually spend the last day resting at home before work resumes."),
        ],
    },
    "u29": {
        "traps": [
            ("My laptop does not turn on suddenly.", "It suddenly won't turn on and the screen stays blank."),
            ("Can I borrow other laptop during repair?", "Could I borrow a loaner device while it's being fixed?"),
        ],
        "followups": [
            ("[Q13 과거 경험] Have you ever returned a broken product?", "Yes, my wireless earbuds stopped charging after a week, and the store swapped them on the spot."),
            ("What do you check before buying electronics?", "I always check the warranty period and how close the nearest service center is."),
        ],
    },

    # ── FOREIGN INTERVIEW EDITION ─────────────────────────────────────────
    "u02": {
        "traps": [
            ("Thank you for inviting me in this interview.", "Thank you for having me today."),
            ("I changed hard problems to easy solutions.", "I turn complex issues into simple fixes."),
        ],
        "followups": [
            ("What sets you apart from other candidates?", "I combine hands-on analytical skills with fast, clear communication across teams."),
            ("How would your teammates describe you in one word?", "Proactive—I spot bottlenecks early and build practical fixes before being asked."),
        ],
    },
    "u16": {
        "traps": [
            ("This job is very fit with my career.", "This role aligns closely with my background."),
            ("I want to solve big problems with global team.", "I want to tackle large-scale problems with global teams."),
        ],
        "followups": [
            ("What do you know about our competitors?", "While others focus on features, your product stands out for speed and user simplicity."),
            ("What excites you most about this team?", "The chance to own high-impact launches and learn from peers across regions."),
        ],
    },
    "u08": {
        "traps": [
            ("We reduced support tickets 35 percent.", "We cut support tickets by 35% within a month."),
            ("It made activation rate higher.", "It improved activation rates by 18%."),
        ],
        "followups": [
            ("What was your exact individual contribution?", "I ran the funnel analysis, drafted the two-screen flow, and tracked post-launch metrics."),
            ("What would you do differently next time?", "I'd run a quick 5-user prototype test earlier to catch edge cases even faster."),
        ],
    },
    "u17": {
        "traps": [
            ("I made three teams to have same goal.", "I aligned three teams around one clear launch goal."),
            ("We launched without any delay.", "Clear updates helped us ship on time without delays."),
        ],
        "followups": [
            ("How do you handle a stakeholder who still disagrees?", "I align on a small, time-boxed test so real data—not opinions—guides the final call."),
            ("What is your approach to mentoring juniors?", "I give clear context first, let them own small tasks, and review together weekly."),
        ],
    },
    "u09": {
        "traps": [
            ("My weakness is I am too perfectionist.", "I used to over-polish early details, so I now timebox drafts."),
            ("I want to ask what I should do in 90 days.", "What does success look like in the first ninety days?"),
        ],
        "followups": [
            ("Tell me about a time you received tough feedback.", "A lead told me my updates were too long, so I switched to 3-bullet executive summaries."),
            ("How do you manage stress during peak periods?", "I break work into top-three priorities and communicate realistic timelines early."),
        ],
    },
    "u18": {
        "traps": [
            ("I thought the schedule was enough, so I lacked time.", "I underestimated the timeline and ran short on time."),
            ("I told my manager late because I tried to fix.", "I flagged the issue early and proposed two backup plans."),
        ],
        "followups": [
            ("How did your manager react when you flagged it?", "They appreciated the early transparency and immediately approved our phased plan."),
            ("How do you estimate timelines now?", "I break tasks into smaller milestones and add a 15–20% buffer for dependencies."),
        ],
    },
    "u19": {
        "traps": [
            ("I want to become an expert after 3 years.", "I aim to grow into a trusted domain expert here."),
            ("I will do my best if I join.", "If selected, I will take full ownership and prove results."),
        ],
        "followups": [
            ("Are you interviewing with other companies?", "I'm in early conversations elsewhere, though this role is my top choice for its scope."),
            ("When would you be available to start?", "I can start after a standard two-week notice period to ensure a smooth handoff."),
        ],
    },
    "u10": {
        "traps": [
            ("I will explain today's agenda now.", "Let me quickly walk you through today's main agenda."),
            ("Please explain your last point again.", "Could you clarify that last point to align everyone?"),
        ],
        "followups": [
            ("How do you keep remote meetings concise?", "I share a 3-point agenda beforehand and close every meeting with clear owners and dates."),
            ("What if a meeting goes off-topic?", "I politely park the side topic and suggest a quick follow-up thread on Slack."),
        ],
    },
    "u20": {
        "traps": [
            ("I send email to tell you our update.", "I am reaching out to share our latest project update."),
            ("Sorry for inconvenience, we fix soon.", "Sorry for the trouble; we will send a fix today."),
        ],
        "followups": [
            ("How do you handle an upset client over email?", "I acknowledge the impact directly, own the timeline for a fix, and follow up proactively."),
            ("What makes a great executive presentation?", "Leading with the bottom-line impact and three key numbers before diving into details."),
        ],
    },
}
