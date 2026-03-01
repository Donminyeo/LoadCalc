import streamlit as st
from PIL import Image
import pandas as pd
import base64

def get_image_base64(path):
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode()

st.markdown("""
    <style>
    /* metric style */
    [data-testid="stMetricLabel"] p {
        font-size: 25px;
        text-decoration: underline;
    }
    </style>
""", unsafe_allow_html=True)

st.markdown("""
    <style>
    /* metric style */
    [data-testid="stMetricValue"] * {
        background-color: yellow;
        width: fit-content; /* 바탕색을 텍스트 길이에 맞춤 */
        border-radius: 15px;
        padding: 5px 10px;
        color: red;
        font-size: 40px;
        font-weight: bold;
    }
    </style>
""", unsafe_allow_html=True)

st.markdown(
    """
    <style>
    /* 재사용 가능한 공통 스타일 클래스 생성 (.highlight-box) */
    .highlight-box {
        color: red;                 
        font-size: 25px;            
        background-color: yellow;   
        width: fit-content;         
        padding: 5px 15px;          
        border-radius: 15px; 
        font-weight: bold; /* 위젯과 비슷한 두께감을 위해 굵기 추가 */
        margin-bottom: 1rem; /* 아래 요소와의 여백 */
    }
    </style>
    """,
    unsafe_allow_html=True
)

st.markdown(
    """
    <style>
    /* 재사용 가능한 공통 스타일 클래스 생성 (.unhighlight-box) */
    .unhighlight-box {
        color: black;                 
        font-size: 25px;            
        margin-bottom: 1rem; /* 아래 요소와의 여백 */
    }
    </style>
    """,
    unsafe_allow_html=True
)

image_dmn = Image.open("dmn_img.jpg")
image_insta = Image.open("Instagram_icon.png")
image_gmail = Image.open("gmail_icon.png")

# File path and URL
image_insta_path = 'Instagram_icon.png'
image_gmail_path = 'gmail_icon.png'
insta_target_url = 'https://www.instagram.com/donminyeo_/'
gmail_target_url = 'mailto:donminyeo_@naver.com?subject=돈미녀 대출 계산기 관련 문의'
# Generate HTML
try:
    img_insta_base64 = get_image_base64(image_insta_path)
    img_gmail_base64 = get_image_base64(image_gmail_path)
    # Using raw HTML with Base64 src
except FileNotFoundError:
    st.error("Image file not found.")


st.title("❤️돈미녀의")
st.title("영끌 대출 계산기❤️")

col1, col2 = st.columns([14, 1])
with col2:
    st.markdown("*v1.3*")

col1, col2, col3 = st.columns([2, 8, 2])

with col1:
    st.image(image_dmn, use_container_width=False)

with col2:
    st.markdown(
        f'<a href="{insta_target_url}"><img src="data:image/png;base64,{img_insta_base64}" width="40"></a>',
        unsafe_allow_html=True
    )
    st.markdown(
        f'<a href="{gmail_target_url}"><img src="data:image/png;base64,{img_gmail_base64}" width="40"></a>',
        unsafe_allow_html=True
    )

area_dict = {'수도권(서울, 경기12)':0, '수도권(비규제)':1, '비수도권(지방)':2}
house_history_dict = {'생애최초':0, '현재 무주택 (과거 소유)':1,'1주택':2, '2주택 이상':3}
marriage_history_dict = {'미혼':0, '기혼':1}
financial_sector_pref_dict = {'1금융권 금리 우대':0, '대출 한도 최대화(2금융권)':1}
stress2_int_rate_add = 0.75
stress3_int_rate_add = 1.5
area_cap1 = 6 #15억 이하
area_cap2 = 4 #25억 이하
area_cap3 = 2 #25억 초과

st.info('💡돈미녀 영끌 대출 계산기 결과에는 일부 오차가 있을 수 있습니다')
st.divider()
st.subheader("정보를 입력하세요 🤗")

area_input = st.radio("❤️지역", ["수도권(서울, 경기12)", "수도권(비규제)", "비수도권(지방)"], key='area_key')
area = int(area_dict[area_input])

house_price_input = st.number_input("🩷KB 시세 주택 가격 (억)", min_value=0., max_value=100., format='%0.1f')
house_price = float(house_price_input)
if house_price <= 9:
    house_price_idx = 0
elif house_price <= 15:
    house_price_idx = 1
elif house_price <= 25:
    house_price_idx = 2
else:
    house_price_idx = 3

house_history_input = st.radio("🧡주택 소유 이력", ["생애최초", "현재 무주택 (과거 소유)", "1주택", "2주택 이상"], key='hhistory_key')
house_history = int(house_history_dict[house_history_input])

marriage_history_input = st.radio("💛혼인신고 여부", ["미혼", "기혼"], key='mh_key')
marriage_history = int(marriage_history_dict[marriage_history_input])

if marriage_history == 0:
    income_input = st.number_input("💚소득 (억)", min_value=0., format='%0.2f')
else:
    income_husband_input = st.number_input("💙남편 소득 (억)", min_value=0., format='%0.2f')
    income_wife_input = st.number_input("🩵아내 소득 (억)", min_value=0., format='%0.2f')

financial_sector_pref_input = st.radio("💜금융권 선호도", ["1금융권 금리 우대", "대출 한도 최대화(2금융권)"], key='fsp_key')
financial_sector_pref = int(financial_sector_pref_dict[financial_sector_pref_input])
if financial_sector_pref == 0:
    st.info("기본, DSR 40% 적용")
else:
    st.warning("**보험사 등 제2금융권 활용, DSR 50% 가능**")
#st.write(financial_sector_pref)

int_rate_input = st.number_input("🤎예상 대출 금리 (%)", min_value=0., max_value=20., format='%0.2f')
int_rate = float(int_rate_input)

## LTV 기준 한도 계산
area_dict = {0: '수도권(서울, 경기12)', 1: '수도권(비규제)', 2: '비수도권(지방)'}
house_history_dict = {0: '생애최초', 1: '현재 무주택(과거 소유 이력 있음)', 2: '1주택', 3: '2주택 이상'}

if marriage_history == 0:
    income_total = income_input
else:
    income_total = income_husband_input + income_wife_input
    if income_husband_input >= income_wife_input:
        income_bigger = income_husband_input
    else:
        income_bigger = income_wife_input

LTV = 1 #temp
LTV_condition = ""
if area == 0:
    if house_history == 0:
        LTV = 0.7
    elif house_history == 1:
        if income_total <= 0.9 and house_price <= 9:
            st.markdown("*서민실수요 적용*")
            LTV_condition = "(*서민 실 수요 적용*)"
            LTV = 0.6
        else:
            st.markdown("*서민실수요 미적용*")
            LTV_condition = "(*서민 실 수요 미적용*)"
            LTV = 0.4
    elif house_history == 2:
        LTV = 0.4
    else:
        LTV = -1

elif area == 1:
    if house_history == 0:
        LTV = 0.7
    elif house_history == 1:
        LTV = 0.7
    elif house_history == 2:
        LTV = 0.6
    else:
        LTV = -1

else:
    if house_history == 0:
        LTV = 0.8
    elif house_history == 1:
        LTV = 0.7
    elif house_history == 2:
        LTV = 0.6
    else:
        LTV = 0.6

if LTV != -1:
    LTV_outcome = house_price * LTV


##DSR 기준 한도 계산
DSR = 0.4 if financial_sector_pref == 0 else 0.5

PMT = (income_total * DSR) / 12

if house_history == 2:  ##스트레스 2단계
    int_rate_final = int_rate + stress2_int_rate_add
else:  ##스트레스 3단계
    int_rate_final = int_rate + stress3_int_rate_add
int_rate_final = int_rate_final / 100
int_rate_final = int_rate_final / 12

n = 12 * 30
P = PMT * (((1 + int_rate_final) ** n) - 1) / (int_rate_final * ((1 + int_rate_final) ** n))

DSR_outcome = P


if st.button('계산🎉🎉'):

    st.divider()
    st.subheader("사용자 상황")

    if marriage_history == 0:
        index_list = ['지역','주택 가격(억)','주택소유 이력','혼인신고 여부','소득(억)','선호 금융권','예상 대출금리(%)']
        data_list = [area_input, house_price_input, house_history_input, marriage_history_input, income_input, financial_sector_pref_input, int_rate_input]
    else:
        index_list = ['지역', '주택 가격(억)', '주택소유 이력', '혼인신고 여부', '남편 소득(억)', '아내 소득(억)', '선호 금융권', '예상 대출금리(%)']
        data_list = [area_input, house_price_input, house_history_input, marriage_history_input, income_husband_input, income_wife_input, financial_sector_pref_input,
                      int_rate_input]
    df_dic = pd.Series(data=data_list, index=index_list, name='사용자')
    st.dataframe(data=df_dic, width=400)


    st.divider()
    st.subheader("예측치 (30년 만기 기준)")

    if LTV == -1:
        st.markdown("<h3 style='color:red;'>⛔수도권 다주택자 대출 전면 금지로 대출 불가⛔</h3>", unsafe_allow_html=True)

    else:
        ##LTV 예측값
        st.markdown("> 📢LTV는 지역 및 주택보유 이력으로 산정 <br>"
                    "단, 규제지역 무주택일 경우, 집 가격 및 소득에 따라 서민실수요 LTV 한도 가능", unsafe_allow_html=True)
        st.markdown("**LTV 기준 값{}: {}%**".format(LTV_condition, LTV * 100))


        ##DSR 예측값
        st.markdown("> 📢DSR은 선호 금융권, 소득 및 예상 대출금리로 산정 <br>"
                    "단, 지역에 따라 대출 한도 계산시에 한정하여 금리가 가산됨", unsafe_allow_html=True)

        if area == 2:  ##스트레스 2단계
            rate_str = "스트레스 2단계 👉 (예상 대출금리 + {}%)".format(stress2_int_rate_add)
        else:  ##스트레스 3단계
            rate_str = "스트레스 3단계 👉 (예상 대출금리 + {}%)".format(stress3_int_rate_add)

        if financial_sector_pref == 0:
            st.markdown("**DSR 기준 값: 40% & {}**".format(rate_str))
        else:
            st.markdown("**DSR 기준 값: 50% & {}**".format(rate_str))


        df_dic = {'기준한도 (억)': [LTV_outcome, DSR_outcome]}
        df = pd.DataFrame(df_dic, index=['LTV', 'DSR'])
        df = df.style.format('{:.2f}')
        st.dataframe(df)

        outcome_final = LTV_outcome if LTV_outcome < DSR_outcome else DSR_outcome

        if marriage_history == 0: #LTV와 DSR중 작은 것
            if area != 0:
                #st.markdown('#### 대출 한도: {:.2f}억'.format(min(LTV_outcome, DSR_outcome)))
                result_html = '<div class="highlight-box">대출 한도: {:.2f}억</div>'.format(min(LTV_outcome, DSR_outcome))
                st.markdown(result_html, unsafe_allow_html=True)
            else: #규제지역 캡을 고려할때는 스타일 제거
                result_html = '<div class="unhighlight-box">대출 한도: {:.2f}억</div>'.format(min(LTV_outcome, DSR_outcome))
                st.markdown(result_html, unsafe_allow_html=True)
            st.write('')

        else: #결혼했다면, 캡 + 한사람의 신용대출 추가로 가능
            st.markdown('*결혼하였으므로 소득 높은 사람의 추가 신용대출 가능 (1억 한도)*')
            outcome_original = outcome_final #신용대출 더하기 전
            credit_loan = income_bigger if income_bigger < 1 else 1

            if income_bigger < 1:
                outcome_final = outcome_original + income_bigger
            else: #1억보다 소득이 높아도 최대 1억 가능
                outcome_final = outcome_original + 1

            st.caption('(대출 한도: {:.2f}억 + 신용 대출: {:.2f}억)'.format(outcome_original, credit_loan))

            if area != 0:
                #st.markdown('#### 대출 한도: {:.2f}억'.format(outcome_final))
                result_html = '<div class="highlight-box">대출 한도: {:.2f}억</div>'.format(outcome_final)
                st.markdown(result_html, unsafe_allow_html=True)
            else:  # 규제지역 캡을 고려할때는 스타일 제거
                result_html = '<div class="unhighlight-box">대출 한도: {:.2f}억</div>'.format(outcome_final)
                st.markdown(result_html, unsafe_allow_html=True)
            st.write('')

        #st.divider()
        # 규제지역이면 캡 고려 필요
        if area == 0:
            if outcome_final != 0:
                outcome_final_org = outcome_final # 캡 고려하기 전 : Delta 구하는 목적
                if house_price_idx in range(2):  ## 15억 이하
                    st.error("‼️️️*추가로 규제지역 캡 고려 필요*‼️**15억 이하 매물에 대해, 대출 한도 {}억**".format(area_cap1))
                    ## 결혼했다면 outcome_original과 캡 중 작은 것 + 신용대출
                    if marriage_history == 1: #결혼했다면, 캡과 신용대출 더하기 전을 비교해서 작은것 + 추가 신용대출 가능
                        outcome_final = min(outcome_original, area_cap1) + credit_loan
                        st.caption('(대출 한도: {:.2f}억 + 신용 대출: {:.2f}억)'.format(min(outcome_original, area_cap1), credit_loan))
                    else: ## 결혼안했다면 outcome_final과 캡 중 작은 것
                        outcome_final = min(outcome_final, area_cap1)
                elif house_price_idx == 2: ## 25억 이하
                    st.error("‼️️️*추가로 규제지역 캡 고려 필요*‼️**25억 이하 매물에 대해, 대출 한도 {}억**".format(area_cap2))
                    ## 결혼했다면 outcome_original과 캡 중 작은 것 + 신용대출
                    if marriage_history == 1:  # 결혼했다면, 캡과 신용대출 더하기 전을 비교해서 작은것 + 추가 신용대출 가능
                        outcome_final = min(outcome_original, area_cap2) + credit_loan
                    else: ## 결혼안했다면 outcome_final과 캡 중 작은 것
                        outcome_final = min(outcome_final, area_cap2)
                else: ## 25억 초과
                    st.error("‼️️️*추가로 규제지역 캡 고려 필요*‼️**25억 초과 매물에 대해, 대출 한도 {}억**".format(area_cap3))
                    ## 결혼했다면 outcome_original과 캡 중 작은 것 + 신용대출
                    if marriage_history == 1:  # 결혼했다면, 캡과 신용대출 더하기 전을 비교해서 작은것 + 추가 신용대출 가능
                        outcome_final = min(outcome_original, area_cap3) + credit_loan
                    else:  ## 결혼안했다면 outcome_final과 캡 중 작은 것
                        outcome_final = min(outcome_final, area_cap3)


                delta = (outcome_final - outcome_final_org) / outcome_final_org * 100
                if delta == 0:
                    st.metric(label="**캡 적용 고려한 최종 대출 한도** (**변화 ❌**)", value='{:.2f}억'.format(outcome_final), delta='{:.2f}%'.format(delta))
                else:
                    st.metric(label="**캡 적용 고려한 최종 대출 한도** (**변화 ⭕**)", value='{:.2f}억'.format(outcome_final), delta='{:.2f}%'.format(delta))

        st.divider()
        st.write(
        '''
        🎉위에서 계산된 대출한도는 주택담보대출(+배우자 신용대출) 한도입니다. 가장 깐깐한 DSR 규제에 전혀 영향을 주지 않고, 추가로 실탄을 챙길 수 있는 합법적 자금 확보 방안을 꼭 확인하세요! (아래까지하면 진짜 영끌...!)
    
    **1. 합법적 부모님 찬스 (증여 및 차용)**: 혼인 시 양가 합쳐 최대 3억 원(각 1.5억)까지 증여세 0원! 추가로 연간 이자 차액 1천만 원 이하 세법을 활용하면 최대 2.17억 원까지 합법적인 무이자 차용도 가능합니다. (단, 꼼꼼한 차용증 작성과 이자 이체 내역 관리는 필수 ✍️)
    
    **2. 사내 대출 & 복지** : 은근히 놓치기 쉬운 혜택! 회사에서 지원하는 저리의 주택구입자금이나 대여금은 DSR 산정에 포함되지 않는 경우가 많습니다. 내일 당장 인사팀에 한도와 금리를 확인해 보세요.
    
    **3. 청약통장 & 연금저축 담보대출**: 자금이 급하다고 아까운 통장 절대 깨지 마세요! 내 통장에 든 예탁금을 담보로 받는 대출은 DSR을 우회하는 훌륭한 저금리 자금줄입니다.
    
    **4. 퇴직금 중간정산**: 무주택자가 생애 최초로 내 집 마련을 할 때는 직장인, 법인 대표 모두 합법적으로 퇴직금 중간정산이 가능합니다. 잠자는 내 돈을 깨워보세요.
    
    🔥 **나의 진짜 총자산 = 주담대(+배우자 신용) + [증여/차용] + [사내대출] + [통장 담보대출] + [퇴직금 정산]**''')

