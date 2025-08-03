import streamlit as st

st.title("📝 Blogging Page")

with st.form("blog_form"):
    title = st.text_input("Enter the blog title:")
    content = st.text_area("Write your blog content here:", height=200)
    submitted = st.form_submit_button("Submit")

if submitted:
    st.markdown("---")
    st.subheader(f"📌 {title}")
    st.write(content)
    
    st.markdown("---")
    st.subheader("💬 Comment Section")
    
    comment = st.text_input("Leave a comment")
    if st.button("Post Comment"):
        st.write("🗨",comment)