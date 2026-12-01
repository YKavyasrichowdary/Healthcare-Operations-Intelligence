import streamlit as st
import pandas as pd
import plotly.express as px
st.set_page_config(page_title="Healthcare Operations Intelligence",page_icon="🏥",layout="wide")
st.markdown("""<style>.stApp{background:#0b1020;color:#e8edf7}[data-testid="stSidebar"]{background:#111a2e}div[data-testid="metric-container"]{background:#151f35;border:1px solid #263550;padding:14px;border-radius:13px}h1,h2,h3{color:#f3f6fc!important}</style>""",unsafe_allow_html=True)
df=pd.read_csv("data/healthcare_visits.csv",parse_dates=["Visit_Date"])
st.title("🏥 Healthcare Operations Intelligence")
st.caption("Hospital operations analytics | Synthetic portfolio dataset")
with st.sidebar:
    depts=st.multiselect("Department",sorted(df.Department.unique()),default=sorted(df.Department.unique()))
    triage=st.multiselect("Triage",["Critical","High","Medium","Low"],default=["Critical","High","Medium","Low"])
    outcomes=st.multiselect("Outcome",sorted(df.Outcome.unique()),default=sorted(df.Outcome.unique()))
    lo,hi=df.Visit_Date.min().date(),df.Visit_Date.max().date()
    dates=st.date_input("Visit date range",(lo,hi),min_value=lo,max_value=hi)
d=df[df.Department.isin(depts)&df.Triage_Level.isin(triage)&df.Outcome.isin(outcomes)&df.Visit_Date.between(pd.Timestamp(dates[0]),pd.Timestamp(dates[1]))]
if d.empty: st.warning("No data for these filters."); st.stop()
a,b,c,e=st.columns(4); a.metric("Patient visits",f"{len(d):,}"); b.metric("Average wait",f"{d.Wait_Time_Minutes.mean():.1f} min"); c.metric("Admission rate",f"{(d.Outcome=='Admitted').mean():.1%}"); e.metric("Average stay",f"{d.Length_of_Stay_Days.mean():.1f} days")
l,r=st.columns(2)
with l: st.subheader("Visits by department"); st.plotly_chart(px.bar(d.groupby("Department",as_index=False).size(),x="Department",y="size",color="size",template="plotly_dark"),use_container_width=True)
with r: st.subheader("Waiting time distribution"); st.plotly_chart(px.box(d,x="Department",y="Wait_Time_Minutes",color="Department",template="plotly_dark"),use_container_width=True)
l,r=st.columns(2)
with l:
    x=d.assign(Month=d.Visit_Date.dt.to_period("M").astype(str)).groupby("Month",as_index=False).size()
    st.subheader("Monthly visit trend"); st.plotly_chart(px.area(x,x="Month",y="size",template="plotly_dark"),use_container_width=True)
with r:
    x=d.groupby("Department",as_index=False).Bed_Occupancy_Pct.mean()
    st.subheader("Bed occupancy by department"); st.plotly_chart(px.bar(x,x="Department",y="Bed_Occupancy_Pct",text_auto=".1f",template="plotly_dark",color="Bed_Occupancy_Pct"),use_container_width=True)
st.subheader("Operational detail"); st.dataframe(d,use_container_width=True,hide_index=True)
st.download_button("Download filtered CSV",d.to_csv(index=False).encode(),"filtered_visits.csv")
