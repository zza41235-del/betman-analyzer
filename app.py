import streamlit as st
import pandas as pd
import plotly.graph_objects as go

# 앱 기본 설정
st.set_page_config(page_title="배트맨 배당 분석기", page_icon="💰", layout="centered")

st.title("💰 배트맨 배당 분석 및 진짜 승률 추출기")
st.markdown("배트맨이 제시한 배당에 숨겨진 **마진(절삭률)**을 제거하고, 그들이 예측한 **'진짜 승률'**을 역산합니다.")

# 1. 폰에서 입력하기 쉬운 UI 구성
st.subheader("📊 오늘의 경기 배당 입력")
col1, col2 = st.columns(2)

with col1:
    home_team = st.text_input("홈 팀 이름", value="KIA")
    home_odds = st.number_input("홈 팀 승리 배당", min_value=1.01, value=1.70, step=0.01)

with col2:
    away_team = st.text_input("원정 팀 이름", value="LG")
    away_odds = st.number_input("원정 팀 승리 배당", min_value=1.01, value=1.80, step=0.01)

# 2. 배당 분석 핵심 엔진 가동
if home_odds > 0 and away_odds > 0:
    # 내재 확률 계산 (단순 배당의 역수)
    implied_prob_home = (1 / home_odds) * 100
    implied_prob_away = (1 / away_odds) * 100
    total_implied = implied_prob_home + implied_prob_away
    
    # 환급률 및 배트맨 마진 계산
    payout_rate = (100 / total_implied) * 100
    margin = 100 - payout_rate
    
    # 마진을 제거한 '진짜 확률 (True Probability)'
    true_prob_home = (implied_prob_home / total_implied) * 100
    true_prob_away = (implied_prob_away / total_implied) * 100

    st.divider()
    
    # 3. 결과 출력 화면 (사용자가 보기 쉽게)
    st.subheader("🔍 분석 결과")
    
    # 핵심 데이터 강조 표시
    metric1, metric2 = st.columns(2)
    metric1.metric(label="배트맨 환급률", value=f"{payout_rate:.1f}%", delta=f"마진 {margin:.1f}%", delta_color="inverse")
    metric2.metric(label="배당 합계 (100% 초과분)", value=f"{total_implied:.1f}%")
    
    st.markdown(f"👉 배트맨은 이 경기에서 평균적으로 **{margin:.1f}%의 수익**을 떼어갑니다.")
    
    # 진짜 승률 비교 그래프 (Plotly 사용)
    st.markdown("### 🎯 마진을 제거한 [진짜 승률]")
    
    fig = go.Figure()
    
    # 가로형 막대 그래프로 진짜 승률 직관적 비교
    fig.add_trace(go.Bar(
        y=['진짜 승률'],
        x=[true_prob_home],
        name=f'{home_team} (홈)',
        orientation='h',
        marker=dict(color='#ea0029'),
        text=f"{home_team} {true_prob_home:.1f}%",
        textposition='inside'
    ))
    
    fig.add_trace(go.Bar(
        y=['진짜 승률'],
        x=[true_prob_away],
        name=f'{away_team} (원정)',
        orientation='h',
        marker=dict(color='#222222'),
        text=f"{away_team} {true_prob_away:.1f}%",
        textposition='inside'
    ))
    
    fig.update_layout(
        barmode='stack',
        xaxis=dict(range=[0, 100], showgrid=False, zeroline=False, visible=False),
        yaxis=dict(visible=False),
        height=150,
        margin=dict(l=0, r=0, t=0, b=0),
        plot_bgcolor='white'
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # 최종 코멘트
    st.info(f"💡 분석 결론: 배당을 역산한 결과, 배트맨 시스템은 **[{home_team if true_prob_home > true_prob_away else away_team}]**의 승리 확률을 더 높게 평가하고 있습니다.")
