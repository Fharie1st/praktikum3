import streamlit as st
import pandas as pd

st.set_page_config(page_title="Sistem Penilaian Mahasiswa", layout="wide")

# STATE
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "data_nilai" not in st.session_state:
    st.session_state.data_nilai = []


# LOGIN
def login():
    col1, col2, col3 = st.columns([1,2,1])

    with col2:
        st.title("Sistem Penilaian Mahasiswa")
        st.subheader("Login")

        st.markdown("---")

        username = st.text_input("Username")
        password = st.text_input("Password", type="password")

        if st.button("Masuk", use_container_width=True):
            if username == "admin" and password == "123":
                st.session_state.logged_in = True
                st.rerun()
            else:
                st.error("Username atau password salah")

# RULE BASED
def hitung_grade(nilai):
    if nilai >= 85:
        return "A", "Sangat Baik"
    elif nilai >= 70:
        return "B", "Baik"
    elif nilai >= 60:
        return "C", "Cukup"
    elif nilai >= 50:
        return "D", "Kurang"
    else:
        return "E", "Gagal"


# DASHBOARD
def dashboard():
    st.title("Sistem Penilaian Mahasiswa")

    menu = st.sidebar.radio("Menu", ["Input Nilai", "Data Mahasiswa"])

    if st.sidebar.button("Logout"):
        st.session_state.logged_in = False
        st.rerun()

    # INPUT
    if menu == "Input Nilai":
        st.subheader("Form Input Nilai")

        nama = st.text_input("Nama Mahasiswa")
        nilai = st.number_input("Nilai", 0, 100)

        if st.button("Simpan Data", use_container_width=True):
            if nama == "":
                st.warning("Nama tidak boleh kosong")
            else:
                grade, ket = hitung_grade(nilai)

                st.session_state.data_nilai.append({
                    "Nama": nama,
                    "Nilai": nilai,
                    "Grade": grade,
                    "Keterangan": ket
                })

                st.success("Data berhasil disimpan")

    # DATA
    elif menu == "Data Mahasiswa":
        st.subheader("Data Mahasiswa")

        if len(st.session_state.data_nilai) == 0:
            st.info("Belum ada data")
        else:
            df = pd.DataFrame(st.session_state.data_nilai)

            # Tambahin ID
            df.insert(0, "ID", range(1, len(df)+1))

            # TABEL
            st.dataframe(df, use_container_width=True, height=400)

            st.markdown("---")

            # PILIH DATA
            st.subheader("Kelola Data")

            selected_index = st.selectbox(
                "Pilih Mahasiswa",
                range(len(df)),
                format_func=lambda x: f"{df.iloc[x]['Nama']} (Nilai: {df.iloc[x]['Nilai']})"
            )

            selected_data = df.iloc[selected_index]

            st.markdown("---")

            # EDIT
            st.markdown("Edit Nilai")

            new_nilai = st.number_input(
                "Nilai Baru",
                0, 100,
                value=int(selected_data["Nilai"]),
                key="edit"
            )

            if st.button("Update Data", use_container_width=True):
                grade, ket = hitung_grade(new_nilai)

                st.session_state.data_nilai[selected_index]["Nilai"] = new_nilai
                st.session_state.data_nilai[selected_index]["Grade"] = grade
                st.session_state.data_nilai[selected_index]["Keterangan"] = ket

                st.success("Data berhasil diupdate")
                st.rerun()

            st.markdown("---")

            # DELETE
            st.markdown("Hapus Data")

            if st.button("Hapus Data", use_container_width=True):
                st.session_state.data_nilai.pop(selected_index)
                st.warning("Data dihapus")
                st.rerun()


# MAIN
if not st.session_state.logged_in:
    login()
else:
    dashboard()