import streamlit as st

st.set_page_config(page_title="Kev Services", page_icon="👑")

st.title("👑 KEV SERVICES")
st.subheader("VOS ABONNEMENTS DISPONIBLES")
st.write("Snap : Kev dalton53 | Numéro : +226 53434927")

st.markdown("---")

st.header("👻 SNAP+ - Kev dalton53")
st.write("iPhone 1 AN : 6.500 FCFA")
st.write("Android 1 AN : 6.500 FCFA")

st.header("🎬 NETFLIX / MOIS")
st.write("1 Appareil (Mobile) : 3.500 FCFA")
st.write("2 Appareils (Mobile + TV) : 5.000 FCFA")
st.write("3 Appareils : 7.000 FCFA")
st.write("4 Appareils : 9.000 FCFA")

st.header("🎵 SPOTIFY")
st.write("2 MOIS : 5.000 FCFA")
st.write("3 MOIS : 7.000 FCFA")

st.header("🎵 APPLE MUSIC")
st.write("1 MOIS : 5.000 FCFA")

st.header("✂️ CAPCUT")
st.write("1 MOIS : 4.500 FCFA")
st.write("1 AN : 19.000 FCFA")

st.header("☁️ iCLOUD+ / MOIS")
st.write("50 Go : 3.000 FCFA")
st.write("200 Go : 4.000 FCFA")
st.write("2 To : 9.000 FCFA")

st.header("🎵 BOOSTAGE TIKTOK")
st.write("À partir de : 3.500 FCFA")

st.header("✈️ ACTIVATION TELEGRAM")
st.write("3.000 FCFA")

st.markdown("---")
st.header("🛒 Commander")

choix = st.selectbox("Tu veux quoi ?", ["SNAP+ 1 AN - 6.500 FCFA", "NETFLIX 1 Appareil - 3.500 FCFA", "NETFLIX 2 Appareils - 5.000 FCFA", "NETFLIX 3 Appareils - 7.000 FCFA", "NETFLIX 4 Appareils - 9.000 FCFA", "SPOTIFY 2 MOIS - 5.000 FCFA", "SPOTIFY 3 MOIS - 7.000 FCFA", "APPLE MUSIC 1 MOIS - 5.000 FCFA", "CAPCUT 1 MOIS - 4.500 FCFA", "CAPCUT 1 AN - 19.000 FCFA", "iCLOUD+ 50 Go - 3.000 FCFA", "iCLOUD+ 200 Go - 4.000 FCFA", "iCLOUD+ 2 To - 9.000 FCFA", "BOOSTAGE TIKTOK - 3.500 FCFA", "ACTIVATION TELEGRAM - 3.000 FCFA"])

nom = st.text_input("Ton nom / ton Snap :")

if st.button("Commander sur WhatsApp"):
    if nom:
        st.success(f"Merci {nom} ! Tu as choisi : {choix}. Écris-nous sur WhatsApp au +226 53434927 pour payer.")
    else:
        st.warning("Écris d'abord ton nom / ton Snap.")

st.write("🔒 ACCÈS À TOUTES VOS APPLICATIONS PAYANTES")
