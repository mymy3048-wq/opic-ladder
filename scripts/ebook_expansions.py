"""IH~AL long-form real exam answers, exam prompts, and substitution tips per unit.

Used by scripts/generate_ebook.py to build a 2-page-per-unit layout:
  Page A: 5 short core sentences (IM~IH 3-second ladder drill)
  Page B: IH~AL long-form paragraph expansion + real exam prompt + word swap tips
"""

UNIT_EXPANSIONS = {
    # ── OPIC EDITION (11 Units) ───────────────────────────────────────────
    "u01": {
        "chapter": "PART 1 · Q1 고정 자기소개",
        "prompt_en": "Let's start the interview now. Tell me a little bit about yourself.",
        "prompt_ko": "인터뷰를 시작하겠습니다. 본인에 대해 간단히 소개해 주세요.",
        "level_tag": "IH ~ AL 실전 확장 답변 (35~45초)",
        "long_en": (
            "Hi Ava, nice to meet you! Actually, I've worked at an IT firm for three years as a data analyst. "
            "On a typical day, I analyze data daily to help my team make faster decisions. "
            "Honestly, work gets busy around deadlines, but my team is super kind and supportive, which makes a huge difference. "
            "After I get off work, I practice speaking English because I want to work on global projects someday. "
            "Overall, I feel satisfied with my career right now and I'm excited to keep growing."
        ),
        "long_ko": (
            "안녕하세요 Ava, 만나서 반가워요! 저는 사실 IT 회사에서 데이터 분석가로 3년째 일해 왔어요. "
            "평소에는 팀이 더 빠르게 의사결정하도록 매일 데이터를 분석해요. "
            "솔직히 마감 무렵엔 일이 바빠지지만, 우리 팀이 정말 친절하고 잘 도와줘서 큰 힘이 돼요. "
            "퇴근 후에는 언젠가 글로벌 프로젝트에 참여하고 싶어서 영어 말하기를 연습하고 있어요. "
            "전반적으로 지금 제 커리어에 만족하고 있고 계속 성장하고 싶어요."
        ),
        "swaps": [
            ("IT firm", "marketing agency / global bank / hospital / university"),
            ("analyze data", "design apps / manage clients / teach students / write reports"),
            ("three years", "six months / two years / almost five years"),
        ],
    },
    "u03": {
        "chapter": "PART 2 · 서베이 주제 ① 집 · 동네",
        "prompt_en": "You indicated that you live in an apartment. Describe your home and neighborhood in detail.",
        "prompt_ko": "아파트에 산다고 선택하셨네요. 집과 동네에 대해 자세히 묘사해 주세요.",
        "level_tag": "IH ~ AL 실전 확장 답변 (40~50초)",
        "long_en": (
            "Sure! I live in a cozy two-bedroom apartment near a subway station, so getting around is super convenient. "
            "What I love most about my place is the bright living room with big windows—sunlight pours in every morning. "
            "As for my neighborhood, it's pretty quiet during the week, yet there's a lively street with cafes and bakeries just five minutes away. "
            "Whenever I need a break, I grab a coffee at my favorite corner cafe and take a short walk along the tree-lined path. "
            "All in all, it feels safe, comfortable, and really easy to live in."
        ),
        "long_ko": (
            "물론이죠! 저는 지하철역 근처의 아늑한 투룸 아파트에 살아서 이동이 정말 편해요. "
            "집에서 가장 좋아하는 곳은 큰 창이 있는 밝은 거실인데, 매일 아침 햇살이 가득 들어와요. "
            "동네는 평일에는 꽤 조용하지만 5분만 걸어가면 카페와 빵집이 있는 활기찬 거리가 있어요. "
            "잠깐 쉬고 싶을 때마다 단골 코너 카페에서 커피를 사서 가로수길을 짧게 산책해요. "
            "전반적으로 안전하고 편안해서 살기 정말 좋은 곳이에요."
        ),
        "swaps": [
            ("two-bedroom apartment", "studio apartment / family house / townhouse"),
            ("near a subway station", "right next to a park / downtown / in a quiet suburb"),
            ("tree-lined path", "riverside trail / local park / quiet alley"),
        ],
    },
    "u11": {
        "chapter": "PART 2 · 서베이 주제 ② 카페 · 맛집",
        "prompt_en": "Tell me about your favorite cafe or restaurant. What makes it special to you?",
        "prompt_ko": "가장 좋아하는 카페나 식당에 대해 말해주세요. 어떤 점이 특별한가요?",
        "level_tag": "IH ~ AL 실전 확장 답변 (40~50초)",
        "long_en": (
            "Oh, I'd love to tell you about my go-to spot! I drop by a cozy cafe near home every weekend. "
            "It really stands out for rich coffee and a warm vibe, especially with the soft jazz playing in the background. "
            "When I get there, I usually order an iced latte and sit by the window to read or catch up on messages. "
            "The only downside is that it gets packed, so I book ahead because lines get long at lunch. "
            "Even so, I often recommend it to friends since the staff stay friendly and remember regular orders."
        ),
        "long_ko": (
            "아, 제 단골집을 꼭 소개하고 싶어요! 저는 주말마다 집 근처의 아늑한 카페에 들러요. "
            "진한 커피와 따뜻한 분위기로 정말 돋보이는데, 특히 은은한 재즈 음악이 흘러나오는 게 좋아요. "
            "가면 보통 아이스 라떼를 시키고 창가에 앉아서 책을 읽거나 밀린 연락을 확인해요. "
            "유일한 단점은 사람이 몰린다는 점이라 점심시간엔 줄이 길어서 미리 예약해요. "
            "그래도 직원들이 늘 친절하고 단골 메뉴도 기억해 줘서 친구들에게 자주 추천해요."
        ),
        "swaps": [
            ("an iced latte", "a hot americano / a matcha latte / pasta and salad"),
            ("a cozy cafe", "a small Italian bistro / a local bakery / a brunch spot"),
            ("soft jazz", "indie music / calm acoustic guitar / quiet chatter"),
        ],
    },
    "u04": {
        "chapter": "PART 2 · 서베이 주제 ③ 취미 · 주말 루틴",
        "prompt_en": "What do you usually do on weekends to relax? Walk me through your typical routine.",
        "prompt_ko": "주말에 쉬기 위해 보통 무엇을 하나요? 일반적인 주말 루틴을 알려주세요.",
        "level_tag": "IH ~ AL 실전 확장 답변 (40~50초)",
        "long_en": (
            "On weekends, I really try to recharge after a hectic week at work. "
            "Usually, I sleep in a bit on Saturday morning and then hit the gym or go for a light jog. "
            "In the afternoon, I like watching movies or listening to podcasts while doing small chores at home. "
            "Sometimes I meet up with close friends for dinner so we can catch up and laugh together. "
            "Keeping a simple balance between rest and light activity helps me feel refreshed for Monday."
        ),
        "long_ko": (
            "주말에는 정신없던 평일 업무 후에 꼭 재충전하려고 해요. "
            "보통 토요일 아침엔 늦잠을 조금 자고 헬스장에 가거나 가볍게 조깅을 해요. "
            "오후에는 집안일을 조금 하면서 영화를 보거나 팟캐스트를 듣는 걸 좋아해요. "
            "가끔은 친한 친구들과 저녁을 먹으며 근황을 나누고 실컷 웃기도 해요. "
            "휴식과 가벼운 활동의 균형을 단순하게 유지하면 월요일이 훨씬 상쾌해져요."
        ),
        "swaps": [
            ("hit the gym", "go hiking / play tennis / take a yoga class"),
            ("watching movies", "reading novels / cooking new recipes / playing games"),
            ("close friends", "my family / college buddies / my coworkers"),
        ],
    },
    "u13": {
        "chapter": "PART 2 · 서베이 주제 ④ 건강 · 운동",
        "prompt_en": "How do you stay healthy and manage stress these days? Has your routine changed recently?",
        "prompt_ko": "요즘 건강을 유지하고 스트레스를 어떻게 관리하나요? 최근 루틴에 변화가 있나요?",
        "level_tag": "IH ~ AL 실전 확장 답변 (40~50초)",
        "long_en": (
            "To be honest, I didn't care much about health a few years ago, but now I take it seriously. "
            "I work out three times a week to stay fit, mostly mixing weight training with light cardio. "
            "On stressful days, walking in the park clears my head after work way better than scrolling on my phone. "
            "I've also cut back on late snacks and drink more water, and I stretch for ten minutes every morning to start the day light. "
            "Most importantly, getting enough sleep boosts my focus the next day, so I try to stick to a steady bedtime."
        ),
        "long_ko": (
            "솔직히 몇 년 전엔 건강을 별로 안 챙겼는데 이제는 진지하게 관리해요. "
            "체력을 유지하려고 주 3회 운동하는데, 주로 웨이트와 가벼운 유산소를 섞어서 해요. "
            "스트레스 받는 날엔 폰을 보는 것보다 퇴근 후 공원을 걷는 게 머리가 훨씬 빨리 맑아져요. "
            "야식도 줄이고 물을 더 마시며, 아침마다 10분 스트레칭으로 하루를 가볍게 시작해요. "
            "무엇보다 충분히 자면 다음 날 집중력이 확 올라가서 일정한 취침 시간을 지키려 해요."
        ),
        "swaps": [
            ("weight training", "swimming / Pilates / cycling / running"),
            ("three times a week", "every other day / four times a week / every morning"),
            ("late snacks", "sugary drinks / fast food / too much caffeine"),
        ],
    },
    "u05": {
        "chapter": "PART 2 · 서베이 주제 ⑤ 여행 최근 경험",
        "prompt_en": "Tell me about a memorable trip you took recently. What happened and why do you still remember it?",
        "prompt_ko": "최근에 다녀온 기억에 남는 여행에 대해 말해주세요. 무슨 일이 있었고 왜 기억에 남나요?",
        "level_tag": "IH ~ AL 실전 확장 답변 (45~55초 · 과거 시제 핵심)",
        "long_en": (
            "One trip that really stands out in my mind is my weekend getaway to Jeju Island last fall. "
            "I went there with two close friends to escape the busy city and enjoy nature. "
            "On the first day, we drove along the coast, took tons of photos, and tried fresh local seafood at a small market. "
            "Funny enough, our original hiking plan got canceled due to strong winds, so we stumbled upon a hidden ocean-view cafe instead. "
            "Looking back, that unexpected change actually made the trip even more relaxing and unforgettable."
        ),
        "long_ko": (
            "제 기억에 가장 생생하게 남는 여행은 작년 가을에 다녀온 제주도 주말 여행이에요. "
            "바쁜 도시를 벗어나 자연을 즐기려고 친한 친구 두 명과 함께 갔어요. "
            "첫날에는 해안 도로를 따라 드라이브하며 사진도 엄청 찍고, 작은 시장에서 신선한 현지 해산물도 먹었어요. "
            "재밌게도 강풍 때문에 원래 등산 계획이 취소됐는데, 대신 숨겨진 오션뷰 카페를 우연히 발견했어요. "
            "돌아보면 그 예상치 못한 변경 덕분에 여행이 오히려 더 여유롭고 잊지 못할 추억이 됐어요."
        ),
        "swaps": [
            ("Jeju Island", "Busan / Tokyo / Gangneung / Europe"),
            ("two close friends", "my family / my partner / myself (solo)"),
            ("fresh local seafood", "street food / famous ramen / traditional BBQ"),
        ],
    },
    "u12": {
        "chapter": "PART 3 · 돌발 주제 ① 스마트폰 · IT 기술",
        "prompt_en": "How has technology or smartphones changed your daily life? Are there any downsides?",
        "prompt_ko": "기술이나 스마트폰이 일상을 어떻게 바꿨나요? 단점도 있나요?",
        "level_tag": "IH ~ AL 실전 확장 답변 (40~50초)",
        "long_en": (
            "Honestly, it's hard to imagine daily life without a smartphone these days. "
            "First off, I rely on my phone to check news on my commute, and mobile apps speed up payments and daily banking so I barely carry cash anymore. "
            "For work, I access files anywhere using cloud storage, which saves a ton of time. "
            "That said, constant notifications can be distracting, so I turn on silent mode when alerts pile up. "
            "I also put away screens before bed to rest my eyes and sleep better."
        ),
        "long_ko": (
            "솔직히 요즘은 스마트폰 없는 일상을 상상하기 어려워요. "
            "우선 출근길 뉴스 확인을 폰에 의존하고, 모바일 앱 덕분에 결제와 은행 업무가 빨라져 현금을 거의 안 들고 다녀요. "
            "일할 때도 클라우드 저장소로 어디서나 파일을 열 수 있어 시간이 엄청 절약돼요. "
            "다만 끊임없는 알림이 방해될 수 있어서 알림이 쌓이면 방해금지 모드를 켜요. "
            "또 눈의 피로를 줄이고 잘 자려고 자기 전에는 화면을 치워둬요."
        ),
        "swaps": [
            ("check news", "listen to podcasts / check schedules / study English"),
            ("cloud storage", "AI tools / shared calendars / messaging apps"),
            ("silent mode", "Do Not Disturb mode / airplane mode / app timers"),
        ],
    },
    "u14": {
        "chapter": "PART 3 · 돌발 주제 ② 날씨 · 계절 · 교통",
        "prompt_en": "Tell me about a time when bad weather or traffic disrupted your plans.",
        "prompt_ko": "궂은 날씨나 교통 체증 때문에 계획에 차질이 생겼던 경험을 말해주세요.",
        "level_tag": "IH ~ AL 실전 확장 답변 (40~50초)",
        "long_en": (
            "Normally, I love autumn best for its crisp, cool breeze, and I usually take the subway to beat rush-hour traffic. "
            "However, last week I decided to take a bus to a client meeting, and everything went wrong at once. "
            "Rain poured suddenly, so I grabbed an umbrella nearby, and the roads turned into a parking lot. "
            "The bus ran late, so I nearly missed my meeting—I had to jump off and sprint to the nearest subway station! "
            "Since then, I always check the forecast before leaving and give myself an extra fifteen minutes."
        ),
        "long_ko": (
            "평소에 저는 선선한 바람이 부는 가을을 제일 좋아하고, 출근길 정체를 피하려고 보통 지하철을 타요. "
            "그런데 지난주에 미팅 가면서 버스를 탔다가 모든 게 한꺼번에 꼬여버렸어요. "
            "갑자기 소나기가 쏟아져서 근처에서 우산을 샀는데 도로가 완전히 마비됐거든요. "
            "버스가 지연돼서 약속에 하마터면 늦을 뻔했고, 결국 내려서 가장 가까운 지하철역까지 전력 질주했어요! "
            "그 뒤로 집을 나서기 전에 항상 일기예보를 확인하고 15분 여유를 두고 출발해요."
        ),
        "swaps": [
            ("autumn", "spring / winter / early summer"),
            ("a client meeting", "a job interview / a movie with friends / a doctor's appointment"),
            ("the subway", "the express train / my bike / walking"),
        ],
    },
    "u06": {
        "chapter": "PART 3 · 돌발/경험 ③ 문제 해결 (AL 결정타)",
        "prompt_en": "Describe an unexpected problem you faced recently and how you resolved it.",
        "prompt_ko": "최근 겪었던 예상치 못한 문제와 그것을 어떻게 해결했는지 설명해 주세요.",
        "level_tag": "IH ~ AL 실전 확장 답변 (45~55초 · 돌발 만능 스토리)",
        "long_en": (
            "Actually, I ran into a pretty stressful situation just last month right before an important presentation. "
            "When I opened my laptop that morning, I realized the latest slide file hadn't synced properly. "
            "For a second I panicked, but instead of wasting time, I stayed calm and called a teammate right away. "
            "Together we recovered an earlier backup from email and quickly updated the key numbers in twenty minutes. "
            "In the end, the presentation went smoothly, and it taught me to always double-check backups the night before."
        ),
        "long_ko": (
            "사실 바로 지난달에 중요한 발표 직전에 꽤 당황스러운 상황을 겪었어요. "
            "그날 아침 노트북을 열었더니 최신 발표 파일이 제대로 동기화되지 않았더라고요. "
            "잠깐 패닉이 왔지만 시간을 허비하는 대신 침착하게 바로 팀원에게 전화했어요. "
            "함께 이메일에서 이전 백업본을 복구하고 20분 만에 핵심 수치를 빠르게 다시 채웠어요. "
            "결국 발표는 무사히 끝났고, 전날 밤에 항상 백업을 이중 확인하는 습관이 생겼어요."
        ),
        "swaps": [
            ("presentation", "flight booking / hotel check-in / online order"),
            ("a teammate", "customer service / my friend / the front desk"),
            ("backups", "confirmation emails / receipts / schedules"),
        ],
    },
    "u07": {
        "chapter": "PART 4 · Q11~Q13 롤플레이 3콤보",
        "prompt_en": "Q11: Ask 3–4 questions about a reservation. / Q12: Explain a sudden problem and offer 2 alternatives.",
        "prompt_ko": "Q11: 예약 관련 질문 3~4개 하기 / Q12: 갑작스러운 문제 설명 및 대안 2가지 제시하기",
        "level_tag": "Q11~12 롤플레이 실전 대본 (전화/문의 만능)",
        "long_en": (
            "[Q11 질문하기] Hi, I'm calling to check a few details before booking. "
            "First, is there any availability this Saturday afternoon? Also, how much is the total fee, and do you offer free parking? "
            "Lastly, what's your cancellation policy just in case my schedule changes?\n"
            "[Q12 문제+대안] Hi, I'm really sorry about this, but something urgent came up at work and I can't make it today. "
            "Would it be possible to reschedule for next Tuesday instead? If not, could I transfer the reservation to a friend or get a partial refund? "
            "Thanks so much for your help!"
        ),
        "long_ko": (
            "[Q11 질문하기] 안녕하세요, 예약 전에 몇 가지 확인하려고 전화드렸습니다. "
            "먼저 이번 주 토요일 오후에 자리가 있나요? 또 총 요금이 얼마이고 무료 주차가 가능한가요? "
            "마지막으로 일정이 바뀔 경우 취소 규정은 어떻게 되나요?\n"
            "[Q12 문제+대안] 안녕하세요, 정말 죄송하지만 회사에 급한 일이 생겨서 오늘 못 가게 됐습니다. "
            "혹시 다음 주 화요일로 일정을 변경할 수 있을까요? 어렵다면 친구에게 양도하거나 부분 환불이 가능할까요? "
            "도와주셔서 정말 감사합니다!"
        ),
        "swaps": [
            ("this Saturday afternoon", "next Friday evening / tomorrow morning"),
            ("free parking", "a group discount / vegetarian options / Wi-Fi"),
            ("next Tuesday", "this Sunday / later this week"),
        ],
    },
    "u15": {
        "chapter": "PART 4 · Q14~Q15 IH·AL 비교 & 사회 이슈",
        "prompt_en": "How have shopping or work habits changed compared to the past? What trends do you expect in the future?",
        "prompt_ko": "과거와 비교해 쇼핑이나 근무 습관이 어떻게 변했나요? 앞으로 어떤 트렌드를 예상하나요?",
        "level_tag": "AL 결정타 실전 확장 답변 (45~55초)",
        "long_en": (
            "That's a great question—honestly, everyday habits have shifted dramatically over the past few years. "
            "For instance, I used to shop in stores for almost everything, but now I order online because next-day delivery is so convenient. "
            "At the same time, far more people work remotely than a few years ago, which gives us much better flexibility. "
            "Another big shift is that young people today value experiences over owning things, and even though our neighborhood changed a lot, it still kept its charm. "
            "Looking ahead, I expect eco-friendly habits to spread even further as more people care about sustainability."
        ),
        "long_ko": (
            "정말 좋은 질문이네요—솔직히 지난 몇 년간 일상 습관이 극적으로 변했어요. "
            "예를 들어 예전에는 거의 모든 걸 매장에서 샀지만, 이제는 익일 배송이 너무 편해서 온라인으로 주문해요. "
            "동시에 몇 년 전보다 재택근무를 하는 사람이 훨씬 많아져서 유연성이 크게 좋아졌어요. "
            "또 하나의 큰 변화는 요즘 젊은 세대가 물건 소유보다 경험을 중시한다는 점이고, 동네가 많이 변했어도 정겨운 매력은 그대로예요. "
            "앞으로는 지속가능성에 관심이 커지면서 친환경 습관이 더 널리 퍼질 거라고 봐요."
        ),
        "swaps": [
            ("shop in stores", "watch TV at home / rent DVDs / buy paper books"),
            ("work remotely", "use AI assistants / take online classes / travel solo"),
            ("eco-friendly habits", "digital payments / flexible work / health tech"),
        ],
    },
    "u21": {
        "chapter": "PART 2 · 서베이 주제 ⑤ 영화 · 넷플릭스",
        "prompt_en": "Tell me about the types of movies you enjoy watching. What is your usual movie routine?",
        "prompt_ko": "어떤 장르의 영화를 즐겨 보나요? 보통 영화를 보는 루틴을 알려주세요.",
        "level_tag": "IH ~ AL 실전 확장 답변 (40~50초)",
        "long_en": (
            "Actually, watching movies is my favorite way to unwind after a long week. "
            "I watch movies at home every Friday night with snacks, though I still hit the theater for big blockbusters. "
            "I am drawn to gripping thrillers and light comedies depending on how tired I feel. "
            "I always check a short trailer before booking tickets so I don't end up disappointed. "
            "In fact, the film I saw last week had a wild plot twist, so I chatted with friends about the ending right after."
        ),
        "long_ko": (
            "사실 영화 감상은 긴 한 주를 마치고 쉬는 제 최애 방법이에요. "
            "매주 금요일 밤마다 집에서 간식과 함께 영화를 보고, 대작 블록버스터는 여전히 영화관에 가서 봐요. "
            "피곤한 정도에 따라 몰입감 있는 스릴러나 가벼운 코미디에 끌려요. "
            "실망하지 않으려고 표를 예매하기 전에 항상 짧은 예고편을 확인해요. "
            "실제로 지난주에 본 영화는 엄청난 반전이 있어서 끝나자마자 친구들과 엔딩에 대해 한참 수다를 떨었어요."
        ),
        "swaps": [
            ("gripping thrillers", "sci-fi films / romantic comedies / documentaries"),
            ("every Friday night", "on Sunday afternoons / whenever I have free time"),
            ("a short trailer", "audience ratings / spoiler-free reviews"),
        ],
    },
    "u22": {
        "chapter": "PART 2 · 서베이 주제 ⑥ 음악 · 콘서트",
        "prompt_en": "What kind of music do you like listening to? Tell me about a memorable concert or listening habit.",
        "prompt_ko": "어떤 음악을 즐겨 듣나요? 기억에 남는 콘서트나 평소 음악 감상 습관을 말해주세요.",
        "level_tag": "IH ~ AL 실전 확장 답변 (40~50초)",
        "long_en": (
            "Honestly, music is playing in the background for most of my day. "
            "I listen to upbeat pop music on my way to work to wake myself up, and I pick different playlists depending on my mood. "
            "When I need to concentrate, I put on soft jazz to stay focused at work without getting distracted. "
            "Speaking of live music, the live concert I went to last year was electric—everyone sang along from start to finish. "
            "Overall, my favorite songs lift my mood whenever I feel stressed."
        ),
        "long_ko": (
            "솔직히 하루 대부분 음악이 배경으로 흘러나와요. "
            "잠을 깨려고 출근길에 신나는 팝 음악을 듣고, 기분에 따라 다른 플레이리스트를 골라 틀어요. "
            "집중이 필요할 때는 산만해지지 않도록 일할 때 잔잔한 재즈를 틀어둬요. "
            "라이브 음악 얘기가 나와서 말인데, 작년에 갔던 콘서트는 열기가 정말 대단해서 모두가 처음부터 끝까지 떼창했어요. "
            "전반적으로 좋아하는 노래를 들으면 스트레스 받을 때마다 기분이 확 풀려요."
        ),
        "swaps": [
            ("upbeat pop music", "indie rock / R&B / K-pop / hip-hop"),
            ("soft jazz", "lo-fi beats / classical piano / acoustic guitar"),
            ("live concert", "music festival / jazz bar / street busking"),
        ],
    },
    "u23": {
        "chapter": "PART 2 · 서베이 주제 ⑦ 공원 산책",
        "prompt_en": "Describe a park you visit often. What do you usually see and do there?",
        "prompt_ko": "자주 가는 공원을 묘사해 주세요. 그곳에서 주로 무엇을 보고 하나요?",
        "level_tag": "IH ~ AL 실전 확장 답변 (40~50초)",
        "long_en": (
            "I'm really lucky to have a great green space nearby—I stroll through a riverside park near home every evening. "
            "The park is packed with shady trees and wide trails, so it never feels too crowded even after work. "
            "When the weather is nice, I spread out a mat and picnic with friends on weekends, grabbing coffee and bakery snacks. "
            "On quiet days, I sometimes sit on a bench and watch people pass by with their dogs. "
            "Honestly, getting fresh air melts my daily stress away better than anything else."
        ),
        "long_ko": (
            "근처에 좋은 녹지 공간이 있어서 정말 행운이에요—매일 저녁 집 근처 강변 공원을 산책해요. "
            "그 공원은 그늘진 나무와 넓은 산책로로 가득해서 퇴근 후에도 너무 붐비지 않아요. "
            "날씨가 좋은 주말에는 커피와 빵을 사서 돗자리를 펴고 친구들과 피크닉을 즐겨요. "
            "조용한 날엔 가끔 벤치에 앉아 강아지들과 지나가는 사람들을 구경하기도 해요. "
            "솔직히 신선한 공기를 마시면 다른 어떤 것보다 하루 스트레스가 사르르 녹아내려요."
        ),
        "swaps": [
            ("a riverside park", "a neighborhood park / a botanical garden / a lake trail"),
            ("picnic with friends", "ride a bike / walk my dog / read a book"),
            ("every evening", "every Sunday morning / right after dinner"),
        ],
    },
    "u24": {
        "chapter": "PART 2 · 서베이 주제 ⑧ 쇼핑 · 패션",
        "prompt_en": "How do you usually shop for clothes or shoes? Tell me about a recent purchase you loved.",
        "prompt_ko": "옷이나 신발은 보통 어떻게 쇼핑하나요? 최근 마음에 들었던 구매 경험을 말해주세요.",
        "level_tag": "IH ~ AL 실전 확장 답변 (40~50초)",
        "long_en": (
            "I shop for comfy clothes whenever the season changes, mostly sticking to clean, minimal basics. "
            "For everyday items, I always compare reviews and prices online before checking out so I get good value. "
            "However, I prefer to try on shoes in person before buying because sizing can vary so much by brand. "
            "Actually, I scored a great jacket on sale last month for almost half price, and I've worn it nonstop since then. "
            "Even if I order online, I swap it right away with free returns if it doesn't fit."
        ),
        "long_ko": (
            "저는 계절이 바뀔 때마다 편한 옷을 쇼핑하는데, 주로 깔끔하고 미니멀한 기본템을 고르는 편이에요. "
            "일상 아이템은 가성비를 따지려고 결제 전에 항상 온라인 후기와 가격을 비교해요. "
            "하지만 브랜드마다 사이즈 차이가 커서 신발은 꼭 매장에서 직접 신어보고 사요. "
            "실제로 지난달 세일에서 멋진 재킷을 거의 반값에 득템했는데 그 뒤로 계속 입고 다녀요. "
            "온라인으로 시켜도 안 맞으면 무료 반품으로 바로 교환해요."
        ),
        "swaps": [
            ("comfy clothes", "casual wear / office outfits / athletic gear"),
            ("a great jacket", "white sneakers / a wool coat / a leather bag"),
            ("last month", "during Black Friday / last weekend"),
        ],
    },
    "u25": {
        "chapter": "PART 2 · 서베이 주제 ⑨ 요리 · 배달음식",
        "prompt_en": "Do you prefer cooking at home or ordering delivery? Describe your typical eating habits.",
        "prompt_ko": "집에서 요리하는 것과 배달음식 중 무엇을 선호하나요? 평소 식습관을 설명해 주세요.",
        "level_tag": "IH ~ AL 실전 확장 답변 (40~50초)",
        "long_en": (
            "To be honest, I do a mix of both depending on my energy level! "
            "I mostly cook simple meals at home on weekdays, like stir-fried veggies or quick rice bowls, and I follow YouTube recipes to try out new pasta dishes on weekends. "
            "Of course, I order in through a delivery app on exhausting days when I'm too tired to wash dishes. "
            "Just last weekend, I invited friends over and cooked dinner from scratch, and everyone loved it. "
            "All in all, cooking at home saves money and keeps my diet balanced."
        ),
        "long_ko": (
            "솔직히 체력 상태에 따라 둘 다 섞어서 해요! "
            "평일에는 야채볶음이나 덮밥처럼 집에서 간단한 요리를 주로 해 먹고, 주말에는 유튜브 레시피를 따라 새 파스타 요리를 시도해 봐요. "
            "물론 설거지할 힘도 없을 만큼 지친 날엔 배달 앱으로 시켜 먹어요. "
            "바로 지난 주말에는 친구들을 초대해 처음부터 직접 저녁을 요리했는데 다들 정말 좋아했어요. "
            "종합하면 집밥이 식비도 아끼고 식단 균형도 지켜줘요."
        ),
        "swaps": [
            ("pasta dishes", "Korean stews / curry / salads / tacos"),
            ("a delivery app", "Baemin / Coupang Eats / local takeout"),
            ("friends", "my family / my coworkers / my partner"),
        ],
    },
    "u26": {
        "chapter": "PART 3 · 돌발 주제 ③ 은행 · 병원",
        "prompt_en": "How often do you visit banks or clinics? How has using them changed compared to the past?",
        "prompt_ko": "은행이나 병원은 얼마나 자주 가나요? 과거와 비교해 이용 방식이 어떻게 달라졌나요?",
        "level_tag": "IH ~ AL 실전 확장 답변 (40~50초)",
        "long_en": (
            "Honestly, I handle most banking tasks on my phone these days, from transfers to checking statements. "
            "Still, I visit a local branch once in a while for card replacements or loan consultations, and waiting for my number to be called always feels endless. "
            "Clinics are pretty similar—last month I went to a neighborhood clinic for a bad cold and saw the doctor in ten minutes. "
            "Compared to a few years ago, booking apps cut down wait times way more than before, which makes everyday errands so much smoother."
        ),
        "long_ko": (
            "솔직히 요즘은 이체부터 명세서 확인까지 대부분의 은행 업무를 폰으로 처리해요. "
            "그래도 카드 재발급이나 대출 상담 때문에 가끔 동네 지점에 가는데, 번호가 불리길 기다리는 시간은 늘 끝없이 느껴져요. "
            "병원도 비슷한데 지난달 심한 감기로 동네 의원에 갔을 때 10분 만에 진료를 봤어요. "
            "몇 년 전과 비교하면 예약 앱 덕분에 대기 시간이 훨씬 줄어서 일상 볼일이 정말 수월해졌어요."
        ),
        "swaps": [
            ("card replacements", "opening an account / foreign exchange / loans"),
            ("a bad cold", "a dental checkup / a health screening / allergies"),
            ("ten minutes", "fifteen minutes / right on time"),
        ],
    },
    "u27": {
        "chapter": "PART 3 · 돌발 주제 ④ 재활용 · 환경",
        "prompt_en": "How does recycling work in your neighborhood? What do you personally do to help the environment?",
        "prompt_ko": "동네에서 분리수거는 어떻게 하나요? 환경을 위해 개인적으로 실천하는 습관이 있나요?",
        "level_tag": "IH ~ AL 실전 확장 답변 (40~50초)",
        "long_en": (
            "Recycling is super strict here in Korea! My apartment complex collects recyclables every Tuesday evening. "
            "Before taking everything downstairs, I sort out plastic, paper, and cans before tossing them into separate bins. "
            "On top of that, we have to rinse bottles and peel off the labels so they can be processed properly. "
            "In my daily routine, I also carry a tumbler to cut back on paper cups at cafes. "
            "Honestly, it takes effort, yet small habits really protect nature in the long run."
        ),
        "long_ko": (
            "한국은 분리수거가 정말 철저해요! 우리 아파트 단지는 매주 화요일 저녁마다 재활용품을 수거해요. "
            "아래로 들고 내려가기 전에 플라스틱·종이·캔을 각각 분류해서 따로 버려요. "
            "게다가 제대로 재활용되도록 페트병은 헹구고 라벨도 떼어내야 해요. "
            "일상에서도 카페에서 종이컵을 줄이려고 개인 텀블러를 가지고 다녀요. "
            "솔직히 수고가 들긴 하지만 작은 습관이 장기적으로 자연을 지킨다고 믿어요."
        ),
        "swaps": [
            ("every Tuesday", "every Thursday / twice a week / on weekends"),
            ("a tumbler", "a reusable eco-bag / cloth bags"),
            ("paper cups", "plastic bags / single-use containers"),
        ],
    },
    "u28": {
        "chapter": "PART 3 · 돌발 주제 ⑤ 명절 · 가족 모임",
        "prompt_en": "Tell me about a major holiday in your country. How do people celebrate it, and how has it changed?",
        "prompt_ko": "한국의 대표 명절을 소개해 주세요. 어떻게 보내는지, 예전과 어떻게 달라졌는지 말해주세요.",
        "level_tag": "IH ~ AL 실전 확장 답변 (40~50초)",
        "long_en": (
            "Our biggest holidays in Korea are Chuseok and Seollal, which are all about spending time with loved ones. "
            "Every holiday, my whole family gathers to share traditional dishes like songpyeon and savory pancakes. "
            "What I enjoy most is that we catch up with relatives and laugh over old stories late into the night. "
            "Last Chuseok, we left at dawn to avoid heavy holiday traffic on the highway, and we arrived in half the usual time! "
            "That said, these days many families travel instead of staying home, so holiday traditions are becoming much more relaxed."
        ),
        "long_ko": (
            "한국의 가장 큰 명절은 추석과 설날인데, 사랑하는 사람들과 시간을 보내는 날이에요. "
            "명절마다 온 가족이 모여 송편이나 전 같은 전통 음식을 함께 나눠 먹어요. "
            "제가 제일 좋아하는 건 밤늦게까지 친척들과 근황을 나누며 옛 이야기로 웃는 시간이에요. "
            "지난 추석엔 고속도로 명절 정체를 피하려고 새벽에 출발해서 평소 절반 시간 만에 도착했어요! "
            "다만 요즘은 집에 머무는 대신 가족 여행을 가는 사람도 많아서 명절 분위기가 훨씬 여유로워지고 있어요."
        ),
        "swaps": [
            ("songpyeon and savory pancakes", "rice cake soup (tteokguk) / braised short ribs"),
            ("left at dawn", "took the KTX train / drove the night before"),
            ("travel", "go camping / stay at a hotel / rest at home"),
        ],
    },
    "u29": {
        "chapter": "PART 4 · Q11~Q13 롤플레이 #2 기기 고장",
        "prompt_en": "Q11: Call a store about a broken device and ask 3–4 questions. / Q12: Offer a practical alternative.",
        "prompt_ko": "Q11: 고장 난 기기 문의 전화(질문 3~4개) / Q12: 수리 기간 중 실용적인 대안 요청하기",
        "level_tag": "Q11~12 기기 고장 롤플레이 실전 대본",
        "long_en": (
            "[Q11 문의·질문] Hi, I am calling about a laptop I bought last week at your store. "
            "This morning, it suddenly won't turn on and the screen stays blank even though it's fully charged. "
            "Can I get a free repair or swap under warranty? Also, how many days does a repair usually take?\n"
            "[Q12 대안 요청] Since I need a laptop for work every day, could I borrow a loaner device while it's being fixed? "
            "If not, I'd prefer an immediate exchange for a new unit. Should I bring my receipt to the service center today? Thanks!"
        ),
        "long_ko": (
            "[Q11 문의·질문] 안녕하세요, 지난주 귀사 매장에서 산 노트북 문제 때문에 전화드렸습니다. "
            "오늘 아침 완전히 충전됐는데도 갑자기 전원이 안 켜지고 화면이 계속 까맣게 나와요. "
            "보증 기간 내 무료 수리나 새 제품 교환이 가능한가요? 또 수리는 보통 며칠 걸리나요?\n"
            "[Q12 대안 요청] 매일 업무에 노트북이 꼭 필요해서 수리되는 동안 대여용 기기를 빌릴 수 있을까요? "
            "어렵다면 새 제품으로 즉시 교환을 원합니다. 오늘 영수증을 챙겨서 서비스센터로 가면 되나요? 감사합니다!"
        ),
        "swaps": [
            ("a laptop", "a smartphone / a coffee machine / a desk chair"),
            ("won't turn on", "makes a loud noise / stopped charging / arrived damaged"),
            ("a loaner device", "express shipping / a full refund / store credit"),
        ],
    },

    # ── FOREIGN INTERVIEW EDITION (9 Units) ───────────────────────────────
    "u02": {
        "chapter": "STEP 1 · 오프닝 & 1분 자기소개",
        "prompt_en": "Thank you for joining us today. Could you walk me through your background?",
        "prompt_ko": "오늘 면접에 참여해 주셔서 감사합니다. 본인 경력을 간단히 소개해 주시겠어요?",
        "level_tag": "외국계 1분 자기소개 모범 답변 (45초)",
        "long_en": (
            "Thank you for having me today—I'm really excited to be here. "
            "Over the past three years, I've focused on turning complex issues into simple fixes for cross-functional teams. "
            "In my current role, I automated repetitive reporting tasks and saved five hours weekly for our operations group. "
            "Colleagues often say I learn fast and take initiative at work, especially when requirements are ambiguous. "
            "I'm eager to bring that hands-on mindset here and contribute immediately to your upcoming product goals."
        ),
        "long_ko": (
            "오늘 초대해 주셔서 감사합니다—이 자리에 오게 되어 정말 기쁩니다. "
            "지난 3년간 저는 여러 유관 부서의 복잡한 문제를 단순한 해결책으로 바꾸는 일에 집중해 왔습니다. "
            "현재 직무에서는 반복 보고 업무를 자동화해 운영팀의 시간을 매주 5시간 절약했습니다. "
            "동료들은 특히 요구사항이 불명확할 때 제가 빠르게 배우고 주도적으로 일한다고 평가합니다. "
            "이런 실행력을 바탕으로 귀사의 제품 목표에 즉시 기여하고 싶습니다."
        ),
        "swaps": [
            ("three years", "two years / five years / my internships"),
            ("reporting tasks", "onboarding workflows / QA checks / customer tickets"),
            ("five hours weekly", "20% of costs / ten hours a month / response time in half"),
        ],
    },
    "u16": {
        "chapter": "STEP 2 · 지원 동기 & 회사·직무 핏",
        "prompt_en": "Why do you want to join our company, and why this specific role?",
        "prompt_ko": "왜 우리 회사에 지원하셨나요? 그리고 왜 이 직무인가요?",
        "level_tag": "외국계 지원 동기 모범 답변 (40초)",
        "long_en": (
            "I applied because I truly admire your user-first product culture and rapid iteration speed. "
            "On top of that, this role aligns closely with my data analysis background and cross-team experience. "
            "I've been looking for an environment where I can tackle large-scale problems with global teams rather than working in a silo. "
            "In fact, trying your latest feature last month convinced me of your growth potential. "
            "With my background, I'm confident I can speed up team execution from day one."
        ),
        "long_ko": (
            "귀사의 사용자 중심 제품 철학과 빠른 실행 속도에 깊이 공감해 지원했습니다. "
            "게다가 이 직무는 제 데이터 분석 경력 및 협업 경험과 정확히 맞닿아 있습니다. "
            "단절된 환경이 아니라 글로벌 팀과 함께 규모 있는 문제를 풀 수 있는 곳을 찾고 있었습니다. "
            "실제로 지난달 귀사의 최신 기능을 써보며 성장 가능성을 확신했습니다. "
            "제 경험을 살려 입사 첫날부터 팀의 실행 속도를 높일 자신이 있습니다."
        ),
        "swaps": [
            ("data analysis", "product design / backend engineering / B2B sales / marketing"),
            ("latest feature", "mobile app / enterprise platform / recent campaign"),
            ("team execution", "client onboarding / release cycles / revenue growth"),
        ],
    },
    "u08": {
        "chapter": "STEP 3 · STAR 정량 성과 & 문제 해결",
        "prompt_en": "Tell me about a project where you delivered measurable impact under tight constraints.",
        "prompt_ko": "제한된 조건 속에서 정량적인 성과를 냈던 프로젝트 경험을 말씀해 주세요.",
        "level_tag": "STAR 구조 모범 답변 (50초)",
        "long_en": (
            "Sure! Last quarter, our team faced a 30% drop in onboarding completion right before a major launch. "
            "I dug into user logs and discovered that customers were dropping off at a confusing verification step. "
            "I partnered with design and engineering to simplify the flow from five screens down to two. "
            "As a result, we cut support tickets by 35% and improved activation rates by 18% within a single month. "
            "That project reinforced how much impact small, data-backed fixes can create."
        ),
        "long_ko": (
            "물론입니다! 지난 분기 주요 출시 직전에 온보딩 완료율이 30% 급락하는 문제를 겪었습니다. "
            "사용자 로그를 분석해 보니 복잡한 인증 단계에서 이탈이 집중되고 있었습니다. "
            "디자인·개발팀과 협업해 5단계였던 화면을 2단계로 단순화했습니다. "
            "그 결과 한 달 만에 CS 문의를 35% 줄이고 활성화율을 18% 끌어올렸습니다. "
            "데이터에 기반한 작은 개선이 얼마나 큰 임팩트를 만드는지 체감한 경험이었습니다."
        ),
        "swaps": [
            ("onboarding completion", "checkout conversion / email open rates / page speed"),
            ("35%", "25% / 40% / half"),
            ("activation rates", "retention / sales pipeline / customer satisfaction"),
        ],
    },
    "u17": {
        "chapter": "STEP 4 · 리더십 · 협업 · 타 부서 설득",
        "prompt_en": "Give me an example of how you aligned stakeholders with conflicting priorities.",
        "prompt_ko": "이해관계가 다른 부서나 동료들을 설득하고 조율했던 경험을 말씀해 주세요.",
        "level_tag": "협업·리더십 모범 답변 (45초)",
        "long_en": (
            "During a major product rollout, I aligned three teams—marketing, design, and engineering—around one clear launch goal. "
            "Early on, opinions clashed over scope, so I built consensus with data by sharing customer impact numbers instead of personal preferences. "
            "To keep momentum high, I reprioritized tasks to ease pressure on engineers and mentored junior teammates weekly to help them onboard faster. "
            "In the end, clear updates helped us ship on time without delays, and all three teams felt heard."
        ),
        "long_ko": (
            "대규모 제품 출시 당시 마케팅·디자인·개발 세 부서를 하나의 명확한 출시 목표로 조율했습니다. "
            "초반에 범위를 두고 의견이 충돌했지만, 개인 의견 대신 고객 임팩트 데이터로 공감대를 만들었습니다. "
            "속도를 유지하기 위해 개발팀 부담을 줄이도록 우선순위를 재조정했고, 주니어 동료들이 빠르게 적응하도록 매주 멘토링도 진행했습니다. "
            "결국 투명한 소통 덕분에 지연 없이 제때 출시했고 세 팀 모두 만족했습니다."
        ),
        "swaps": [
            ("marketing, design, and engineering", "sales, legal, and operations / finance and product"),
            ("customer impact numbers", "user survey results / revenue projections / A/B test data"),
            ("ship on time", "close the deal / hit our quarterly target / launch smoothly"),
        ],
    },
    "u09": {
        "chapter": "STEP 5 · 약점 대처 · 갈등 해결 · 역질문",
        "prompt_en": "What is one weakness you're working on, and how do you handle team disagreements?",
        "prompt_ko": "현재 보완 중인 약점과 팀 내 갈등 대처 방식을 말씀해 주세요.",
        "level_tag": "압박 질문 방어 모범 답변 (45초)",
        "long_en": (
            "One area I've actively worked on is spending too much time polishing minor details early on. "
            "Now I set strict timeboxes and share rough drafts early to get feedback faster. "
            "When disagreements come up on a team, I listen first to understand the other person's goal before proposing a compromise. "
            "Usually, focusing on the shared user outcome helps us reach an agreement quickly. "
            "By the way, before we wrap up, what does success look like in the first ninety days for this role?"
        ),
        "long_ko": (
            "제가 의식적으로 보완해 온 부분은 초반에 사소한 디테일에 시간을 너무 쓰던 습관입니다. "
            "지금은 엄격히 타임박스를 정하고 초안을 일찍 공유해 피드백을 빠르게 받습니다. "
            "팀 내 이견이 생길 때는 타협안을 내기 전에 상대의 목표부터 먼저 경청합니다. "
            "보통 공통의 고객 성과에 집중하면 빠르게 합의에 도달할 수 있습니다. "
            "혹시 마무리 전에 여쭤봐도 될까요? 이 직무에서 입사 첫 90일간 기대하시는 성공의 모습은 무엇인가요?"
        ),
        "swaps": [
            ("polishing minor details", "saying yes to too many requests / delegating tasks"),
            ("rough drafts", "prototypes / outlines / early milestones"),
            ("first ninety days", "first six months / first quarter"),
        ],
    },
    "u18": {
        "chapter": "STEP 6 · 실패 경험 극복 & 배운 점",
        "prompt_en": "Tell me about a time you made a mistake or missed a goal. What did you learn?",
        "prompt_ko": "실수를 했거나 목표를 놓쳤던 경험과 그로부터 배운 점을 말씀해 주세요.",
        "level_tag": "실패 극복 모범 답변 (45초)",
        "long_en": (
            "Early in my career, I underestimated the timeline for a vendor integration and ran short on time right before launch. "
            "As soon as I saw the risk, I flagged the issue early to my manager and proposed two backup plans instead of hiding it. "
            "We shipped a phased release that met the core deadline, and since that mistake, I build buffer time into every plan. "
            "I also turned the lesson into a shared checklist to prevent repeats across the team. "
            "Looking back, that setback taught me to stay calm under pressure and communicate proactively."
        ),
        "long_ko": (
            "커리어 초반에 외부 연동 일정을 너무 낙관적으로 잡아 출시 직전 마감에 쫓긴 적이 있습니다. "
            "리스크를 보자마자 숨기지 않고 매니저에게 조기 보고하며 두 가지 대안을 함께 제안했습니다. "
            "핵심 마감은 단계적 출시로 맞췄고, 그 이후 모든 계획에 버퍼 일정을 미리 넣고 있습니다. "
            "또한 같은 실수가 팀에서 반복되지 않도록 체크리스트로 문서화했습니다. "
            "돌아보면 그 경험 덕분에 압박 속에서도 침착하게 선제 소통하는 법을 배웠습니다."
        ),
        "swaps": [
            ("vendor integration", "campaign launch / data migration / client pitch"),
            ("two backup plans", "a phased rollout / a temporary workaround"),
            ("shared checklist", "team playbook / pre-launch review"),
        ],
    },
    "u19": {
        "chapter": "STEP 7 · 커리어 목표 · 연봉 협상 · 최종 포부",
        "prompt_en": "Where do you see yourself in three years, and what are your compensation expectations?",
        "prompt_ko": "3년 후 본인의 모습과 희망 연봉 범위를 말씀해 주시겠어요?",
        "level_tag": "최종 면접 클로징 모범 답변 (45초)",
        "long_en": (
            "Over the next three years, I aim to grow into a trusted domain expert here who mentors newer teammates and drives key initiatives. "
            "Short term, I will master key metrics and deliver wins within my first few months. "
            "Regarding compensation, I am open to a fair package aligned with market rates and the full scope of this role. "
            "Based on my track record, I expect something in this range, though I'm happy to discuss total compensation flexibly. "
            "Above all, if selected, I will take full ownership and prove results."
        ),
        "long_ko": (
            "향후 3년간 이 분야에서 신뢰받는 핵심 전문가로 성장해 주니어 멘토링과 주요 프로젝트를 이끌고 싶습니다. "
            "단기적으로는 입사 초기 몇 달 안에 핵심 지표를 파악해 눈에 보이는 성과를 내겠습니다. "
            "보상 부분은 직무 범위와 시장 기준에 맞춘 공정한 패키지에 열려 있습니다. "
            "제 과거 실적을 고려해 이 범위를 기대하지만 총 보상 구조는 유연하게 협의 가능합니다. "
            "무엇보다 합류하게 된다면 끝까지 오너십을 갖고 결과로 증명하겠습니다."
        ),
        "swaps": [
            ("domain expert", "team lead / senior specialist / product owner"),
            ("key metrics", "core accounts / engineering stack / regional markets"),
            ("this range", "the mid-to-upper band / a competitive range"),
        ],
    },
    "u10": {
        "chapter": "STEP 8 · 실무 영어 회의 의견 제시 · 조율",
        "prompt_en": "Kick off a weekly sync, respond to a proposal politely, and close with clear action items.",
        "prompt_ko": "주간 회의를 시작하고, 제안에 부드럽게 보완 의견을 낸 뒤 액션 아이템으로 마무리해 보세요.",
        "level_tag": "실무 영어 회의 모범 스크립트 (40초)",
        "long_en": (
            "Hi everyone, let me quickly walk you through today's main agenda so we stay on track. "
            "On item two, I agree with that approach, though we need risk checks before locking the launch date. "
            "Before we move on, could you clarify that last point to align everyone on the exact owner? "
            "Great—I will handle this part and update Slack by Friday afternoon. "
            "Thanks for your time, and I'll send the notes shortly after this call."
        ),
        "long_ko": (
            "안녕하세요 여러분, 일정대로 진행되도록 오늘 핵심 안건부터 빠르게 공유드리겠습니다. "
            "두 번째 안건은 그 방향에 동의하지만 출시일을 확정하기 전에 리스크 점검이 필요합니다. "
            "넘어가기 전에 담당자를 명확히 맞추기 위해 방금 마지막 요점을 한 번 더 짚어주시겠어요? "
            "좋습니다—이 부분은 제가 맡아서 금요일 오후까지 슬랙으로 공유하겠습니다. "
            "시간 감사드리며 회의록은 통화 직후 이메일로 보내드리겠습니다."
        ),
        "swaps": [
            ("Slack", "Teams / Notion / Jira / email"),
            ("Friday afternoon", "tomorrow noon / end of day / Monday morning"),
            ("risk checks", "QA sign-off / budget approval / legal review"),
        ],
    },
    "u20": {
        "chapter": "STEP 9 · 영어 이메일 · 발표 · 클라이언트 대응",
        "prompt_en": "Draft a concise client update covering progress, an apology for a delay, and next steps.",
        "prompt_ko": "진행 현황 공유, 지연 사과 및 해결 기한, 시안 첨부 마무리를 한 흐름으로 말해보세요.",
        "level_tag": "클라이언트 대응·발표 모범 스크립트 (40초)",
        "long_en": (
            "Hi team, I am reaching out to share our latest project update ahead of tomorrow's review. "
            "In our deck, I will highlight three key figures before diving into details so executives can decide quickly. "
            "First, sorry for the trouble with yesterday's export bug; we will send a fix today by 5 PM. "
            "I also attached the revised draft for your final approval. "
            "Please let me know anytime if you need any changes—happy to jump on a quick call!"
        ),
        "long_ko": (
            "안녕하세요 팀 여러분, 내일 리뷰에 앞서 최신 프로젝트 진행 현황을 공유드립니다. "
            "발표 자료에서는 임원진이 빠르게 결정할 수 있도록 세부 내용에 들어가기 전 핵심 수치 세 가지를 먼저 짚겠습니다. "
            "먼저 어제 파일 추출 오류로 불편을 드려 죄송하며 오늘 오후 5시까지 해결책을 보내드리겠습니다. "
            "최종 승인을 위해 수정된 시안도 첨부해 두었습니다. "
            "수정 사항이 필요하시면 언제든 알려주세요—짧게 통화하는 것도 언제든 환영입니다!"
        ),
        "swaps": [
            ("export bug", "shipping delay / billing error / login issue"),
            ("5 PM", "end of day / noon tomorrow / this afternoon"),
            ("revised draft", "updated proposal / final contract / new mockup"),
        ],
    },
}
