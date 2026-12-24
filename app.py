import streamlit as st
import pandas as pd

@st.cache_data
def load():
    o = pd.read_csv("C:/PROJECT/Zippto-Night-Owl/notebooks/orders_clean.csv.gz", parse_dates=["created_at"])
    assign = pd.read_csv("C:/PROJECT/Zippto-Night-Owl/notebooks/experiment_assignment.csv")
    o["group"] = o["customer_id"].map(assign.set_index("customer_id")["experiment_group"])
    o["band"] = pd.cut(o["created_at"].dt.hour, [-1, 3, 9, 15, 21, 23],
                       labels=["00-04", "04-10", "10-16", "16-22", "22-24"]).astype(str)
    o["week"] = (o["created_at"] - pd.Timestamp("2026-08-03")).dt.days // 7 + 1
    o["on_time"] = o["delivered_minutes"] <= o["promised_minutes"]

    # share Rs 2,300 across the orders of each store-night since launch
    night = (o["created_at"].dt.hour < 4) & (o["created_at"] >= "2026-09-28")
    size = o[night].groupby(["store_id", o["created_at"].dt.date])["order_id"].transform("size")
    o.loc[night, "margin"] -= 2300 / size
    return o

def summary(d):
    per_customer = d.groupby("customer_id").size()
    return {"Orders": len(d),
            "GMV": round(d["gmv"].sum()),
            "AOV": round(d["gmv"].mean(), 2),
            "Margin/order": round(d["margin"].mean(), 2),
            "Repeat %": round((per_customer >= 2).mean() * 100, 2),
            "On-time %": round(d["on_time"].mean() * 100, 2)}

def table(d, by):
    rows = [{by: key, **summary(g)} for key, g in d.groupby(by)]
    st.dataframe(pd.DataFrame(rows), hide_index=True)

o = load()
st.title("Zippto Night Owl")

# filters (empty means "all")
f = o
for col in ["city", "band", "week", "group"]:
    pick = st.sidebar.multiselect(col.title(), sorted(o[col].dropna().unique()))
    if pick:
        f = f[f[col].isin(pick)]

if f.empty:
    st.warning("No orders match these filters.")
    st.stop()

for box, (name, value) in zip(st.columns(6), summary(f).items()):
    box.metric(name, f"{value:,}")

st.subheader("Weekly orders")
st.line_chart(f.groupby("week").size())

# drill-down: city -> store -> orders
st.subheader("By city")
table(f, "city")
city = st.selectbox("City", sorted(f["city"].unique()))
in_city = f[f["city"] == city]
table(in_city, "store_id")
store = st.selectbox("Store", sorted(in_city["store_id"].unique()))
st.dataframe(in_city[in_city["store_id"] == store].head(500), hide_index=True)