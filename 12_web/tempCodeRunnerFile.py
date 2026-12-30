er("3. 차트")

chart_df = df.set_index("이름")

st.bar_chart(chart_df)
st.line_chart(chart_df)

st.divide