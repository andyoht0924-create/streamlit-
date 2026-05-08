import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

st.set_page_config(page_title="심부전 데이터 시각화", layout="centered")
st.title("심부전 데이터 시각화 과제")

@st.cache_data
def load_data():
    df_a = pd.read_json('heart_failure_a.json')
    df_b = pd.read_json('heart_failure_b.json')
    df = pd.merge(df_a, df_b, on='person_id', how='inner')
    return df

df = load_data()

st.header("1. 박출계수와 나이의 상관관계")
st.write("요구사항: `jointplot` 그대로 Streamlit으로 구현")

fig_joint = sns.jointplot(data=df, x='ejection_fraction', y='age', hue='DEATH_EVENT')
st.pyplot(fig_joint.figure)

st.divider()

st.header("2. 죽음과 혈소판의 상관관계")
st.write("요구사항: 스모킹 여부를 라디오 버튼으로 선택하여 표시")

smoke_choice = st.radio(
    "흡연 여부 선택", 
    ("전체 보기", "흡연 안 함 (0)", "흡연 (1)"))

fig_violin, ax_violin = plt.subplots()

if smoke_choice == "전체 보기":
    sns.violinplot(data=df, x='DEATH_EVENT', y='platelets', hue='smoking', split=True, ax=ax_violin)
elif smoke_choice == "흡연 안 함 (0)":
    filtered_df = df[df['smoking'] == 0]
    sns.violinplot(data=filtered_df, x='DEATH_EVENT', y='platelets', ax=ax_violin)
else:
    filtered_df = df[df['smoking'] == 1]
    sns.violinplot(data=filtered_df, x='DEATH_EVENT', y='platelets', ax=ax_violin)

st.pyplot(fig_violin)

st.divider()

st.header("3. 생존 기간(time) 분포")
st.write("요구사항: 심박출(ejection_fraction) 범위를 슬라이더로 선택하여 한정")

min_ef = float(df['ejection_fraction'].min())
max_ef = float(df['ejection_fraction'].max())

ef_range = st.slider(
    "심박출(ejection_fraction) 범위 설정",
    min_value=min_ef,
    max_value=max_ef,
    value=(min_ef, max_ef))

filtered_df2 = df[(df['ejection_fraction'] >= ef_range[0]) & (df['ejection_fraction'] <= ef_range[1])]

fig_hist, ax_hist = plt.subplots()
sns.histplot(data=filtered_df2, x='time', bins=20, hue='DEATH_EVENT', ax=ax_hist)
st.pyplot(fig_hist)