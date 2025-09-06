# import mysql.connector
# from mysql.connector import Error
# import streamlit as st

# # Function to create a connection to the MySQL database
# def create_connection(host_name, user_name, user_password, db_name):
#     try:
#         connection = mysql.connector.connect(
#             host=host_name,
#             user=user_name,
#             passwd=user_password,
#             database=db_name
#         )
#         if connection.is_connected():
#             st.success("Connection to MySQL DB successful")
#             return connection
#     except Error as e:
#         st.error(f"Error while connecting to MySQL: {e}")
#         return None

# # Function to fetch data from the database
# def fetch_data(query, connection):
#     try:
#         cursor = connection.cursor(dictionary=True)
#         cursor.execute(query)
#         result = cursor.fetchall()
#         return result
#     except Error as e:
#         st.error(f"Error while fetching data: {e}")
#         return None

# # Main script
# def main():
#     # Streamlit app title
#     st.title("Bus Routes Viewer")

#     # Database connection details
#     host_name = st.text_input("Host Name", value="127.0.0.1")
#     user_name = st.text_input("User Name", value="root")
#     user_password = st.text_input("Password", type="password", value="Abcd1234")
#     db_name = st.text_input("Database Name", value="redbus")

#     # Connect button
#     if st.button("Connect to Database"):
#         connection = create_connection(host_name, user_name, user_password, db_name)

#         if connection:
#             try:
#                 # Query to fetch data
#                 query = "SELECT * FROM bus_routes"  

#                 # Fetch the data
#                 data = fetch_data(query, connection)

#                 # Display the fetched data
#                 if data:
#                     st.subheader("Fetched Data")
#                     st.dataframe(data)  # Display data in a table format
#                 else:
#                     st.warning("No data found or the table is empty.")
#             finally:
#                 # Close the database connection
#                 connection.close()
#                 st.info("Database connection closed.")

# if __name__ == "__main__":
#     main()


import streamlit as st
import pandas as pd
import numpy as np

df=pd.DataFrame({
    "a":[1,2,3],    
    "b":[4,5,6],            
    "c":[7,8,9]
})

st.write (df)

# dataframe = np.random.randn(10, 20)
# st.dataframe(dataframe)

# dataframe = pd.DataFrame(
#     np.random.randn(10, 20),
#     columns=('col %d' % i for i in range(20)))

# st.dataframe(dataframe.style.highlight_max(axis=0))

# dataframe = pd.DataFrame(
#     np.random.randn(10, 20),
#     columns=('col %d' % i for i in range(20)))
# st.table(dataframe)



chart_data = pd.DataFrame(
     np.random.randn(20, 3),
     columns=['a', 'b', 'c'])

st.line_chart(chart_data)

x = st.slider('x')  # 👈 this is a widget
st.write(x, 'squared is', x * x)

st.text_input("Your name", key="name")

# You can access the value at any point with:
st.session_state.name

if st.checkbox('Show dataframe'):
    chart_data = pd.DataFrame(
       np.random.randn(20, 3),
       columns=['a', 'b', 'c'])

    chart_data

df = pd.DataFrame({
    'first column': [1, 2, 3, 4],
    'second column': [10, 20, 30, 40]
    })

option = st.selectbox(
    'Which number do you like best?',
     df['first column'])

'You selected: ', option

# Add a selectbox to the sidebar:
add_selectbox = st.sidebar.selectbox(
    'How would you like to be contacted?',
    ('Email', 'Home phone', 'Mobile phone')
)

# Add a slider to the sidebar:
add_slider = st.sidebar.slider(
    'Select a range of values',
    0.0, 100.0, (25.0, 75.0)
)

left_column, right_column = st.columns(2)
# You can use a column just like st.sidebar:
left_column.button('Press me!')

# Or even better, call Streamlit functions inside a "with" block:
with right_column:
    chosen = st.radio(
        'Sorting hat',
        ("Gryffindor", "Ravenclaw", "Hufflepuff", "Slytherin"))
    st.write(f"You are in {chosen} house!")

# import time

# 'Starting a long computation...'

# # Add a placeholder
# latest_iteration = st.empty()
# bar = st.progress(0)

# for i in range(100):
#   # Update the progress bar with each iteration.
#   latest_iteration.text(f'Iteration {i+1}')
#   bar.progress(i + 1)
#   time.sleep(0.1)

# '...and now we\'re done!'