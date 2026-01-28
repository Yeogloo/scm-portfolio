import streamlit as st

# 페이지 설정
st.set_page_config(
    page_title="Yeo Joon Soo | SCM & Ops Expert",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ========== 사이드바 ==========
with st.sidebar:
    st.markdown("## **Yeo Joon Soo**")
    st.markdown("### SCM & Ops Expert")
    st.markdown("---")
    
    # 연락처
    st.markdown("**📧 Contact**")
    st.markdown("contact@example.com")
    st.markdown("010-0000-0000")
    st.markdown("[LinkedIn](https://linkedin.com) · [GitHub](https://github.com)")
    st.markdown("---")
    
    # Skills (프로그레스 바 스타일)
    st.markdown("**🔧 Skills**")
    
    skills_data = [
        ("SCM Domain", 95),
        ("Data Analytics (SQL/MongoDB)", 90),
        ("Demand & Risk Mgmt", 92),
        ("Procurement & Cost", 88),
        ("3PL / Vendor Mgmt", 85),
        ("Operations (Retool)", 87),
        ("English (Business)", 95),
    ]
    
    for skill_name, pct in skills_data:
        st.markdown(f"**{skill_name}**")
        st.progress(pct / 100)
    
    st.markdown("---")

# ========== 커스텀 CSS (SCM 대시보드 스타일) ==========
st.markdown("""
<style>
    .main-header {
        text-align: center;
        padding: 1.5rem 0;
        margin-bottom: 2rem;
        background: linear-gradient(135deg, #1e3a5f 0%, #2d5a87 100%);
        border-radius: 12px;
        color: white;
        font-size: 1.4rem;
        font-weight: 600;
    }
    .metric-card {
        background: #f8fafc;
        border-radius: 10px;
        padding: 1rem;
        border-left: 4px solid #1e3a5f;
    }
    .section-title {
        color: #1e3a5f;
        font-weight: 700;
        margin-top: 2rem;
        margin-bottom: 1rem;
    }
</style>
""", unsafe_allow_html=True)

# ========== 메인 헤더 ==========
st.markdown(
    '<p class="main-header">실물 제조와 IT 운영을 겸비한 하이브리드 SCM 전문가</p>',
    unsafe_allow_html=True
)

# ========== Core Metrics (4컬럼) ==========
st.markdown("### 📈 Core Metrics")
m1, m2, m3, m4 = st.columns(4)

with m1:
    st.metric(
        label="Cost Saving",
        value="30% 절감",
        delta="Global Sourcing"
    )

with m2:
    st.metric(
        label="Logistics",
        value="22개 거점",
        delta="최적화 완료"
    )

with m3:
    st.metric(
        label="Risk Mgmt",
        value="0.08% 관리",
        delta="조기 경보"
    )

with m4:
    st.metric(
        label="Profitability",
        value="15% 개선",
        delta="매입 원가율"
    )

st.markdown("---")

# ========== Professional Experience (Expander) ==========
st.markdown("## 💼 Professional Experience")

# 1. Gravity Labs (머니워크)
with st.expander("**1. Gravity Labs (머니워크) | Operation & Process Manager** — 2023.04 - 2025.06"):
    st.markdown("**Summary**")
    st.markdown(
        "대규모 트래픽(MAU 100만) 환경에서의 **운영 프로세스 자동화** 및 **데이터 기반 리스크 관리 시스템** 구축"
    )
    st.markdown("---")
    st.markdown("**Key Achievements**")
    st.markdown("""
    **Demand Forecasting & Risk Management**
    - **조기 경보 시스템(EWS) 구축 :** 국가별/시간대별 데이터 추이를 분석해 'DAU 대비 이슈 발생률 0.08%'라는 임계치를 도출. 이를 SCM의 **안전 재고 관리 기법**에 대입하여, 트래픽 폭주 및 장애 발생을 조기에 감지하는 자동 알림 파이프라인 구축
    - **가상 자산 정합성 확보 :** 포인트 소실 등 재고 불일치 이슈 해결을 위해 직접 **MongoDB 쿼리 30여 종을 설계**. 데이터 전수 조사를 통해 누수 원인을 규명하고 시스템적 차단 로직 적용

    **Process Innovation & System Building**
    - **No-code(Retool) 기반 운영 시스템 자체 개발 :** 개발팀 의존도를 낮추기 위해 보안 권한(RBAC)이 적용된 운영 대시보드를 직접 기획/개발. 외부 협력사(CS/물류 대행)와의 협업 리드타임을 획기적으로 단축
    - **운영 효율화 :** 상담 퍼널 개선 및 버그 리포트 프로세스 자동화를 통해 **1인 체제로 MAU 50만 트래픽**을 감당하는 고효율 운영 구조 확립

    **Vendor Management & Profitability**
    - **공급가율(CoGS) 15% 절감 :** 선물샵 입점 공급사 대상 경쟁 입찰 시스템 도입 및 단가 재협상을 통해 매입 원가율을 평균 15% 개선. (SCM의 Procurement 성과)
    """)

# 2. Parabara (파라바라)
with st.expander("**2. Parabara (파라바라) | Co-Founder & COO (SCM 총괄)** — 2019.07 - 2022.02"):
    st.markdown("**Summary**")
    st.markdown(
        "키오스크 하드웨어의 **기획-소싱-제조-물류-설치** 전 과정을 총괄한 **End-to-End SCM** 경험"
    )
    st.markdown("---")
    st.markdown("**Key Achievements**")
    st.markdown("""
    **Cost Saving & Procurement**
    - **제조 원가 30% 절감 달성 :** 기존 국내 소싱 의존도에서 탈피, 중국 심천 등 **Global Sourcing**을 통한 공급망 다각화 및 설계 최적화 수행. 키오스크 대당 제작 단가를 약 200만 원 절감.
    - **BOM 최적화 :** 불필요한 공정을 제거하고 대체 부품을 발굴하여 리드타임 단축 및 생산 효율성 증대.

    **Logistics Planning & Operations**
    - **Last-mile Logistics 최적화 :** 용산 아이파크몰, 코엑스 등 수도권 핵심 거점 22개소에 대한 키오스크 운송 및 설치 프로세스 수립. 특수 화물 운송 업체(3PL) 선정 및 운송 루트 최적화로 물류비용 절감.
    - **O4O 인프라 유지보수 :** 기기 고장 및 재고 부족 상황에 대비한 **권역별 순회 점검 프로세스**를 구축하여 가동률 99% 유지.

    **Strategic Alliance & Inventory Optimization**
    - **Cold Start 문제 해결 :** 신규 기기의 초기 유동성 확보를 위해 기기 내 적재율(Fill Rate)이 거래 활성화의 핵심 변수임을 파악, '아름다운가게'와 전략적 파트너십 체결.
    - **재고 비용 Zero화 :** 선입고 후정산 프로세스를 직접 설계하여, 운전자본 투입 없이 양질의 초기 재고를 확보. 기기 가동률 60% 상시 유지를 통해 초기 거점 활성화 주도.

    **Investment & Feasibility Study**
    - **SCM 기반 투자 유치 :** 하드웨어 양산 및 물류 확장 계획을 포함한 사업 타당성 분석을 통해 누적 7억 원(Series Pre-A) 투자 유치 성공.

    **Media & Press Coverage**
    - 자판기 이용한 비대면 중고거래 서비스 '파라바라'
    - 파라바라, 엑스클로젯과 오프라인 중고명품 판매
    """)

st.markdown("---")
st.caption("SCM & Ops Expert | Yeo Joon Soo Portfolio")
