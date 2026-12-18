
import streamlit as st
import pandas as pd

st.title("CSV File Viewer")

# Sidebar
st.sidebar.header("Data Cleaning Operations")

selected_operations = st.sidebar.multiselect(
    "Choose cleaning operations:",
    [
        "Remove Duplicates",
        "Fill Missing Values",
        "Remove Empty Rows",
        "Convert Data Types"
    ]
)

# File uploader
uploaded_file = st.file_uploader(
    "Upload a CSV file",
    type=["csv"]
)

# Tabs
tab1, tab2 = st.tabs(["البيانات", "العمليات المختارة"])

with tab1:
    if uploaded_file is not None:
        try:
            df = pd.read_csv(uploaded_file)

            st.subheader("First 10 Rows")
            preview = df.head(10)
            st.dataframe(preview)

            rows, columns = df.shape

            st.write("Number of rows:", rows)
            st.write("Number of columns:", columns)

            # Download preview
            csv_data = preview.to_csv(index=False)

            st.download_button(
                label="Download Preview CSV",
                data=csv_data,
                file_name="preview.csv",
                mime="text/csv"
            )

        except pd.errors.EmptyDataError:
            st.error("The uploaded file is empty.")

        except pd.errors.ParserError:
            st.error("The file format is invalid.")

        except Exception as e:
            st.error(f"Something went wrong: {e}")

    else:
        st.info("Please upload a CSV file to get started.")

with tab2:
    st.subheader("Selected Operations")

    if selected_operations:
        for operation in selected_operations:
            st.write("✅", operation)
    else:
        st.info("No operations selected yet.")
