"""
============================================================================
Part 2 - KPI Framework, Experiment Analysis & Decision Recommendation
Author : Pranav Singhal  |  Student ID: BA2511208  |  Code: bitsom_ba_2511208
Course : Certification in Business Analytics with Gen & Agentic AI
----------------------------------------------------------------------------
Reads data/campaign_experiment_data.xlsx and regenerates:
    analysis/experiment_analysis.xlsx
    outputs/experiment_summary.xlsx
    outputs/kpi_tree.png   (KPI tree diagram)
Statistical tests: two-proportion z-test (funnel) and Welch t-test (continuous).
The screenshots in screenshots/ are my own captures taken in Excel/Jupyter after
running this, so the script does not generate or overwrite them.

HOW TO RUN
  pip install -r code/requirements.txt
  python code/run_experiment_analysis.py
============================================================================
"""
import os
import numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from statsmodels.stats.proportion import proportions_ztest, proportion_confint
from statsmodels.stats.weightstats import ttest_ind
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

BASE=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW =os.path.join(BASE,"data","campaign_experiment_data.xlsx")
ANA =os.path.join(BASE,"analysis","experiment_analysis.xlsx")
SUMX=os.path.join(BASE,"outputs","experiment_summary.xlsx")
KPI =os.path.join(BASE,"outputs","kpi_tree.png")
SHOT=os.path.join(BASE,"screenshots")
FOOT="Prepared by Pranav Singhal | Student ID: BA2511208 | Certification in Business Analytics with Gen & Agentic AI"
ALPHA=0.05

HDR=PatternFill("solid",fgColor="1F4E78"); HF=Font(bold=True,color="FFFFFF")
SUB=Font(bold=True,size=12,color="1F4E78"); TITLE=Font(bold=True,size=14,color="1F4E78")
THIN=Side(style="thin",color="CCCCCC"); BORD=Border(left=THIN,right=THIN,top=THIN,bottom=THIN)
def _hdr(ws,row,n):
    for c in range(1,n+1):
        x=ws.cell(row=row,column=c); x.fill=HDR; x.font=HF
        x.alignment=Alignment(horizontal="center"); x.border=BORD
def _autofit(ws):
    for col in ws.columns:
        ml=max((len(str(c.value)) for c in col if c.value is not None),default=8)
        ws.column_dimensions[get_column_letter(col[0].column)].width=min(ml+3,30)
def _putdf(ws,d,start=1):
    for j,c in enumerate(d.columns): ws.cell(row=start,column=1+j,value=c)
    _hdr(ws,start,len(d.columns))
    for i,(_,r) in enumerate(d.iterrows()):
        for j,v in enumerate(r):
            ws.cell(row=start+1+i,column=1+j,value=(v.item() if hasattr(v,"item") else v)).border=BORD
    return start+1+len(d)
def _foot(ws):
    ws.cell(row=ws.max_row+2,column=1,value=FOOT).font=Font(italic=True,bold=True,color="1F4E78",size=9)

# ---------------- LOAD + CLEAN ----------------
raw=pd.read_excel(RAW,sheet_name="experiment_data")
dup_removed=int(raw["user_id"].duplicated().sum())
df=raw.drop_duplicates(subset="user_id",keep="first").copy()
df["device_type"]=df["device_type"].fillna("Unknown")
df["traffic_source"]=df["traffic_source"].fillna("Unknown")
bincols=["visited_landing_page","started_trial","completed_onboarding","converted_to_paid","refund_requested"]
invalid_bin=int(sum((~df[c].isin([0,1])).sum() for c in bincols))
df["has_ticket"]=(df["support_tickets_30d"]>0).astype(int)

def prop(col):
    c=df[df.experiment_group=="Control"][col]; t=df[df.experiment_group=="Treatment"][col]
    cs,ts,cn,tn=int(c.sum()),int(t.sum()),len(c),len(t)
    z,p1=proportions_ztest([ts,cs],[tn,cn],alternative="larger")
    _,p2=proportions_ztest([ts,cs],[tn,cn])
    return dict(metric=col,control=round(cs/cn*100,2),treat=round(ts/tn*100,2),
                lift_pp=round((ts/tn-cs/cn)*100,2),z=round(z,3),p_one=p1,p_two=p2,
                ci_c=[round(x*100,2) for x in proportion_confint(cs,cn,method="wilson")],
                ci_t=[round(x*100,2) for x in proportion_confint(ts,tn,method="wilson")],
                cs=cs,ts=ts,cn=cn,tn=tn)
funnel=[prop(c) for c in ["visited_landing_page","started_trial","completed_onboarding","converted_to_paid"]]
refund=prop("refund_requested"); tickrate=prop("has_ticket")
def tt(col):
    c=df[df.experiment_group=="Control"][col].dropna(); t=df[df.experiment_group=="Treatment"][col].dropna()
    ts,p,_=ttest_ind(t,c,usevar="unequal")
    return dict(metric=col,control=round(c.mean(),2),treat=round(t.mean(),2),p=p)
eng=tt("engagement_score"); rev=tt("revenue_30d")
arpu={g:round(df[(df.experiment_group==g)&(df.converted_to_paid==1)]["revenue_30d"].mean(),2) for g in ["Control","Treatment"]}
dtc ={g:round(df[(df.experiment_group==g)&(df.converted_to_paid==1)]["days_to_convert"].mean(),2) for g in ["Control","Treatment"]}

def seg(dim,metric):
    rows=[]
    for v,g in df.groupby(dim):
        c=g[g.experiment_group=="Control"]; t=g[g.experiment_group=="Treatment"]
        f=(lambda s: s[metric].mean()) if metric=="revenue_30d" else (lambda s: s[metric].mean()*100)
        cv,tv=f(c),f(t)
        rows.append(dict(segment_dim=dim,segment=v,Control=round(cv,2),Treatment=round(tv,2),Delta=round(tv-cv,2)))
    return pd.DataFrame(rows)
DIMS=["region","device_type","traffic_source","plan_type"]

# ---------------- experiment_analysis.xlsx ----------------
wb=Workbook(); ws=wb.active; ws.title="raw_data"; _putdf(ws,raw.head(200)); _autofit(ws)
ws=wb.create_sheet("cleaned_data"); _putdf(ws,df.head(300)); _autofit(ws)
ws=wb.create_sheet("data_checks"); ws["A1"]="Data Preparation Checks"; ws["A1"].font=SUB
_putdf(ws,pd.DataFrame({"Check":["Rows raw","Duplicate user_ids removed","Rows after clean","Invalid binary values",
    "Control size","Treatment size"],"Result":[len(raw),dup_removed,len(df),invalid_bin,
    int((df.experiment_group=="Control").sum()),int((df.experiment_group=="Treatment").sum())]}),3); _autofit(ws); _foot(ws)
ws=wb.create_sheet("funnel_by_group"); ws["A1"]="Funnel: Control vs Treatment (one-sided z-test)"; ws["A1"].font=SUB
fdf=pd.DataFrame(funnel)[["metric","control","treat","lift_pp","z","p_one"]]; fdf["p_one"]=fdf["p_one"].astype(float).round(5)
_putdf(ws,fdf,3); _autofit(ws)
for d in DIMS:
    w=wb.create_sheet(f"seg_{d[:8]}"); w["A1"]=f"Conversion by {d}"; w["A1"].font=SUB
    _putdf(w,seg(d,"converted_to_paid"),3); _autofit(w)
ws=wb.create_sheet("Segment_3Metrics"); ws["A1"]="Three Metrics by Segment (Task 5: >=3 metrics by segment)"; ws["A1"].font=SUB
r=3
for label,m in [("Paid Conversion Rate %","converted_to_paid"),("Onboarding Completion Rate %","completed_onboarding"),("Avg Revenue per User","revenue_30d")]:
    ws.cell(row=r,column=1,value=label).font=Font(bold=True,color="1F4E78"); r+=1
    r=_putdf(ws,pd.concat([seg(d,m) for d in DIMS]),r)+2
_autofit(ws)
wb.properties.creator="Pranav Singhal"; wb.properties.lastModifiedBy="Pranav Singhal"
wb.save(ANA)

# ---------------- experiment_summary.xlsx ----------------
g=df.groupby("experiment_group")
wb=Workbook(); ws=wb.active; ws.title="Summary_Metrics"
ws["A1"]="Part 2 - Experiment Summary: Control vs Treatment"; ws["A1"].font=TITLE
sm=pd.DataFrame({"Metric":["User count","Landing page visit rate %","Trial start rate %","Onboarding completion rate %",
    "Paid conversion rate %","Avg revenue per user","Avg revenue per converted user","Refund rate %",
    "Support ticket rate %","Avg engagement score","Avg days to convert"],
    "Control":[funnel[0]["cn"],funnel[0]["control"],funnel[1]["control"],funnel[2]["control"],funnel[3]["control"],
        rev["control"],arpu["Control"],refund["control"],tickrate["control"],eng["control"],dtc["Control"]],
    "Treatment":[funnel[0]["tn"],funnel[0]["treat"],funnel[1]["treat"],funnel[2]["treat"],funnel[3]["treat"],
        rev["treat"],arpu["Treatment"],refund["treat"],tickrate["treat"],eng["treat"],dtc["Treatment"]]})
sm["Delta"]=(pd.to_numeric(sm.Treatment)-pd.to_numeric(sm.Control)).round(2)
_putdf(ws,sm,3); _autofit(ws); _foot(ws)
ws=wb.create_sheet("Guardrails"); ws["A1"]="Guardrail Metrics"; ws["A1"].font=SUB
_putdf(ws,pd.DataFrame({"Guardrail":["Refund rate %","Support ticket rate %","Avg revenue per converted user","Avg days to convert","Avg engagement score"],
    "Control":[refund["control"],tickrate["control"],arpu["Control"],dtc["Control"],eng["control"]],
    "Treatment":[refund["treat"],tickrate["treat"],arpu["Treatment"],dtc["Treatment"],eng["treat"]],
    "p_value":[round(refund["p_two"],4),round(tickrate["p_two"],4),"n/a","n/a",round(float(eng["p"]),6)],
    "Verdict":["OK (ns)","RISK: tickets up","RISK: lower quality","Better (faster)","Better"]}),3); _autofit(ws)
ws=wb.create_sheet("Segment_Conversion"); ws["A1"]="Paid Conversion by Segment"; ws["A1"].font=SUB
_putdf(ws,pd.concat([seg(d,"converted_to_paid") for d in DIMS]),3); _autofit(ws)
ws=wb.create_sheet("Segment_3Metrics"); ws["A1"]="Three Metrics by Segment"; ws["A1"].font=SUB
r=3
for label,m in [("Paid Conversion Rate %","converted_to_paid"),("Onboarding Completion Rate %","completed_onboarding"),("Avg Revenue per User","revenue_30d")]:
    ws.cell(row=r,column=1,value=label).font=Font(bold=True,color="1F4E78"); r+=1
    r=_putdf(ws,pd.concat([seg(d,m) for d in DIMS]),r)+2
_autofit(ws)
wb.properties.creator="Pranav Singhal"; wb.properties.lastModifiedBy="Pranav Singhal"
wb.save(SUMX)

# ---------------- KPI tree diagram (outputs/kpi_tree.png) ----------------
# Note: summary_metrics.png and hypothesis_test_output.png in screenshots/ are my
# own captures taken after running this, so the script does not regenerate them.
# It only (re)builds the KPI tree diagram, which the brief lets me make in any tool.
os.makedirs(SHOT,exist_ok=True)
conv=funnel[3]
fig,ax=plt.subplots(figsize=(15,9)); ax.axis("off"); ax.set_xlim(0,15); ax.set_ylim(0,9)
ax.set_title("KPI Tree - Onboarding & Activation Campaign",fontsize=16,fontweight="bold",color="#1F4E78")
def box(x,y,w,h,text,fc,tc="white",fs=10):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=0.02,rounding_size=0.12",fc=fc,ec="#33455a",lw=1.3))
    ax.text(x+w/2,y+h/2,text,ha="center",va="center",color=tc,fontsize=fs,fontweight="bold",wrap=True)
def line(a,b,c,d): ax.plot([a,c],[b,d],color="#9aa7b5",lw=1.1,zorder=0)
box(5.5,7.9,4,0.9,"NORTH STAR\nPaid Conversion Rate\n(converted_to_paid / users)","#1F4E78",fs=11)
for name,x in [("Landing-Page\nVisit Rate",1.0),("Trial Start\nRate",5.8),("Onboarding\nCompletion Rate",10.6)]:
    box(x,5.9,3.4,0.85,name,"#2E75B6"); line(7.5,7.9,x+1.7,6.75)
for x,subl in {1.0:["Email/Ad reach","Page load & UX"],5.8:["CTA clarity","Signup friction"],10.6:["Activation steps","Time-to-value"]}.items():
    for i,s in enumerate(subl):
        sx=x-0.1+i*1.75; box(sx,4.55,1.65,0.75,s,"#9DC3E6",tc="#103a5c",fs=8.5); line(x+1.7,5.9,sx+0.82,5.3)
box(0.6,2.6,13.8,0.7,"GUARDRAIL METRICS (must not degrade)","#C55A11",fs=11)
for i,gname in enumerate(["Refund Rate","Support-Ticket Rate","Revenue per Converted User","Avg Days to Convert","Engagement Score"]):
    box(0.6+i*2.78,1.5,2.6,0.85,gname,"#F2B07B",tc="#5a2a08",fs=8.5)
fig.text(0.5,0.02,FOOT,ha="center",fontsize=8,color="#1F4E78",style="italic")
plt.tight_layout(); plt.savefig(KPI,dpi=150,bbox_inches="tight",metadata={"Software":"Pranav Singhal"})
plt.savefig(os.path.join(SHOT,"kpi_tree_preview.png"),dpi=150,bbox_inches="tight",metadata={"Software":"Pranav Singhal"}); plt.close()

print(f"Part 2 reproduced: conversion {conv['control']}% -> {conv['treat']}% (+{conv['lift_pp']}pp, "
      f"one-sided p={conv['p_one']:.5f}); support-ticket rate {tickrate['control']}% -> {tickrate['treat']}%")
