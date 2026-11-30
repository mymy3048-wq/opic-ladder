// 100% Original OPIc IH/AL & English Job Interview 3-Step Sentence Ladder Dataset
// Total: 10 Units x 5 Sentences = 50 Sentences (Units 1-2 Free Preview, Units 3-10 PRO)

window.SPEAKING_LADDER_DATA = {
  purchaseUrl: "https://kmong.com", // 추후 본인 크몽/스마트스토어 상품 URL로 교체
  validCodes: ["OPIC-PRO-2026", "LADDER-VIP-2026", "TEST-PRO"],
  units: [
    {
      id: "u01",
      code: "UNIT 01",
      track: "오픽 필수",
      title: "자기소개 & 직장·전공 묘사",
      level: "IH ~ AL",
      free: true,
      sentences: [
        {
          no: 1,
          ko: "저는 서울에 있는 IT 회사에서 3년째 일하고 있어요.",
          en: "I have been working at an IT company in Seoul for three years.",
          steps: [
            { ko: "저는 IT 회사에서 일해 오고 있어요.", en: "I have been working at an IT company." },
            { ko: "+ 서울에 있는", en: "I have been working at an IT company in Seoul." },
            { ko: "+ 3년째 (for + 기간)", en: "I have been working at an IT company in Seoul for three years." }
          ],
          point: "현재완료진행형(have been -ing) + for 기간 = 오픽 자기소개 IH/AL 필수 시제"
        },
        {
          no: 2,
          ko: "주로 데이터를 분석해서 팀이 더 나은 결정을 내리도록 돕습니다.",
          en: "I mainly analyze data to help my team make better decisions.",
          steps: [
            { ko: "저는 주로 데이터를 분석해요.", en: "I mainly analyze data." },
            { ko: "+ 우리 팀을 돕기 위해", en: "I mainly analyze data to help my team." },
            { ko: "+ 더 나은 결정을 내리도록", en: "I mainly analyze data to help my team make better decisions." }
          ],
          point: "help + 목적어 + 동사원형(make) = 직무 설명할 때 가장 자연스러운 고급 구문"
        },
        {
          no: 3,
          ko: "업무가 꽤 바쁘지만 동료들이 친절해서 즐겁게 일하고 있어요.",
          en: "Even though my job is pretty busy, I enjoy it because my coworkers are friendly.",
          steps: [
            { ko: "내 일이 꽤 바쁘지만", en: "Even though my job is pretty busy," },
            { ko: "+ 저는 그 일을 즐겨요.", en: "Even though my job is pretty busy, I enjoy it." },
            { ko: "+ 동료들이 친절해서", en: "Even though my job is pretty busy, I enjoy it because my coworkers are friendly." }
          ],
          point: "Even though ~, ... because ~ = 양보절+이유절 복문으로 AL 문장 길이 확보"
        },
        {
          no: 4,
          ko: "요즘은 커리어 성장을 위해 퇴근 후에 영어 회화를 연습하고 있어요.",
          en: "These days, I practice speaking English after work to grow my career.",
          steps: [
            { ko: "요즘 저는 영어 말하기를 연습해요.", en: "These days, I practice speaking English." },
            { ko: "+ 퇴근 후에", en: "These days, I practice speaking English after work." },
            { ko: "+ 커리어 성장을 위해", en: "These days, I practice speaking English after work to grow my career." }
          ],
          point: "practice + 동명사(-ing) = practice to speak(X), 반드시 speaking으로 연결"
        },
        {
          no: 5,
          ko: "전반적으로 지금 제 커리어 방향에 꽤 만족하고 있습니다.",
          en: "Overall, I am pretty satisfied with the direction of my career right now.",
          steps: [
            { ko: "전반적으로 저는 꽤 만족해요.", en: "Overall, I am pretty satisfied." },
            { ko: "+ 내 커리어 방향에", en: "Overall, I am pretty satisfied with the direction of my career." },
            { ko: "+ 지금 현재", en: "Overall, I am pretty satisfied with the direction of my career right now." }
          ],
          point: "Overall, ~ = 오픽 답변 마무리 시 문단을 깔끔하게 닫아주는 만능 필러"
        }
      ]
    },
    {
      id: "u02",
      code: "UNIT 02",
      track: "영어 면접",
      title: "1분 자기소개 & 핵심 강점 어필",
      level: "면접 필수",
      free: true,
      sentences: [
        {
          no: 1,
          ko: "오늘 이 포지션으로 면접 볼 기회를 주셔서 감사합니다.",
          en: "Thank you for giving me the opportunity to interview for this role today.",
          steps: [
            { ko: "기회를 주셔서 감사합니다.", en: "Thank you for giving me the opportunity." },
            { ko: "+ 면접을 볼", en: "Thank you for giving me the opportunity to interview." },
            { ko: "+ 오늘 이 포지션으로", en: "Thank you for giving me the opportunity to interview for this role today." }
          ],
          point: "Thank you for + -ing = 면접 첫인사에서 전문성을 보여주는 정석 오프닝"
        },
        {
          no: 2,
          ko: "제 가장 큰 강점은 복잡한 문제를 단순한 해결책으로 바꾸는 것입니다.",
          en: "My biggest strength is turning complex problems into simple solutions.",
          steps: [
            { ko: "제 가장 큰 강점은 바꾸는 것입니다.", en: "My biggest strength is turning." },
            { ko: "+ 복잡한 문제들을", en: "My biggest strength is turning complex problems." },
            { ko: "+ 단순한 해결책으로", en: "My biggest strength is turning complex problems into simple solutions." }
          ],
          point: "turn A into B = 강점 질문에서 추상적인 형용사보다 훨씬 설득력 있는 동사 표현"
        },
        {
          no: 3,
          ko: "지난 직장에서 반복 업무를 자동화해 매주 5시간을 절약했습니다.",
          en: "At my previous job, I automated repetitive tasks and saved five hours every week.",
          steps: [
            { ko: "지난 직장에서 저는 자동화했어요.", en: "At my previous job, I automated." },
            { ko: "+ 반복적인 업무들을", en: "At my previous job, I automated repetitive tasks." },
            { ko: "+ 그리고 매주 5시간을 절약했어요.", en: "At my previous job, I automated repetitive tasks and saved five hours every week." }
          ],
          point: "구체적 숫자(five hours every week) = 외국계 면접관이 가장 선호하는 정량 성과 표현"
        },
        {
          no: 4,
          ko: "저는 빠르게 배우고 낯선 환경에서도 주도적으로 일하는 편입니다.",
          en: "I learn quickly and take initiative even in unfamiliar environments.",
          steps: [
            { ko: "저는 빠르게 배웁니다.", en: "I learn quickly." },
            { ko: "+ 그리고 주도적으로 일합니다.", en: "I learn quickly and take initiative." },
            { ko: "+ 낯선 환경에서도", en: "I learn quickly and take initiative even in unfamiliar environments." }
          ],
          point: "take initiative = '주도적으로 나서다', 외국계 면접 핵심 키워드"
        },
        {
          no: 5,
          ko: "제 실무 경험을 귀사 팀의 성장에 바로 기여하고 싶습니다.",
          en: "I want to bring my hands-on experience to help your team grow.",
          steps: [
            { ko: "저는 제 실무 경험을 가져오고 싶어요.", en: "I want to bring my hands-on experience." },
            { ko: "+ 귀사 팀을 돕기 위해", en: "I want to bring my hands-on experience to help your team." },
            { ko: "+ 성장하도록", en: "I want to bring my hands-on experience to help your team grow." }
          ],
          point: "hands-on experience = 이론이 아닌 '직접 해본 실무 경험'"
        }
      ]
    },
    {
      id: "u03",
      code: "UNIT 03",
      track: "오픽 서베이",
      title: "집·동네·자주 가는 카페 묘사",
      level: "IH ~ AL",
      free: false,
      sentences: [
        {
          no: 1,
          ko: "저는 지하철역에서 걸어서 5분 거리에 있는 아늑한 아파트에 살아요.",
          en: "I live in a cozy apartment just five minutes away from the subway station.",
          steps: [
            { ko: "저는 아늑한 아파트에 살아요.", en: "I live in a cozy apartment." },
            { ko: "+ 겨우 5분 거리에 있는", en: "I live in a cozy apartment just five minutes away." },
            { ko: "+ 지하철역에서", en: "I live in a cozy apartment just five minutes away from the subway station." }
          ],
          point: "숫자 + minutes away from ~ = 집·장소 묘사에서 거리감을 자연스럽게 표현"
        },
        {
          no: 2,
          ko: "우리 집에서 제가 제일 좋아하는 공간은 햇빛이 잘 드는 거실이에요.",
          en: "My favorite spot in my house is the living room because it gets plenty of sunlight.",
          steps: [
            { ko: "우리 집에서 제일 좋아하는 공간은 거실이에요.", en: "My favorite spot in my house is the living room." },
            { ko: "+ 왜냐하면 햇빛이 많이 들어오거든요.", en: "My favorite spot in my house is the living room because it gets plenty of sunlight." }
          ],
          point: "get plenty of sunlight = 채광이 좋다 (원어민이 집 묘사할 때 자주 쓰는 표현)"
        },
        {
          no: 3,
          ko: "주말마다 동네 조용한 카페에 가서 노트북으로 공부를 해요.",
          en: "Every weekend, I go to a quiet local cafe to study on my laptop.",
          steps: [
            { ko: "주말마다 저는 조용한 동네 카페에 가요.", en: "Every weekend, I go to a quiet local cafe." },
            { ko: "+ 공부하러", en: "Every weekend, I go to a quiet local cafe to study." },
            { ko: "+ 제 노트북으로", en: "Every weekend, I go to a quiet local cafe to study on my laptop." }
          ],
          point: "on my laptop = 노트북으로 (with보다 on을 쓰는 것이 자연스러움)"
        },
        {
          no: 4,
          ko: "그 카페는 커피 맛도 훌륭하지만 편안한 분위기 때문에 계속 찾게 돼요.",
          en: "Not only is the coffee great, but the cozy atmosphere keeps me coming back.",
          steps: [
            { ko: "커피가 훌륭할 뿐만 아니라", en: "Not only is the coffee great," },
            { ko: "+ 편안한 분위기가", en: "Not only is the coffee great, but the cozy atmosphere" },
            { ko: "+ 저를 계속 다시 오게 만들어요.", en: "Not only is the coffee great, but the cozy atmosphere keeps me coming back." }
          ],
          point: "Not only + 도치, but ~ / keep me coming back = 오픽 AL 고득점 도치+관용 표현"
        },
        {
          no: 5,
          ko: "편의점과 공원이 가까워서 우리 동네는 살기 정말 편리해요.",
          en: "My neighborhood is super convenient to live in since parks and stores are nearby.",
          steps: [
            { ko: "우리 동네는 살기 정말 편리해요.", en: "My neighborhood is super convenient to live in." },
            { ko: "+ 공원과 가게들이 가까이 있어서", en: "My neighborhood is super convenient to live in since parks and stores are nearby." }
          ],
          point: "convenient to live in (전치사 in 필수!) + since(~때문에)"
        }
      ]
    },
    {
      id: "u04",
      code: "UNIT 04",
      track: "오픽 서베이",
      title: "취미·운동·주말 루틴 말하기",
      level: "IH ~ AL",
      free: false,
      sentences: [
        {
          no: 1,
          ko: "스트레스를 풀려고 일주일에 세 번 정도 헬스장에 갑니다.",
          en: "I hit the gym about three times a week to relieve stress.",
          steps: [
            { ko: "저는 헬스장에 가요.", en: "I hit the gym." },
            { ko: "+ 일주일에 세 번 정도", en: "I hit the gym about three times a week." },
            { ko: "+ 스트레스를 풀기 위해", en: "I hit the gym about three times a week to relieve stress." }
          ],
          point: "hit the gym = go to the gym보다 훨씬 원어민스러운 구어체"
        },
        {
          no: 2,
          ko: "처음에는 힘들었지만 지금은 운동이 제 일상에서 빠질 수 없는 부분이 됐어요.",
          en: "It was tough at first, but now working out has become a huge part of my routine.",
          steps: [
            { ko: "처음에는 힘들었지만", en: "It was tough at first," },
            { ko: "+ 지금은 운동하는 것이 됐어요.", en: "It was tough at first, but now working out has become" },
            { ko: "+ 제 일상의 큰 부분이", en: "It was tough at first, but now working out has become a huge part of my routine." }
          ],
          point: "과거(was) → 현재완료(has become) 시제 전환 = 오픽 과거·현재 비교 단골 구조"
        },
        {
          no: 3,
          ko: "운동을 마치고 나면 머리가 맑아지고 에너지가 다시 차오르는 기분이에요.",
          en: "After a good workout, my mind feels clear and I feel completely recharged.",
          steps: [
            { ko: "운동 후에 제 머리가 맑아져요.", en: "After a good workout, my mind feels clear." },
            { ko: "+ 그리고 완전히 재충전된 기분이에요.", en: "After a good workout, my mind feels clear and I feel completely recharged." }
          ],
          point: "feel completely recharged = 기분·감정 묘사(오픽 AL 채점 핵심 항목)"
        },
        {
          no: 4,
          ko: "날씨가 좋은 주말에는 이어폰을 끼고 한강을 따라 조깅하곤 해요.",
          en: "On nice weekends, I like to put in my earbuds and jog along the Han River.",
          steps: [
            { ko: "날씨 좋은 주말에는 이어폰을 끼고", en: "On nice weekends, I like to put in my earbuds" },
            { ko: "+ 한강을 따라 조깅하곤 해요.", en: "On nice weekends, I like to put in my earbuds and jog along the Han River." }
          ],
          point: "jog along ~ = ~을 따라 뛰다 (시각적으로 생생한 묘사)"
        },
        {
          no: 5,
          ko: "집에서 쉬고 싶을 때는 소파에 누워 넷플릭스 다큐멘터리를 정주행해요.",
          en: "When I feel like staying home, I lie on the couch and binge-watch documentaries.",
          steps: [
            { ko: "집에 있고 싶을 때는", en: "When I feel like staying home," },
            { ko: "+ 소파에 누워서", en: "When I feel like staying home, I lie on the couch" },
            { ko: "+ 다큐멘터리를 정주행해요.", en: "When I feel like staying home, I lie on the couch and binge-watch documentaries." }
          ],
          point: "feel like -ing (~하고 싶다) + binge-watch (정주행하다)"
        }
      ]
    },
    {
      id: "u05",
      code: "UNIT 05",
      track: "오픽 서베이",
      title: "여행 경험 스토리텔링 (과거 시제)",
      level: "IH ~ AL",
      free: false,
      sentences: [
        {
          no: 1,
          ko: "작년 가을에 친구들과 3박 4일로 제주도에 다녀왔어요.",
          en: "Last fall, I went to Jeju Island with my friends for four days.",
          steps: [
            { ko: "작년 가을에 저는 제주도에 갔어요.", en: "Last fall, I went to Jeju Island." },
            { ko: "+ 제 친구들과 함께", en: "Last fall, I went to Jeju Island with my friends." },
            { ko: "+ 4일 동안", en: "Last fall, I went to Jeju Island with my friends for four days." }
          ],
          point: "시간(Last fall) + 동사(went) + 동반자 + 기간 = 스토리텔링 도입 정석 어순"
        },
        {
          no: 2,
          ko: "차를 렌트해서 해안도로를 따라 드라이브한 게 가장 기억에 남아요.",
          en: "What I remember most is renting a car and driving along the coastal road.",
          steps: [
            { ko: "가장 기억에 남는 것은", en: "What I remember most is" },
            { ko: "+ 차를 렌트해서", en: "What I remember most is renting a car" },
            { ko: "+ 해안도로를 따라 드라이브한 거예요.", en: "What I remember most is renting a car and driving along the coastal road." }
          ],
          point: "What I remember most is -ing = 기억에 남는 경험 질문 만능 시작 구문"
        },
        {
          no: 3,
          ko: "현지 해산물 식당에 우연히 들어갔는데 기대 이상으로 맛있었어요.",
          en: "We randomly walked into a local seafood restaurant and it was way better than expected.",
          steps: [
            { ko: "우리는 현지 해산물 식당에 우연히 들어갔어요.", en: "We randomly walked into a local seafood restaurant." },
            { ko: "+ 그런데 기대보다 훨씬 맛있었어요.", en: "We randomly walked into a local seafood restaurant and it was way better than expected." }
          ],
          point: "way better than expected = 기대보다 훨씬 좋았다 (비교급 강조 way)"
        },
        {
          no: 4,
          ko: "바다 위로 지는 노을을 보면서 그동안 쌓였던 피로가 싹 사라졌어요.",
          en: "Watching the sunset over the ocean made all my fatigue disappear.",
          steps: [
            { ko: "바다 위 노을을 보는 것이", en: "Watching the sunset over the ocean" },
            { ko: "+ 제 모든 피로를 사라지게 만들었어요.", en: "Watching the sunset over the ocean made all my fatigue disappear." }
          ],
          point: "사역동사 make + 목적어 + 동사원형(disappear) = 감동 표현 고급 패턴"
        },
        {
          no: 5,
          ko: "기회가 된다면 내년 봄에는 가족들과 꼭 다시 가고 싶어요.",
          en: "If I get the chance, I would love to go back with my family next spring.",
          steps: [
            { ko: "기회가 된다면", en: "If I get the chance," },
            { ko: "+ 저는 꼭 다시 가고 싶어요.", en: "If I get the chance, I would love to go back." },
            { ko: "+ 내년 봄에 가족들과 함께", en: "If I get the chance, I would love to go back with my family next spring." }
          ],
          point: "If I get the chance, I would love to ~ = 여행·경험 마무리 만능 문장"
        }
      ]
    },
    {
      id: "u06",
      code: "UNIT 06",
      track: "오픽 돌발",
      title: "예상치 못한 문제·실수 해결 (AL 결정타)",
      level: "AL 핵심",
      free: false,
      sentences: [
        {
          no: 1,
          ko: "공항에 도착하자마자 여권을 집에 두고 왔다는 걸 깨달았어요.",
          en: "As soon as I arrived at the airport, I realized I had left my passport at home.",
          steps: [
            { ko: "공항에 도착하자마자", en: "As soon as I arrived at the airport," },
            { ko: "+ 저는 깨달았어요.", en: "As soon as I arrived at the airport, I realized" },
            { ko: "+ 여권을 집에 두고 왔다는 걸.", en: "As soon as I arrived at the airport, I realized I had left my passport at home." }
          ],
          point: "과거(realized) + 대과거(had left) = 돌발 사건 서술에서 AL을 가르는 정확한 시제"
        },
        {
          no: 2,
          ko: "그 순간 머리가 하얘졌지만 일단 침착하게 해결책을 찾으려 했어요.",
          en: "My mind went blank for a second, but I tried to stay calm and find a solution.",
          steps: [
            { ko: "잠시 머리가 하얘졌지만", en: "My mind went blank for a second," },
            { ko: "+ 침착하게 해결책을 찾으려 했어요.", en: "My mind went blank for a second, but I tried to stay calm and find a solution." }
          ],
          point: "My mind went blank = 당황했던 감정 표현 만능 구문 (돌발 문제 100% 재활용)"
        },
        {
          no: 3,
          ko: "다행히 친절한 직원분이 다음 비행기로 무료 변경을 도와주셨어요.",
          en: "Thankfully, a kind staff member helped me switch to the next flight for free.",
          steps: [
            { ko: "다행히 친절한 직원분이 도와주셨어요.", en: "Thankfully, a kind staff member helped me." },
            { ko: "+ 다음 비행기로 바꾸도록 무료로", en: "Thankfully, a kind staff member helped me switch to the next flight for free." }
          ],
          point: "Thankfully, ~ = 위기에서 반전·해결로 넘어가는 자연스러운 연결 부사"
        },
        {
          no: 4,
          ko: "그 일 이후로 저는 중요한 일정 전날에는 항상 체크리스트를 확인해요.",
          en: "Ever since that day, I always double-check my checklist the night before.",
          steps: [
            { ko: "그날 이후로 저는 항상 재확인해요.", en: "Ever since that day, I always double-check" },
            { ko: "+ 제 체크리스트를 전날 밤에", en: "Ever since that day, I always double-check my checklist the night before." }
          ],
          point: "Ever since that day, ~ = 교훈·습관 변화로 사건을 완벽히 닫아주는 AL 공식"
        },
        {
          no: 5,
          ko: "당시에는 정말 아찔했지만 지금은 웃으면서 얘기할 수 있는 추억이에요.",
          en: "It was terrifying at the time, but now it is a funny story I can laugh about.",
          steps: [
            { ko: "당시에는 정말 아찔했지만", en: "It was terrifying at the time," },
            { ko: "+ 지금은 웃으며 얘기할 수 있는 추억이에요.", en: "It was terrifying at the time, but now it is a funny story I can laugh about." }
          ],
          point: "at the time vs now = 해프닝·돌발 답변의 교과서적인 마무리"
        }
      ]
    },
    {
      id: "u07",
      code: "UNIT 07",
      track: "오픽 롤플레이",
      title: "전화 예약·문의·환불 요청 (11~13번)",
      level: "IH ~ AL",
      free: false,
      sentences: [
        {
          no: 1,
          ko: "안녕하세요, 이번 주 토요일 저녁 7시에 두 명 예약 가능한지 여쭤보려고 전화했어요.",
          en: "Hi, I am calling to ask if I can book a table for two this Saturday at seven.",
          steps: [
            { ko: "안녕하세요, 여쭤보려고 전화했어요.", en: "Hi, I am calling to ask" },
            { ko: "+ 두 명 예약 가능한지", en: "Hi, I am calling to ask if I can book a table for two" },
            { ko: "+ 이번 주 토요일 7시에", en: "Hi, I am calling to ask if I can book a table for two this Saturday at seven." }
          ],
          point: "I am calling to ask if ~ = 오픽 11번 전화 롤플레이 100% 만능 오프닝"
        },
        {
          no: 2,
          ko: "혹시 주차 공간이 따로 마련되어 있는지 알려주실 수 있나요?",
          en: "Could you let me know if there is parking available at the building?",
          steps: [
            { ko: "알려주실 수 있나요?", en: "Could you let me know" },
            { ko: "+ 건물에 주차가 가능한지", en: "Could you let me know if there is parking available at the building?" }
          ],
          point: "Could you let me know if ~? = 공손한 간접의문문 (질문 3~4개 던질 때 필수)"
        },
        {
          no: 3,
          ko: "죄송하지만 어제 주문한 제품에 하자가 있어서 교환을 요청하고 싶습니다.",
          en: "I am sorry, but the item I ordered yesterday is defective and I would like an exchange.",
          steps: [
            { ko: "죄송하지만 어제 주문한 제품에 하자가 있어요.", en: "I am sorry, but the item I ordered yesterday is defective" },
            { ko: "+ 그래서 교환을 요청하고 싶습니다.", en: "I am sorry, but the item I ordered yesterday is defective and I would like an exchange." }
          ],
          point: "defective (하자가 있는) + I would like an exchange = 12번 문제 해결 롤플레이 핵심"
        },
        {
          no: 4,
          ko: "만약 재고가 없다면 전액 환불을 받을 수 있을까요?",
          en: "If it is out of stock, would it be possible to get a full refund?",
          steps: [
            { ko: "만약 재고가 없다면", en: "If it is out of stock," },
            { ko: "+ 전액 환불을 받을 수 있을까요?", en: "If it is out of stock, would it be possible to get a full refund?" }
          ],
          point: "would it be possible to ~? = 대안 제시(환불/변경) 시 가장 정중한 질문 패턴"
        },
        {
          no: 5,
          ko: "갑작스러운 변경이라 죄송한데, 혹시 다음 주 화요일로 일정을 옮길 수 있을까요?",
          en: "Sorry for the sudden change, but could we reschedule our meeting to next Tuesday?",
          steps: [
            { ko: "갑작스러운 변경이라 죄송한데", en: "Sorry for the sudden change," },
            { ko: "+ 다음 주 화요일로 미팅을 옮길 수 있을까요?", en: "Sorry for the sudden change, but could we reschedule our meeting to next Tuesday?" }
          ],
          point: "reschedule A to B = 친구·회사 약속 변경 롤플레이 필수 동사"
        }
      ]
    },
    {
      id: "u08",
      code: "UNIT 08",
      track: "영어 면접",
      title: "프로젝트 성과 & 문제 해결 (STAR 기법)",
      level: "면접 핵심",
      free: false,
      sentences: [
        {
          no: 1,
          ko: "우리 팀은 출시 직전에 페이지 로딩 속도가 느려지는 심각한 문제에 직면했습니다.",
          en: "Our team faced a critical issue with slow page load times right before launch.",
          steps: [
            { ko: "우리 팀은 심각한 문제에 직면했어요.", en: "Our team faced a critical issue" },
            { ko: "+ 느린 페이지 로딩 속도와 관련된", en: "Our team faced a critical issue with slow page load times" },
            { ko: "+ 출시 직전에", en: "Our team faced a critical issue with slow page load times right before launch." }
          ],
          point: "STAR 기법의 S(Situation) — 위기 상황과 시점(right before launch)을 한 문장으로 압축"
        },
        {
          no: 2,
          ko: "저는 근본 원인을 분석해 불필요한 API 호출을 절반으로 줄이는 역할을 맡았습니다.",
          en: "I took charge of analyzing the root cause and cutting unnecessary API calls in half.",
          steps: [
            { ko: "저는 근본 원인 분석을 맡았어요.", en: "I took charge of analyzing the root cause" },
            { ko: "+ 그리고 불필요한 API 호출을 절반으로 줄였어요.", en: "I took charge of analyzing the root cause and cutting unnecessary API calls in half." }
          ],
          point: "take charge of -ing (책임지고 맡다) + cut A in half (절반으로 줄이다)"
        },
        {
          no: 3,
          ko: "그 결과 로딩 속도가 40% 빨라졌고 고객 이탈률도 크게 줄었습니다.",
          en: "As a result, load times improved by forty percent and bounce rates dropped significantly.",
          steps: [
            { ko: "그 결과 로딩 속도가 40% 개선됐어요.", en: "As a result, load times improved by forty percent" },
            { ko: "+ 그리고 이탈률도 크게 줄었어요.", en: "As a result, load times improved by forty percent and bounce rates dropped significantly." }
          ],
          point: "STAR 기법의 R(Result) — As a result + 수치(%) + 비즈니스 임팩트"
        },
        {
          no: 4,
          ko: "일정이 촉박했지만 우선순위를 명확히 정해 기한 내에 프로젝트를 마쳤습니다.",
          en: "Despite the tight deadline, I set clear priorities and delivered the project on time.",
          steps: [
            { ko: "촉박한 마감에도 불구하고", en: "Despite the tight deadline," },
            { ko: "+ 명확한 우선순위를 정해서 기한 내에 끝냈어요.", en: "Despite the tight deadline, I set clear priorities and delivered the project on time." }
          ],
          point: "Despite + 명사구 / deliver on time = 실무 실행력을 증명하는 핵심 표현"
        },
        {
          no: 5,
          ko: "이 경험을 통해 데이터에 근거한 빠른 실험이 얼마나 중요한지 배웠습니다.",
          en: "Through this experience, I learned how crucial fast data-driven testing is.",
          steps: [
            { ko: "이 경험을 통해 저는 배웠습니다.", en: "Through this experience, I learned" },
            { ko: "+ 데이터 기반의 빠른 실험이 얼마나 중요한지.", en: "Through this experience, I learned how crucial fast data-driven testing is." }
          ],
          point: "STAR 답변 마지막에 '배운 점(Takeaway)'을 1문장 붙이면 시니어급 인상을 줌"
        }
      ]
    },
    {
      id: "u09",
      code: "UNIT 09",
      track: "영어 면접",
      title: "지원 동기 · 약점 대처 · 갈등 해결",
      level: "면접 핵심",
      free: false,
      sentences: [
        {
          no: 1,
          ko: "귀사가 사용자 중심의 제품으로 시장을 빠르게 혁신하는 점에 끌려 지원했습니다.",
          en: "I applied because I admire how your company rapidly innovates with user-focused products.",
          steps: [
            { ko: "저는 존경해서 지원했습니다.", en: "I applied because I admire" },
            { ko: "+ 귀사가 빠르게 혁신하는 방식을", en: "I applied because I admire how your company rapidly innovates" },
            { ko: "+ 사용자 중심 제품으로", en: "I applied because I admire how your company rapidly innovates with user-focused products." }
          ],
          point: "admire how ~ = 지원 동기(Why this company?)에서 진정성과 리서치 흔적을 동시에 어필"
        },
        {
          no: 2,
          ko: "제 약점은 세부 사항에 너무 집중하는 경향이 있다는 점이지만, 지금은 시간 제한을 두고 일합니다.",
          en: "I sometimes focus too much on small details, so I now set strict time limits for myself.",
          steps: [
            { ko: "저는 가끔 작은 디테일에 너무 집중해요.", en: "I sometimes focus too much on small details," },
            { ko: "+ 그래서 지금은 엄격한 시간 제한을 두고 일해요.", en: "I sometimes focus too much on small details, so I now set strict time limits for myself." }
          ],
          point: "약점 인정 + 구체적 개선 행동(so I now ~) = 약점 질문의 정석 공식"
        },
        {
          no: 3,
          ko: "동료와 의견이 달랐을 때 먼저 상대방의 관점을 끝까지 경청했습니다.",
          en: "When I disagreed with a teammate, I first listened closely to their perspective.",
          steps: [
            { ko: "동료와 의견이 달랐을 때", en: "When I disagreed with a teammate," },
            { ko: "+ 먼저 상대방의 관점을 주의 깊게 들었어요.", en: "When I disagreed with a teammate, I first listened closely to their perspective." }
          ],
          point: "갈등 해결 질문에서 절대 상대를 비난하지 않고 '경청(listened closely)'으로 시작"
        },
        {
          no: 4,
          ko: "감정 대신 객관적인 고객 데이터를 함께 보며 최선의 합의점을 찾았습니다.",
          en: "Instead of arguing, we reviewed objective user data together and reached a solid agreement.",
          steps: [
            { ko: "다투는 대신 객관적인 데이터를 함께 봤어요.", en: "Instead of arguing, we reviewed objective user data together" },
            { ko: "+ 그리고 탄탄한 합의점에 도달했어요.", en: "Instead of arguing, we reviewed objective user data together and reached a solid agreement." }
          ],
          point: "reach a solid agreement = 협업·리더십 역량을 증명하는 고급 동사구"
        },
        {
          no: 5,
          ko: "이 포지션에서 입사 후 첫 90일 동안 가장 기대하시는 성과는 무엇인가요?",
          en: "What does success look like in the first ninety days for this role?",
          steps: [
            { ko: "성공은 어떤 모습일까요?", en: "What does success look like" },
            { ko: "+ 이 포지션의 첫 90일 동안?", en: "What does success look like in the first ninety days for this role?" }
          ],
          point: "면접 마지막 '질문 있으신가요?'에서 가장 호감도가 높은 1순위 역질문"
        }
      ]
    },
    {
      id: "u10",
      code: "UNIT 10",
      track: "영어 회의",
      title: "실무 회의 의견 제시 · 일정 조율",
      level: "비즈니스",
      free: false,
      sentences: [
        {
          no: 1,
          ko: "본론으로 들어가기 전에 오늘 회의의 핵심 안건부터 빠르게 공유드리겠습니다.",
          en: "Before we dive in, let me quickly walk you through today's main agenda.",
          steps: [
            { ko: "들어가기 전에", en: "Before we dive in," },
            { ko: "+ 오늘 주요 안건을 빠르게 안내해 드릴게요.", en: "Before we dive in, let me quickly walk you through today's main agenda." }
          ],
          point: "Before we dive in / walk you through = 원어민 실무 회의 오프닝 필수 표현"
        },
        {
          no: 2,
          ko: "그 방향에 전적으로 동의하지만, 일정 리스크도 함께 점검해 볼 필요가 있습니다.",
          en: "I completely agree with that approach, though we should also check the timeline risks.",
          steps: [
            { ko: "그 접근에 전적으로 동의하지만", en: "I completely agree with that approach," },
            { ko: "+ 일정 리스크도 함께 점검해야 해요.", en: "I completely agree with that approach, though we should also check the timeline risks." }
          ],
          point: "동의(agree) + though ~ = 회의에서 부드럽게 반대·보완 의견을 내는 기술"
        },
        {
          no: 3,
          ko: "방금 말씀하신 핵심 포인트를 제가 제대로 이해했는지 한 번 더 확인해도 될까요?",
          en: "Just to make sure we are on the same page, could you clarify that last point?",
          steps: [
            { ko: "서로 같은 이해를 하고 있는지 확인하려고요.", en: "Just to make sure we are on the same page," },
            { ko: "+ 방금 마지막 요점을 명확히 해주실 수 있나요?", en: "Just to make sure we are on the same page, could you clarify that last point?" }
          ],
          point: "on the same page = '서로 같은 내용으로 이해하다' (실무 회의 1위 빈도 표현)"
        },
        {
          no: 4,
          ko: "이 부분은 제가 금요일 오후까지 정리해서 슬랙으로 공유드리겠습니다.",
          en: "I will take care of this part and share an update on Slack by Friday afternoon.",
          steps: [
            { ko: "이 부분은 제가 맡아서 처리하고", en: "I will take care of this part" },
            { ko: "+ 금요일 오후까지 슬랙으로 공유드릴게요.", en: "I will take care of this part and share an update on Slack by Friday afternoon." }
          ],
          point: "by + 마감시각 = 액션 아이템 담당과 기한을 명확히 못 박는 표현"
        },
        {
          no: 5,
          ko: "오늘 귀한 시간 내주셔서 감사하며, 회의록은 곧 이메일로 보내드리겠습니다.",
          en: "Thanks everyone for your time today, and I will send out the meeting notes shortly.",
          steps: [
            { ko: "오늘 시간 내주셔서 모두 감사합니다.", en: "Thanks everyone for your time today," },
            { ko: "+ 회의록은 곧 이메일로 보내드릴게요.", en: "Thanks everyone for your time today, and I will send out the meeting notes shortly." }
          ],
          point: "send out ~ shortly = 회의 마무리 후속 조치 안내의 정석"
        }
      ]
    }
  ]
};
