import math
import streamlit as st

st.set_page_config(page_title="Gaya Lorentz & Induksi", page_icon="🧲")
st.title("Dari Arus Menjadi Gaya, dari Gerak Menjadi Listrik")
st.caption("Infografis interaktif Fisika kelas XII: coba, amati, lalu jelaskan.")


def svg(isi):
    st.image(
        '<svg xmlns="http://www.w3.org/2000/svg" width="420" height="200" viewBox="0 0 420 200" '
        'font-family="sans-serif" font-size="15"><rect width="420" height="200" rx="12" fill="#f3f7fb"/>'
        + isi + "</svg>"
    )


def panah(x1, y1, x2, y2, warna):
    a = math.atan2(y2 - y1, x2 - x1)
    kepala = " ".join(
        f"{x2 - 14 * math.cos(a + d):.0f},{y2 - 14 * math.sin(a + d):.0f}" for d in (0.5, -0.5)
    )
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{warna}" stroke-width="5"/>'
            f'<polygon points="{x2},{y2} {kepala}" fill="{warna}"/>')


motor, induksi, generator, cek = st.tabs(
    ["⚙️ Motor", "🧲 Induksi", "💡 Generator", "✅ Cek pemahaman"]
)

with motor:
    st.subheader("Kawat berarus dalam medan magnet mengalami gaya")
    kiri, kanan = st.columns(2)
    arah_i = kiri.radio("Arah arus (I)", ["atas", "bawah"], horizontal=True)
    arah_b = kanan.radio("Arah medan (B)", ["kanan", "kiri"], horizontal=True)
    B = st.slider("B (tesla)", 0.0, 1.0, 0.4, 0.1)
    I = st.slider("I (ampere)", 0.0, 5.0, 3.0, 0.5)
    L = st.slider("L (meter)", 0.1, 1.0, 0.2, 0.1)
    sudut = st.slider("θ, sudut arus terhadap medan (derajat)", 0, 90, 90, 15)
    F = B * I * L * math.sin(math.radians(sudut))
    masuk = (arah_i == "atas") == (arah_b == "kanan")
    simbol = "0" if F == 0 else ("⊗" if masuk else "⊙")
    y1, y2 = (185, 20) if arah_i == "atas" else (20, 185)
    x1, x2 = (60, 360) if arah_b == "kanan" else (360, 60)
    svg(panah(x1, 55, x2, 55, "#1d4ed8") + panah(x1, 145, x2, 145, "#1d4ed8")
        + panah(210, y1, 210, y2, "#c2410c")
        + '<circle cx="210" cy="100" r="20" fill="white" stroke="#047857" stroke-width="4"/>'
        + f'<text x="210" y="109" text-anchor="middle" font-size="26" fill="#047857">{simbol}</text>'
        + '<text x="12" y="24" fill="#c2410c">Arus I</text>'
        + '<text x="340" y="24" fill="#1d4ed8">Medan B</text>')
    hasil = "nol" if F == 0 else ("masuk bidang (⊗)" if masuk else "keluar bidang (⊙)")
    st.metric("Besar gaya, F = B I L sin θ", f"{F:.2f} N")
    st.write(f"Arah gaya: **{hasil}**")
    st.caption("Diagram menggambarkan arus tegak lurus medan. θ hanya mengubah besar gaya.")
    with st.expander("Kaidah tangan kanan"):
        st.write("Arahkan jari sesuai arus, tekuk ke arah medan. Ibu jari menunjukkan arah gaya.")
    with st.expander("Mengapa motor berputar?"):
        st.write("Dua sisi kumparan dialiri arus berlawanan arah sehingga gayanya berlawanan dan "
                 "memutar kumparan. Pada motor DC, komutator membalik arus tiap setengah putaran.")

with induksi:
    st.subheader("GGL induksi muncul saat fluks magnetik berubah")
    gerak = st.radio("Gerakan magnet", ["Mendekat", "Diam", "Menjauh"], index=1, horizontal=True)
    x, sudut_j, pesan = {
        "Mendekat": (90, 45, "Fluks bertambah: jarum menyimpang ke satu arah."),
        "Diam": (90, 0, "Fluks tetap: tidak ada GGL induksi."),
        "Menjauh": (30, -45, "Fluks berkurang: jarum menyimpang ke arah sebaliknya."),
    }[gerak]
    lilitan = "".join(
        f'<ellipse cx="{c}" cy="90" rx="10" ry="40" fill="none" stroke="#14213d" stroke-width="3"/>'
        for c in (230, 248, 266)
    )
    gerakan = {"Mendekat": panah(x, 35, x + 80, 35, "#047857"),
               "Menjauh": panah(x + 80, 35, x, 35, "#047857"), "Diam": ""}[gerak]
    jx = 350 + 32 * math.sin(math.radians(sudut_j))
    jy = 155 - 32 * math.cos(math.radians(sudut_j))
    svg(f'<rect x="{x}" y="70" width="40" height="40" fill="#1d4ed8"/>'
        f'<rect x="{x + 40}" y="70" width="40" height="40" fill="#c2410c"/>'
        f'<text x="{x + 20}" y="96" text-anchor="middle" fill="white">S</text>'
        f'<text x="{x + 60}" y="96" text-anchor="middle" fill="white">U</text>'
        + gerakan + lilitan
        + '<circle cx="350" cy="155" r="38" fill="white" stroke="#14213d" stroke-width="3"/>'
        + f'<line x1="350" y1="155" x2="{jx:.0f}" y2="{jy:.0f}" stroke="#047857" stroke-width="4"/>')
    st.info(pesan)
    st.latex(r"\varepsilon = -N\,\frac{\Delta\Phi}{\Delta t}")
    with st.expander("Arti tanda negatif (hukum Lenz)"):
        st.write("Arus induksi menimbulkan medan yang menentang perubahan fluks penyebabnya. "
                 "Makin cepat perubahan fluks dan makin banyak lilitan, makin besar GGL.")

with generator:
    st.subheader("Generator mengubah energi gerak menjadi listrik")
    tahap = [
        ("1. Energi gerak", "Masukan energi mekanik dari air, angin, atau kayuhan sepeda."),
        ("2. Kumparan berputar", "Terjadi gerak relatif antara kumparan dan magnet."),
        ("3. Fluks berubah", "Perubahan fluks menimbulkan GGL induksi."),
        ("4. Energi listrik", "Pada rangkaian tertutup, arus mengalir. Energi diubah, bukan diciptakan."),
    ]
    for kolom, (judul, isi) in zip(st.columns(4), tahap):
        with kolom.container(border=True):
            st.markdown(f"**{judul}**")
            st.write(isi)


def soal(tanya, opsi, benar, alasan):
    jawab = st.radio(tanya, opsi, index=None)
    if jawab == benar:
        st.success("Tepat. " + alasan)
    elif jawab:
        st.error("Belum tepat. " + alasan)
    return jawab == benar


with cek:
    st.subheader("Cek klaim")
    soal("“Magnet diam di dekat kumparan selalu menghasilkan arus.”", ["Benar", "Keliru"],
         "Keliru", "Perlu perubahan fluks dan rangkaian tertutup.")
    soal("“Generator menciptakan energi dari magnet.”", ["Benar", "Keliru"],
         "Keliru", "Generator mengubah energi mekanik menjadi energi listrik.")
    st.subheader("Uji pemahaman")
    skor = sum([
        soal("Jika arus dan medan dibalik bersamaan, arah gaya…", ["berbalik", "tetap", "nol"],
             "tetap", "Dua pembalikan saling meniadakan."),
        soal("Gaya pada kawat yang sejajar medan magnet…", ["maksimum", "setengah maksimum", "nol"],
             "nol", "sin 0° = 0."),
        soal("Cara memperbesar GGL induksi…",
             ["magnet digerakkan lebih cepat", "magnet ditahan diam", "lilitan dikurangi"],
             "magnet digerakkan lebih cepat", "GGL sebanding dengan laju perubahan fluks."),
    ])
    st.metric("Skor", f"{skor} / 3")
