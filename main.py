import streamlit as st
import pandas as pd
import numpy as np
import time

def main():
    st.set_page_config(page_title="Streamlit Component Showcase", page_icon="🚀", layout="wide")

    st.title("Streamlit Component Showcase 🚀")
    st.markdown("""
    This app demonstrates the major components available in Streamlit. 
    Use the tabs below to explore different categories.
    """)

    # Sidebar
    st.sidebar.title("Global Settings")
    st.sidebar.info("This is a sidebar. It's great for global controls.")
    user_name = st.sidebar.text_input("Enter your name", "Guest")
    st.sidebar.write(f"Hello, {user_name}!")

    # Tabs
    tabs = st.tabs([
        "📝 Text", 
        "📊 Data", 
        "🔘 Widgets", 
        "📈 Charts", 
        "🖼️ Media", 
        "🏗️ Layout", 
        "🚦 Status"
    ])

    # Tab 1: Text Elements
    with tabs[0]:
        st.header("Text Elements")
        st.title("st.title: This is a Title")
        st.header("st.header: This is a Header")
        st.subheader("st.subheader: This is a Subheader")
        st.markdown("---")
        st.markdown("### st.markdown")
        st.markdown("You can use **Markdown** with Streamlit. *Italic*, **Bold**, [links](https://streamlit.io), and even:")
        st.markdown("- Lists")
        st.markdown("- Of")
        st.markdown("- Items")
        
        st.subheader("Code & Latex")
        st.code("""
def hello_world():
    print("Hello, Streamlit!")
        """, language="python")
        st.latex(r'''
            a + ar + a r^2 + a r^3 + \cdots + a r^{n-1} =
            \sum_{k=0}^{n-1} ar^k =
            a \left(\frac{1-r^{n}}{1-r}\right)
        ''')

    # Tab 2: Data Elements
    with tabs[1]:
        st.header("Data Elements")
        
        # Create dummy data
        df = pd.DataFrame(
            np.random.randn(10, 5),
            columns=('col %d' % i for i in range(5))
        )

        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("st.dataframe")
            st.write("Interactive and searchable table.")
            st.dataframe(df)

        with col2:
            st.subheader("st.table")
            st.write("Static table.")
            st.table(df.head())

        st.markdown("---")
        st.subheader("Metrics & JSON")
        m_col1, m_col2, m_col3 = st.columns(3)
        m_col1.metric("Temperature", "70 °F", "1.2 °F")
        m_col2.metric("Wind", "9 mph", "-8%")
        m_col3.metric("Humidity", "86%", "4%")

        st.json({
            "project": "Streamlit Showcase",
            "version": "1.0",
            "features": ["Text", "Data", "Widgets", "Charts"]
        })

    # Tab 3: Input Widgets
    with tabs[2]:
        st.header("Input Widgets")
        
        w_col1, w_col2 = st.columns(2)
        
        with w_col1:
            st.button("st.button: Click Me")
            st.checkbox("st.checkbox: I agree")
            st.radio("st.radio: Pick one", ["Option A", "Option B", "Option C"])
            st.selectbox("st.selectbox: Select one", ["Apple", "Banana", "Cherry"])
            st.multiselect("st.multiselect: Select many", ["Red", "Green", "Blue", "Yellow"])
        
        with w_col2:
            st.slider("st.slider: Choose a range", 0, 100, (25, 75))
            st.select_slider("st.select_slider: Pick a size", options=["S", "M", "L", "XL"])
            st.text_input("st.text_input: Type something")
            st.number_input("st.number_input: Pick a number", 0, 10)
            st.text_area("st.text_area: Long text")
            st.date_input("st.date_input")
            st.time_input("st.time_input")
            st.color_picker("st.color_picker", "#00f900")

    # Tab 4: Charts
    with tabs[3]:
        st.header("Charts")
        chart_data = pd.DataFrame(
            np.random.randn(20, 3),
            columns=['a', 'b', 'c']
        )

        st.subheader("st.line_chart")
        st.line_chart(chart_data)

        st.subheader("st.area_chart")
        st.area_chart(chart_data)

        st.subheader("st.bar_chart")
        st.bar_chart(chart_data)

        st.subheader("st.map")
        map_data = pd.DataFrame(
            np.random.randn(100, 2) / [50, 50] + [37.76, -122.4],
            columns=['lat', 'lon']
        )
        st.map(map_data)

    # Tab 5: Media
    with tabs[4]:
        st.header("Media Elements")
        st.subheader("st.image")
        st.image("https://images.unsplash.com/photo-1518770660439-4636190af475?w=800", caption="Technology Placeholder")
        
        st.subheader("File Uploader")
        st.file_uploader("st.file_uploader: Choose a file")

    # Tab 6: Layout
    with tabs[5]:
        st.header("Layout & Containers")
        
        with st.expander("st.expander: Click to see more"):
            st.write("Here is some hidden content that is revealed only when expanded.")
            st.image("https://images.unsplash.com/photo-1574169208507-84376144848b?w=400")

        st.subheader("st.columns")
        l_col1, l_col2, l_col3 = st.columns(3)
        l_col1.write("Column 1")
        l_col2.write("Column 2")
        l_col3.write("Column 3")

        st.subheader("st.container")
        with st.container(border=True):
            st.write("This is inside a container with a border.")
            st.write("Containers are useful for grouping elements.")

    # Tab 7: Status
    with tabs[6]:
        st.header("Status & Progress")
        
        st.success("st.success: Task completed successfully!")
        st.info("st.info: This is an information message.")
        st.warning("st.warning: This is a warning message.")
        st.error("st.error: An error occurred.")

        if st.button("Run Process"):
            with st.spinner("Processing..."):
                my_bar = st.progress(0)
                for percent_complete in range(100):
                    time.sleep(0.01)
                    my_bar.progress(percent_complete + 1)
            st.success("Finished!")
            st.balloons()

if __name__ == "__main__":
    main()
