// 100% Original OPIc IH/AL & English Job Interview 3-Step Additive Sentence Ladder
// Every sentence is strictly left-to-right additive:
//   Step 1: Short 3~5 word core (Subject + Verb focus)
//   Step 2: Append only the middle chunk
//   Step 3: Append only the final chunk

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
          ko: "저는 IT 회사에서 3년째 일해 오고 있어요.",
          en: "I have been working at an IT company for three years.",
          steps: [
            { ko: "저는 일해 오고 있어요", add: "I have been working" },
            { ko: "+ IT 회사에서", add: "at an IT company" },
            { ko: "+ 3년째", add: "for three years." }
          ],
          point: "have been working + for 기간 = 오픽 자기소개 IH/AL 필수 현재완료진행형"
        },
        {
          no: 2,
          ko: "저는 주로 데이터를 분석해서 팀 결정을 도와요.",
          en: "I mainly analyze data to help my team decide.",
          steps: [
            { ko: "저는 주로 분석해요", add: "I mainly analyze" },
            { ko: "+ 데이터를", add: "data to help" },
            { ko: "+ 팀이 결정하도록", add: "my team decide." }
          ],
          point: "analyze data + help + 목적어 + 동사원형 = 직무 설명 핵심 동사 패턴"
        },
        {
          no: 3,
          ko: "일이 꽤 바쁘지만 동료들이 친절해서 좋아요.",
          en: "My job gets busy, but my coworkers are friendly.",
          steps: [
            { ko: "내 일이 바빠져요", add: "My job gets busy," },
            { ko: "+ 하지만 내 동료들은", add: "but my coworkers" },
            { ko: "+ 정말 친절해요", add: "are friendly." }
          ],
          point: "get busy = is busy보다 자연스러운 구어체 상태 변화 동사"
        },
        {
          no: 4,
          ko: "저는 커리어를 위해 퇴근 후 영어를 연습해요.",
          en: "I practice speaking English after work for my career.",
          steps: [
            { ko: "저는 말하기를 연습해요", add: "I practice speaking" },
            { ko: "+ 영어를 퇴근 후에", add: "English after work" },
            { ko: "+ 제 커리어를 위해", add: "for my career." }
          ],
          point: "practice + -ing = practice to speak(X), 반드시 speaking으로 연결"
        },
        {
          no: 5,
          ko: "저는 지금 제 커리어 방향에 꽤 만족해요.",
          en: "I feel pretty satisfied with my career path now.",
          steps: [
            { ko: "저는 꽤 만족감을 느껴요", add: "I feel pretty satisfied" },
            { ko: "+ 제 커리어 방향에", add: "with my career path" },
            { ko: "+ 지금 현재", add: "now." }
          ],
          point: "feel satisfied with ~ = be동사 대신 feel을 쓰면 훨씬 자연스러움"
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
          ko: "오늘 면접 기회를 주셔서 정말 감사합니다.",
          en: "Thank you for having me for this interview today.",
          steps: [
            { ko: "초대해 주셔서 감사합니다", add: "Thank you for having me" },
            { ko: "+ 이 면접 자리에", add: "for this interview" },
            { ko: "+ 오늘", add: "today." }
          ],
          point: "Thank you for having me = 원어민 면접 첫인사 1위 표현"
        },
        {
          no: 2,
          ko: "저는 복잡한 문제를 단순한 해결책으로 바꿉니다.",
          en: "I turn complex problems into simple solutions.",
          steps: [
            { ko: "저는 바꿔요 (핵심 동사)", add: "I turn" },
            { ko: "+ 복잡한 문제들을", add: "complex problems" },
            { ko: "+ 단순한 해결책으로", add: "into simple solutions." }
          ],
          point: "turn A into B = 강점 질문에서 임팩트 있는 핵심 동사"
        },
        {
          no: 3,
          ko: "저는 반복 업무를 자동화해 매주 5시간을 아꼈습니다.",
          en: "I automated repetitive tasks and saved five hours weekly.",
          steps: [
            { ko: "저는 자동화했어요", add: "I automated" },
            { ko: "+ 반복적인 업무들을", add: "repetitive tasks" },
            { ko: "+ 그리고 매주 5시간 아꼈어요", add: "and saved five hours weekly." }
          ],
          point: "automate + save + 숫자 = 면접관이 좋아하는 정량 성과 동사 조합"
        },
        {
          no: 4,
          ko: "저는 빠르게 배우고 낯선 환경에서도 주도적으로 일합니다.",
          en: "I learn quickly and take initiative in new environments.",
          steps: [
            { ko: "저는 빠르게 배워요", add: "I learn quickly" },
            { ko: "+ 그리고 주도적으로 나서요", add: "and take initiative" },
            { ko: "+ 새로운 환경에서", add: "in new environments." }
          ],
          point: "take initiative = '주도적으로 일하다', 외국계 면접 필수 동사구"
        },
        {
          no: 5,
          ko: "저는 제 실무 경험으로 귀사 팀 성장에 기여하고 싶습니다.",
          en: "I want to contribute my skills to your team's growth.",
          steps: [
            { ko: "저는 기여하고 싶어요", add: "I want to contribute" },
            { ko: "+ 제 역량을", add: "my skills" },
            { ko: "+ 귀사 팀 성장에", add: "to your team's growth." }
          ],
          point: "contribute A to B = 자기소개 마무리 정석 동사"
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
          ko: "저는 지하철역에서 5분 거리 아파트에 살아요.",
          en: "I live in an apartment five minutes from the subway.",
          steps: [
            { ko: "저는 아파트에 살아요", add: "I live in an apartment" },
            { ko: "+ 5분 거리에 있는", add: "five minutes" },
            { ko: "+ 지하철역에서", add: "from the subway." }
          ],
          point: "live in ~ + 거리 + from ~ = 집 묘사 기본 어순"
        },
        {
          no: 2,
          ko: "우리 집 거실은 하루 종일 햇빛이 잘 들어요.",
          en: "My living room gets plenty of sunlight all day.",
          steps: [
            { ko: "우리 거실은 받아요 (동사)", add: "My living room gets" },
            { ko: "+ 풍부한 햇빛을", add: "plenty of sunlight" },
            { ko: "+ 하루 종일", add: "all day." }
          ],
          point: "get plenty of sunlight = 채광이 좋다 (무생물 주어 + get)"
        },
        {
          no: 3,
          ko: "저는 주말마다 동네 카페에 가서 공부를 해요.",
          en: "I visit a local cafe to study every weekend.",
          steps: [
            { ko: "저는 동네 카페에 가요", add: "I visit a local cafe" },
            { ko: "+ 공부하러", add: "to study" },
            { ko: "+ 매주 주말마다", add: "every weekend." }
          ],
          point: "visit + 장소 + to 동사원형 + 빈도 = 간결한 오픽 루틴 어순"
        },
        {
          no: 4,
          ko: "편안한 분위기 덕분에 그 카페에 계속 가게 돼요.",
          en: "The cozy vibe keeps me coming back to that cafe.",
          steps: [
            { ko: "편안한 분위기가 만들어요", add: "The cozy vibe keeps me" },
            { ko: "+ 계속 다시 오도록", add: "coming back" },
            { ko: "+ 그 카페에", add: "to that cafe." }
          ],
          point: "keep me coming back = 오픽 AL 고득점 관용 동사구"
        },
        {
          no: 5,
          ko: "우리 동네는 공원과 가게가 가까워 살기 편해요.",
          en: "My neighborhood feels convenient with parks and stores nearby.",
          steps: [
            { ko: "우리 동네는 편하게 느껴져요", add: "My neighborhood feels convenient" },
            { ko: "+ 공원과 가게들이 있어서", add: "with parks and stores" },
            { ko: "+ 바로 근처에", add: "nearby." }
          ],
          point: "with + 명사 + nearby = 부대상황으로 문장을 간결하게 확장"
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
          ko: "저는 스트레스를 풀려고 주 3회 헬스장에 가요.",
          en: "I hit the gym three times a week to unwind.",
          steps: [
            { ko: "저는 헬스장에 가요", add: "I hit the gym" },
            { ko: "+ 일주일에 세 번", add: "three times a week" },
            { ko: "+ 긴장·스트레스를 풀려고", add: "to unwind." }
          ],
          point: "hit the gym + unwind(긴장을 풀다) = 원어민 일상 구어체"
        },
        {
          no: 2,
          ko: "운동은 이제 제 일상에서 큰 부분이 되었어요.",
          en: "Working out has become a big part of my routine.",
          steps: [
            { ko: "운동하는 것이 되었어요", add: "Working out has become" },
            { ko: "+ 큰 부분이", add: "a big part" },
            { ko: "+ 제 일상의", add: "of my routine." }
          ],
          point: "동명사 주어(Working out) + has become = 습관 변화 표현"
        },
        {
          no: 3,
          ko: "운동하고 나면 완전히 재충전된 기분이 들어요.",
          en: "I feel completely recharged right after a good workout.",
          steps: [
            { ko: "저는 완전히 재충전돼요", add: "I feel completely recharged" },
            { ko: "+ 바로 직후에", add: "right after" },
            { ko: "+ 개운한 운동", add: "a good workout." }
          ],
          point: "feel completely recharged = 감정 묘사 핵심 표현"
        },
        {
          no: 4,
          ko: "저는 주말에 이어폰을 끼고 한강을 따라 뛰어요.",
          en: "I jog along the Han River with my earbuds in.",
          steps: [
            { ko: "저는 따라 뛰어요", add: "I jog along" },
            { ko: "+ 한강을", add: "the Han River" },
            { ko: "+ 이어폰을 낀 채로", add: "with my earbuds in." }
          ],
          point: "jog along ~ + with my earbuds in = 생생한 묘사"
        },
        {
          no: 5,
          ko: "저는 쉬고 싶을 때 소파에서 다큐를 정주행해요.",
          en: "I binge-watch documentaries on the couch to relax.",
          steps: [
            { ko: "저는 정주행해요", add: "I binge-watch" },
            { ko: "+ 다큐멘터리를 소파에서", add: "documentaries on the couch" },
            { ko: "+ 편히 쉬려고", add: "to relax." }
          ],
          point: "binge-watch = 넷플릭스·유튜브 정주행 필수 동사"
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
          ko: "저는 작년 가을에 친구들과 제주도에 다녀왔어요.",
          en: "I went to Jeju Island with friends last fall.",
          steps: [
            { ko: "저는 제주도에 갔어요", add: "I went to Jeju Island" },
            { ko: "+ 친구들과 함께", add: "with friends" },
            { ko: "+ 작년 가을에", add: "last fall." }
          ],
          point: "went to + 장소 + 동반자 + 시간 = 영어 기본 어순 체화"
        },
        {
          no: 2,
          ko: "우리는 차를 렌트해서 해안도로를 달렸어요.",
          en: "We rented a car and drove along the coast.",
          steps: [
            { ko: "우리는 차를 렌트했어요", add: "We rented a car" },
            { ko: "+ 그리고 운전했어요", add: "and drove" },
            { ko: "+ 해안가를 따라", add: "along the coast." }
          ],
          point: "rented ~ and drove ~ = 과거 동사 2개를 and로 자연스럽게 연결"
        },
        {
          no: 3,
          ko: "우리는 우연히 들어간 해산물 식당에 반했어요.",
          en: "We randomly tried a seafood place and loved it.",
          steps: [
            { ko: "우리는 우연히 가봤어요", add: "We randomly tried" },
            { ko: "+ 한 해산물 식당에", add: "a seafood place" },
            { ko: "+ 그리고 정말 마음에 들었어요", add: "and loved it." }
          ],
          point: "try a place = 식당에 가보다 / 먹어보다 (원어민 단골 동사)"
        },
        {
          no: 4,
          ko: "바다 노을을 보자 제 피로가 싹 사라졌어요.",
          en: "Watching the ocean sunset made all my fatigue vanish.",
          steps: [
            { ko: "바다 노을을 보는 것이", add: "Watching the ocean sunset" },
            { ko: "+ 제 피로를 만들었어요", add: "made all my fatigue" },
            { ko: "+ 싹 사라지게", add: "vanish." }
          ],
          point: "make + 목적어 + vanish(사라지다) = 감동 표현 사역동사"
        },
        {
          no: 5,
          ko: "저는 내년 봄에 가족들과 꼭 다시 가고 싶어요.",
          en: "I would love to go back with family next spring.",
          steps: [
            { ko: "저는 꼭 다시 가고 싶어요", add: "I would love to go back" },
            { ko: "+ 가족들과 함께", add: "with family" },
            { ko: "+ 내년 봄에", add: "next spring." }
          ],
          point: "would love to go back = 여행 마무리 만능 동사구"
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
          ko: "저는 공항에서 여권을 집에 둔 걸 깨달았어요.",
          en: "I realized I had left my passport at home.",
          steps: [
            { ko: "저는 깨달았어요", add: "I realized" },
            { ko: "+ 제 여권을 두고 왔다는 걸", add: "I had left my passport" },
            { ko: "+ 집에", add: "at home." }
          ],
          point: "realized + had left = 과거보다 앞선 실수를 표현하는 AL 대과거"
        },
        {
          no: 2,
          ko: "잠시 머리가 하얘졌지만 침착하게 해결책을 찾았어요.",
          en: "My mind went blank, so I tried to stay calm.",
          steps: [
            { ko: "제 머리가 하얘졌어요", add: "My mind went blank," },
            { ko: "+ 그래서 노력했어요", add: "so I tried" },
            { ko: "+ 침착함을 유지하려고", add: "to stay calm." }
          ],
          point: "My mind went blank = 돌발 위기 감정 표현 1순위"
        },
        {
          no: 3,
          ko: "다행히 직원분이 다음 비행기로 무료 변경해 주셨어요.",
          en: "A kind staff member switched my flight for free.",
          steps: [
            { ko: "친절한 직원이 바꿔줬어요", add: "A kind staff member switched" },
            { ko: "+ 제 비행편을", add: "my flight" },
            { ko: "+ 무료로", add: "for free." }
          ],
          point: "switch my flight for free = 간결하고 정확한 문제 해결 동사"
        },
        {
          no: 4,
          ko: "저는 이제 중요한 날 전날 밤 항상 체크리스트를 확인해요.",
          en: "I always double-check my list the night before.",
          steps: [
            { ko: "저는 항상 재확인해요", add: "I always double-check" },
            { ko: "+ 제 체크리스트를", add: "my list" },
            { ko: "+ 전날 밤에", add: "the night before." }
          ],
          point: "double-check = 실수 이후 습관 변화 마무리 핵심 동사"
        },
        {
          no: 5,
          ko: "그땐 아찔했지만 이제는 웃으며 얘기하는 추억이에요.",
          en: "It felt scary then, but I laugh about it now.",
          steps: [
            { ko: "그땐 무섭게 느껴졌어요", add: "It felt scary then," },
            { ko: "+ 하지만 저는 웃어요", add: "but I laugh" },
            { ko: "+ 이제는 그 일을 두고", add: "about it now." }
          ],
          point: "then vs now 대비 = 해프닝 스토리의 깔끔한 마무리"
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
          ko: "토요일 저녁 7시에 두 명 예약하려고 전화했어요.",
          en: "I am calling to book a table for two Saturday.",
          steps: [
            { ko: "예약하려고 전화했어요", add: "I am calling to book" },
            { ko: "+ 두 명 자리를", add: "a table for two" },
            { ko: "+ 토요일에", add: "Saturday." }
          ],
          point: "I am calling to book ~ = 11번 전화 롤플레이 100% 만능 오프닝"
        },
        {
          no: 2,
          ko: "건물에 주차 공간이 있는지 알려주실 수 있나요?",
          en: "Could you tell me if parking is available there?",
          steps: [
            { ko: "저에게 말씀해 주실 수 있나요", add: "Could you tell me" },
            { ko: "+ 주차가 가능한지", add: "if parking is available" },
            { ko: "+ 거기에?", add: "there?" }
          ],
          point: "Could you tell me if ~? = 공손한 질문 패턴"
        },
        {
          no: 3,
          ko: "어제 받은 제품에 하자가 있어서 교환하고 싶어요.",
          en: "I received a defective item and want an exchange.",
          steps: [
            { ko: "저는 하자 있는 물건을 받았어요", add: "I received a defective item" },
            { ko: "+ 그리고 원해요", add: "and want" },
            { ko: "+ 교환을", add: "an exchange." }
          ],
          point: "received a defective item = 12번 문제 해결 롤플레이 핵심"
        },
        {
          no: 4,
          ko: "재고가 없다면 전액 환불을 받을 수 있을까요?",
          en: "Could I get a full refund if it's sold out?",
          steps: [
            { ko: "전액 환불 받을 수 있을까요", add: "Could I get a full refund" },
            { ko: "+ 만약 그것이", add: "if it's" },
            { ko: "+ 품절이라면?", add: "sold out?" }
          ],
          point: "get a full refund = 대안 제시 필수 동사구"
        },
        {
          no: 5,
          ko: "우리 미팅을 다음 주 화요일로 옮길 수 있을까요?",
          en: "Could we reschedule our meeting to next Tuesday?",
          steps: [
            { ko: "일정을 다시 잡을 수 있을까요", add: "Could we reschedule" },
            { ko: "+ 우리 미팅을", add: "our meeting" },
            { ko: "+ 다음 주 화요일로?", add: "to next Tuesday?" }
          ],
          point: "reschedule A to B = 약속 변경 롤플레이 1순위 동사"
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
          ko: "우리 팀은 출시 직전 느린 로딩 문제에 직면했습니다.",
          en: "Our team faced slow load times right before launch.",
          steps: [
            { ko: "우리 팀은 직면했어요", add: "Our team faced" },
            { ko: "+ 느린 로딩 시간에", add: "slow load times" },
            { ko: "+ 출시 바로 직전에", add: "right before launch." }
          ],
          point: "face + 문제 = STAR 기법 Situation 시작 핵심 동사"
        },
        {
          no: 2,
          ko: "저는 원인을 찾아 불필요한 API 호출을 절반으로 줄였습니다.",
          en: "I found the cause and cut API calls in half.",
          steps: [
            { ko: "저는 원인을 찾았어요", add: "I found the cause" },
            { ko: "+ 그리고 API 호출을 줄였어요", add: "and cut API calls" },
            { ko: "+ 절반으로", add: "in half." }
          ],
          point: "cut A in half = Action을 강렬하게 보여주는 원어민 동사구"
        },
        {
          no: 3,
          ko: "그 결과 로딩 속도가 40% 빨라지고 이탈률이 줄었습니다.",
          en: "Load times improved by forty percent and bounce rates dropped.",
          steps: [
            { ko: "로딩 속도가 개선됐어요", add: "Load times improved" },
            { ko: "+ 40%만큼", add: "by forty percent" },
            { ko: "+ 그리고 이탈률이 떨어졌어요", add: "and bounce rates dropped." }
          ],
          point: "improved by 숫자 + dropped = STAR Result 정량 성과 공식"
        },
        {
          no: 4,
          ko: "저는 우선순위를 정해 촉박한 마감 내에 끝냈습니다.",
          en: "I set clear priorities and met the tight deadline.",
          steps: [
            { ko: "저는 명확한 우선순위를 세웠어요", add: "I set clear priorities" },
            { ko: "+ 그리고 맞췄어요", add: "and met" },
            { ko: "+ 촉박한 마감을", add: "the tight deadline." }
          ],
          point: "meet a deadline = 마감을 지키다 (필수 비즈니스 연어)"
        },
        {
          no: 5,
          ko: "저는 그 일을 통해 빠른 데이터 검증의 가치를 배웠습니다.",
          en: "I learned the value of fast testing through that project.",
          steps: [
            { ko: "저는 가치를 배웠어요", add: "I learned the value" },
            { ko: "+ 빠른 실험의", add: "of fast testing" },
            { ko: "+ 그 프로젝트를 통해", add: "through that project." }
          ],
          point: "learned the value of ~ = STAR 답변 마무리에 인사이트 추가"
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
          ko: "귀사의 사용자 중심 제품 혁신에 끌려 지원했습니다.",
          en: "I applied because I admire your user-focused product innovation.",
          steps: [
            { ko: "저는 지원했어요", add: "I applied because" },
            { ko: "+ 제가 존경해서", add: "I admire" },
            { ko: "+ 귀사의 사용자 중심 혁신을", add: "your user-focused product innovation." }
          ],
          point: "I applied because I admire ~ = 지원 동기 정석 동사"
        },
        {
          no: 2,
          ko: "세부 사항에 집중하는 편이라 이제 시간 제한을 둡니다.",
          en: "I overthink details sometimes, so I set strict time limits.",
          steps: [
            { ko: "저는 가끔 디테일을 과하게 고민해요", add: "I overthink details sometimes," },
            { ko: "+ 그래서 저는 정해요", add: "so I set" },
            { ko: "+ 엄격한 시간 제한을", add: "strict time limits." }
          ],
          point: "overthink(약점 인정) + so I set(해결 행동) = 약점 질문 모범 답안"
        },
        {
          no: 3,
          ko: "동료와 의견이 다를 때 먼저 끝까지 경청했습니다.",
          en: "I listened closely to my teammate's view before responding.",
          steps: [
            { ko: "저는 주의 깊게 들었어요", add: "I listened closely" },
            { ko: "+ 동료의 관점을", add: "to my teammate's view" },
            { ko: "+ 대답하기 전에", add: "before responding." }
          ],
          point: "listen closely to ~ = 갈등 해결 질문 1순위 동사"
        },
        {
          no: 4,
          ko: "우리는 객관적 데이터를 함께 보고 합의점을 찾았습니다.",
          en: "We reviewed objective data together and reached an agreement.",
          steps: [
            { ko: "우리는 객관적 데이터를 검토했어요", add: "We reviewed objective data" },
            { ko: "+ 함께", add: "together" },
            { ko: "+ 그리고 합의에 도달했어요", add: "and reached an agreement." }
          ],
          point: "reach an agreement = 합의를 이끌어내다"
        },
        {
          no: 5,
          ko: "입사 후 첫 90일간 가장 기대하시는 성과는 무엇인가요?",
          en: "What does success look like in the first ninety days?",
          steps: [
            { ko: "성공은 어떤 모습일까요", add: "What does success look like" },
            { ko: "+ 첫 90일 동안?", add: "in the first ninety days?" }
          ],
          point: "면접 마지막 역질문 1순위 — 채용 담당자가 가장 좋아하는 질문"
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
          ko: "오늘 회의의 핵심 안건부터 빠르게 공유드리겠습니다.",
          en: "Let me quickly walk you through today's main agenda.",
          steps: [
            { ko: "제가 빠르게 안내해 드릴게요", add: "Let me quickly walk you" },
            { ko: "+ 전체적으로 훑어보며", add: "through" },
            { ko: "+ 오늘의 핵심 안건을", add: "today's main agenda." }
          ],
          point: "walk someone through ~ = 회의·발표 오프닝 원어민 1위 동사구"
        },
        {
          no: 2,
          ko: "그 방향에 동의하지만 일정 리스크도 점검해야 합니다.",
          en: "I agree with that approach, though we need risk checks.",
          steps: [
            { ko: "저는 그 방향에 동의해요", add: "I agree with that approach," },
            { ko: "+ 하지만 우리는 필요해요", add: "though we need" },
            { ko: "+ 리스크 점검이", add: "risk checks." }
          ],
          point: "agree with ~, though ~ = 부드럽게 보완 의견을 제시하는 구조"
        },
        {
          no: 3,
          ko: "방금 말씀하신 마지막 요점을 한 번 더 명확히 해주실래요?",
          en: "Could you clarify that last point to align everyone?",
          steps: [
            { ko: "명확히 해주실 수 있나요", add: "Could you clarify" },
            { ko: "+ 방금 마지막 요점을", add: "that last point" },
            { ko: "+ 모두 뜻을 맞추기 위해?", add: "to align everyone?" }
          ],
          point: "clarify + align = 실무 회의에서 자주 쓰이는 핵심 동사"
        },
        {
          no: 4,
          ko: "이 부분은 제가 금요일 오후까지 슬랙으로 공유드리겠습니다.",
          en: "I will handle this part and update Slack by Friday.",
          steps: [
            { ko: "제가 이 부분을 맡을게요", add: "I will handle this part" },
            { ko: "+ 그리고 슬랙에 공유할게요", add: "and update Slack" },
            { ko: "+ 금요일까지", add: "by Friday." }
          ],
          point: "handle + update + by 기한 = 깔끔한 액션 아이템 선언"
        },
        {
          no: 5,
          ko: "오늘 시간 감사드리며 회의록은 곧 이메일로 보내드리겠습니다.",
          en: "Thanks for your time, and I'll send the notes shortly.",
          steps: [
            { ko: "시간 내주셔서 감사합니다", add: "Thanks for your time," },
            { ko: "+ 그리고 제가 보낼게요", add: "and I'll send" },
            { ko: "+ 회의록을 곧", add: "the notes shortly." }
          ],
          point: "send ~ shortly = 회의 마무리 후속 조치 정석 표현"
        }
      ]
    }
  ]
};
