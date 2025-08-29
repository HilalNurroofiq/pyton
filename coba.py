import streamlit as st

# Judul aplikasi
st.title("Aplikasi Multifungsi")

# Kalkulator Sederhana
st.header("Kalkulator Sederhana")
operand1 = st.number_input("Operand 1", value=0)
operand2 = st.number_input("Operand 2", value=0)
operator = st.selectbox("Pilih Operator", ["+", "-", "*", "/"])

if st.button("Hitung"):
    if operator == "+":
        result = operand1 + operand2
    elif operator == "-":
        result = operand1 - operand2
    elif operator == "*":
        result = operand1 * operand2
    elif operator == "/":
        result = operand1 / operand2 if operand2 != 0 else "Tidak bisa dibagi dengan nol"
    st.write("Hasil:", result)

# Konversi Suhu
st.header("Konversi Suhu")
suhu = st.number_input("Masukkan Suhu")
satuan = st.selectbox("Pilih Satuan", ["Celsius", "Reamur", "Fahrenheit"])

if st.button("Konversi"):
    if satuan == "Celsius":
        fahrenheit = (suhu * 9/5) + 32
        reamur = suhu * 4/5
        st.write(f"Fahrenheit: {fahrenheit}, Reamur: {reamur}")
    elif satuan == "Reamur":
        celsius = suhu * 5/4
        fahrenheit = (celsius * 9/5) + 32
        st.write(f"Celsius: {celsius}, Fahrenheit: {fahrenheit}")
    elif satuan == "Fahrenheit":
        celsius = (suhu - 32) * 5/9
        reamur = celsius * 4/5
        st.write(f"Celsius: {celsius}, Reamur: {reamur}")

# Baris Fibonacci
st.header("Baris Fibonacci")
n = st.number_input("Masukkan Nilai n", min_value=1, value=1)

if st.button("Hasilkan Fibonacci"):
    fib_sequence = [0, 1]
    for i in range(2, n):
        next_value = fib_sequence[-1] + fib_sequence[-2]
        fib_sequence.append(next_value)
    st.write("Deret Fibonacci:", fib_sequence[:n])