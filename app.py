import streamlit as st
import pandas as pd
import numpy as np
import time 


st.title("My streamlit app")
# st.write("This is sample data:")

# # df = pd.DataFrame({"Country": ["Turkey","India","Iran","Egypt"],
# #             "Population (Mil)":[90,1400,90,100]})

# # st.write(df)

# # st.table(df)

# x = np.linspace(0,6.28,20)
# y = np.cos(x)

# df2 = pd.DataFrame({"x":x, "y":y})

# # st.line_chart(df2,x="x",y="y")


# st.text_input("My name",key="name")

# st.write(st.session_state["name"].title())


# n = st.slider("number of deliveries")
# is_blue = st.checkbox("blue?")
# color = (0,0,255) if is_blue else (255,0,0)

# np.random.seed(10)


# if st.checkbox("show map"):

#     df3 = pd.DataFrame(np.random.randn(n,2,)/[50,50]+[52.5, 13.4],
#     columns = ["lat","lon"])

#     st.map(df3, color = color)

# with st.sidebar:
#     options = st.selectbox("select number",[1,2,3,4,5])

#     multi_select = st.multiselect("multi select", [1,2,3,4,5])
#     st.write(multi_select)

#     slider = st.slider("range:",0,100,)



# left, right = st.columns(2)

# with left:
#     food = st.radio("food",["pizza","pasta","Burger","Donner"])


# with right:
#     st.write(food)




if "counter" not in st.session_state:
    st.session_state["counter"] = 0
    # st.session_state.counter

bar = st.progress(st.session_state["counter"])


if st.button("reset"):
    st.session_state["counter"] = 0
    bar.progress(0)

if st.button("++"):
    st.session_state["counter"] += 1
    bar.progress(st.session_state["counter"])

st.write(st.session_state["counter"])


text = """
# This is my dashboard!
## this is two hash -
### this is 3 hash

- this is a list
    - this is second level
- another line
- and another

"""

st.markdown(text)



