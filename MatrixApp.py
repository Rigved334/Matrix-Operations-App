# Matrix Multiplication
import numpy as np
import pandas as pd
import streamlit as st

# Menu
menu = st.sidebar.selectbox(
    "Select Action",
    [
        "Add",
        "Subtract",
        "Multiply",
        "Determinant",
        "Transpose",
        "Adjoint",
        "Inverse"
    ]
)

# Addition
if menu == "Add":
    col_A, col_B = st.columns(2)   
# rows and columns input
    with col_A:
        row1 = st.number_input("enter number of rows of matrix A: ", min_value=1)
        column1 = st.number_input("enter number of columns of matrix A: ", min_value=1)

    with col_B:
        row2 = st.number_input("enter number of rows of matrix B: ", min_value=1)
        column2 = st.number_input("enter number of columns of matrix B: ", min_value=1)

# constraints
    if row1 != row2 or column1 != column2:
        st.error("Matrices must have the same dimensions for this operation.")
    else:
        edit_col_1, edit_col_2 = st.columns(2)
    
# Element input
        with edit_col_1:
            st.write("\nenter the elements of matrix A")
            empty_matrix_A = pd.DataFrame(np.zeros((row1, column1)))
            matrix_A_input = st.data_editor(empty_matrix_A, key="matrix_a")

        with edit_col_2:
            st.write("\nenter the elements of matrix B")
            empty_matrix_B = pd.DataFrame(np.zeros((row2, column2)))
            matrix_B_input = st.data_editor(empty_matrix_B, key="matrix_b")

        if st.button("Add"):
            A = matrix_A_input.values.tolist()
            B = matrix_B_input.values.tolist()

            C = []

            for i in range(row1):
                row = []
                for j in range(column1):
                    sum = A[i][j] + B[i][j]
                    row.append(sum)
                C.append(row)

            st.success("Result: ")
            st.dataframe(C)

# Subtraction
elif menu == "Subtract":
    col_A, col_B = st.columns(2)
# rows and columns input
    with col_A:
        row1 = st.number_input("enter number of rows of matrix A: ", min_value=1)
        column1 = st.number_input("enter number of columns of matrix A: ", min_value=1)

    with col_B:
        row2 = st.number_input("enter number of rows of matrix B: ", min_value=1)
        column2 = st.number_input("enter number of columns of matrix B: ", min_value=1)

# constraints
    if row1 != row2 or column1 != column2:
        st.error("Matrices must have the same dimensions for this operation.")
    else:
        edit_col_1, edit_col_2 = st.columns(2)
    
# Element input
        with edit_col_1:
            st.write("\nenter the elements of matrix A")
            empty_matrix_A = pd.DataFrame(np.zeros((row1, column1)))
            matrix_A_input = st.data_editor(empty_matrix_A, key="matrix_a")

        with edit_col_2:
            st.write("\nenter the elements of matrix B")
            empty_matrix_B = pd.DataFrame(np.zeros((row2, column2)))
            matrix_B_input = st.data_editor(empty_matrix_B, key="matrix_b")

        if st.button("Subtract"):
            A = matrix_A_input.values.tolist()
            B = matrix_B_input.values.tolist()

            C = []

            for i in range(row1):
                row = []
                for j in range(column1):
                    sum = A[i][j] - B[i][j]
                    row.append(sum)
                C.append(row)

            st.success("Result: ")
            st.dataframe(C)

# Multiplication
elif menu == "Multiply":
    col_A, col_B = st.columns(2)
# rows and columns input
    with col_A:
        row1 = st.number_input("enter number of rows of matrix A: ", min_value=1)
        column1 = st.number_input("enter number of columns of matrix A: ", min_value=1)

    with col_B:
        row2 = st.number_input("enter number of rows of matrix B: ", min_value=1)
        column2 = st.number_input("enter number of columns of matrix B: ", min_value=1)

# constraints
    if column1 != row2:
        st.error("cannot perform operation")
    else:
        edit_col_1, edit_col_2 = st.columns(2)
    
# Element input
        with edit_col_1:
            st.write("\nenter the elements of matrix A")
            empty_matrix_A = pd.DataFrame(np.zeros((row1, column1)))
            matrix_A_input = st.data_editor(empty_matrix_A, key="matrix_a")

        with edit_col_2:
            st.write("\nenter the elements of matrix B")
            empty_matrix_B = pd.DataFrame(np.zeros((row2, column2)))
            matrix_B_input = st.data_editor(empty_matrix_B, key="matrix_b")

        if st.button("Multiply"):
            A = matrix_A_input.values.tolist()
            B = matrix_B_input.values.tolist()

            C = [[0 for _ in range(column2)] for _ in range(row1)]

            for i in range(row1):
                for j in range(column2):
                    for k in range(column1):
                        C[i][j] += A[i][k] * B[k][j]

            st.success("Result: ")
            st.dataframe(C)

# Determinant
elif menu == "Determinant":
    order = st.number_input("enter the order of matrix A: ", min_value=1)
    det = 0

    st.write("Enter elements of matrix A")
    empty_matrix = pd.DataFrame(np.zeros((order, order)))
    matrix_input = st.data_editor(empty_matrix)
    
    if st.button("Determinant"):
        A = matrix_input.values.tolist()
        if order == 1:
            st.success("Result: ")
            st.write(A[0][0])

        elif order == 2:
            determinant = A[0][0] * A[1][1] - A[0][1] * A[1][0]
            st.success("Result: ")
            st.write(determinant)

        else:
            for x in range(order):
                submatrix = []
                for i in range(1, order):
                    row = []
                    for j in range(order):
                        if j == x:
                            continue
                        row.append(A[i][j])
                    submatrix.append(row)

                subdet = submatrix[0][0] * submatrix[1][1] - submatrix[0][1] * submatrix[1][0]
                det += (1 if x%2 == 0 else -1) * A[0][x] * subdet
            st.success("Determinant")
            st.write(det)

# Transpose
elif menu == "Transpose":
    rows = st.number_input("enter number of rows of matrix A: ", min_value=1)
    columns = st.number_input("enter number of columns of matrix A: ", min_value=1)

    st.write("Enter elements of matrix A")
    empty_matrix = pd.DataFrame(np.zeros((rows, columns)))
    matrix_input = st.data_editor(empty_matrix)

    if st.button("Transpose"):
        A = matrix_input.values.tolist()
        transposed_A = []
        for i in range(columns):
            new = []
            for j in range(rows):
                new.append(A[j][i])
            transposed_A.append(new)

        st.success("Result: ")
        st.dataframe(transposed_A)

# Adjoint
elif menu == "Adjoint":
    order = st.number_input("enter the order of matrix A: ", min_value=1)

    st.write("Enter elements of matrix A")
    empty_matrix = pd.DataFrame(np.zeros((order, order)))
    matrix_input = st.data_editor(empty_matrix)
    C = [[0 for _ in range(order)] for _ in range(order)]
    
    if st.button("Adjoint"):
        A = matrix_input.values.tolist()
        if order == 1:
            st.success("Result: ")
            st.write(A[0][0])

        elif order == 2:
            C[0][0], C[1][1] = A[1][1], A[0][0]
            C[0][1] = -1 * A[0][1]
            C[1][0] = -1 * A[1][0]
            st.success("Result: ")
            st.dataframe(C)

        for i in range(order):
            for j in range(order):
                submatrix = []
                for m in range(order):
                    if m == i:
                        continue
                    row = []
                    for n in range(order):
                        if n == j:
                            continue
                        row.append(A[m][n])
                    submatrix.append(row)

                subdet = (submatrix[0][0] * submatrix[1][1]) - (submatrix[0][1] * submatrix[1][0])
                C[i][j] = ((-1) ** (i+j)) * subdet

        transposed_C = []
        for i in range(order):
            new = []
            for j in range(order):
                new.append(C[j][i])
            transposed_C.append(new)

        st.success("Result: ")
        st.dataframe(transposed_C)

# Inverse
elif menu == "Inverse":
    order = st.number_input("enter the order of matrix A: ", min_value=1)

    st.write("Enter elements of matrix A")
    empty_matrix = pd.DataFrame(np.zeros((order, order)))
    matrix_input = st.data_editor(empty_matrix)
    C = [[0 for _ in range(order)] for _ in range(order)]
    
    if st.button("Inverse"):
        A = matrix_input.values.tolist()
        det = 0
        for x in range(order):
            submatrix = []
            for i in range(1, order):
                row = []
                for j in range(order):
                    if j == x:
                        continue
                    row.append(A[i][j])
                submatrix.append(row)

            subdet = submatrix[0][0] * submatrix[1][1] - submatrix[0][1] * submatrix[1][0]
            det += (1 if x%2 == 0 else -1) * A[0][x] * subdet

        if det == 0:
            st.warning("determinant of matrix A is 0")
            st.write("inverse of matrix A is not defined")

        elif order == 1:
            st.success("Result: ")
            st.dataframe([[1/A[0][0]]])

        elif order == 2:
            C[0][0], C[1][1] = A[1][1], A[0][0]
            C[0][1] = -1 * A[0][1]
            C[1][0] = -1 * A[1][0]
            determinant = A[0][0] * A[1][1] - A[0][1] * A[1][0]

            inv = [[0] * order for _ in range(order)]
            for i in range(order):
                for j in range(order):
                    inv[i][j] = C[i][j] / determinant

            st.success("Result: ")
            st.dataframe(inv)

        else:
            for i in range(order):
                for j in range(order):
                    submatrix = []
                    for m in range(order):
                        if m == i:
                            continue
                        row = []
                        for n in range(order):
                            if n == j:
                                continue
                            row.append(A[m][n])
                        submatrix.append(row)

                    subdet = (submatrix[0][0] * submatrix[1][1]) - (submatrix[0][1] * submatrix[1][0])
                    C[i][j] = ((-1) ** (i+j)) * subdet

            transposed_C = []
            for i in range(order):
                new = []
                for j in range(order):
                    new.append(C[j][i])
                transposed_C.append(new)

            inv = [[0] * order for _ in range(order)]
            for i in range(order):
                for j in range(order):
                    inv[i][j] = transposed_C[i][j] / det

            st.success("Result: ")
            st.dataframe(inv)