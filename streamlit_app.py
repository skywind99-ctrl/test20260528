import streamlit as streamlit_app  # 스트림릿 라이브러리 임포트

# 앱 제목 및 설명 (출력)
streamlit_app.title("🏆 나만의 3등 찾기 프로그램")
streamlit_app.write("참가자들의 이름과 점수를 입력하면 정확히 **3등**인 사람을 찾아줍니다!")

# 1. 사용자로부터 데이터 입력 받기 (입력)
# 사용자가 쉽게 입력할 수 있도록 예시 가이드를 제공합니다.
raw_input = streamlit_app.text_area(
    "참가자와 점수를 입력하세요. (형식: 이름 점수, 한 줄에 한 명씩)",
    value="철수 95\n영희 88\n민수 92\n길동 79\n짱구 85"
)

# 버튼을 누르면 계산을 시작합니다.
if streamlit_app.button("3등 찾기 시작!"):
    
    # 입력된 텍스트를 줄 바꿈 기준으로 나누어 리스트로 만듭니다.
    lines = raw_input.strip().split("\n")
    
    participants = [] # 학생 정보를 저장할 빈 리스트
    
    # 2. 반복문을 사용해 데이터 가공하기 (반복문)
    for line in lines:
        if line.strip(): # 빈 줄이 아니라면
            parts = line.split() # 공백을 기준으로 이름과 점수 분리
            
            # 이름과 점수가 올바르게 입력되었는지 확인하는 조건문
            if len(parts) == 2:
                name = parts[0]
                score = int(parts[1]) # 점수를 숫자로 변환
                participants.append({"이름": name, "점수": score})

    # 입력된 사람의 수가 3명 이상인지 확인하는 조건문 (조건문)
    if len(participants) < 3:
        streamlit_app.error("❌ 3등을 찾으려면 최소 3명 이상의 참가자를 입력해야 합니다.")
    else:
        # 점수를 기준으로 내림차순(높은 순) 정렬합니다.
        # 파이썬 내장 정렬 기능을 사용합니다.
        sorted_participants = sorted(participants, key=lambda x: x["점수"], reverse=True)
        
        # 3. 정렬된 결과 출력하기 (반복문 & 출력)
        streamlit_app.subheader("📊 전체 순위 확인")
        
        # 반복문을 돌며 순위대로 화면에 출력합니다.
        for rank, person in enumerate(sorted_participants, start=1):
            streamlit_app.write(f"**{rank}등**: {person['이름']} ({person['점수']}점)")
            
        # 4. 정확히 3등인 사람 출력하기 (출력)
        # 리스트의 인덱스는 0부터 시작하므로 3등은 [2]번 인덱스입니다.
        third_place = sorted_participants[2]
        
        streamlit_app.success(f"🎉 축하합니다! 오늘의 3등은 **{third_place['이름']}**님입니다! (점수: {third_place['점수']}점)")