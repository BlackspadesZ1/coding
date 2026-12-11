import streamlit as st

st.title("wine quality ")
st.header("feature information about wine quality")
st.subheader("user information")
st.text("we are using streamit for mll model")

name=st.text_input("enter name")

st.write("name:",name)

st.info("The text to display as GitHub-flavored Markdown. Syntax information can be found at: https://github.github.com/gfm.See the body parameter of")

st.success("good prediction")
st.warning("bad prediction")
st.metric("average",350)
st.metric("sum",250)


st.number_input("enter age")
st.slider("hours")
st.selectbox("gender",["male","female"])
st.radio("gender",["male","female"])
st.text_area("write the text")

col1,col2,col =st.columns(3)

tab1,tab2,tab3=st.tabs(["tab1","tab2","tab3"])

with tab1:
    st.write("this is tab one")
with tab2:
    st.write("this is tab 2")
with tab3:
    st.write("this is tab 3")