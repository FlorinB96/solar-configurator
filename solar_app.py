import streamlit as st
import math
from fpdf import FPDF
import io

# Setările de pagină
st.set_page_config(
    page_title="Configurator Profesional Sisteme Fotovoltaice", 
    layout="wide", 
    initial_sidebar_state="expanded"
)

# 1. DATE TEHNICE PVGIS
O = {
    "Alba Iulia": 1220, "Arad": 1250, "Pitești": 1280, "Bacău": 1180, "Oradea": 1240, "Bistrița": 1140, 
    "Botoșani": 1160, "Brașov": 1190, "Brăila": 1330, "București": 1320, "Buzău": 1280, "Reșița": 1220, 
    "Călărași": 1340, "Cluj-Napoca": 1150, "Constanța": 1380, "Sfântu Gheorghe": 1180, "Târgoviște": 1270, 
    "Craiova": 1320, "Galați": 1310, "Giurgiu": 1330, "Târgu Jiu": 1260, "Miercurea Ciuc": 1150, 
    "Deva": 1210, "Slobozia": 1320, "Iași": 1180, "Buftea": 1290, "Baia Mare": 1120, "Drobeta-Turnu Severin": 1310, 
    "Târgu Mureș": 1170, "Piatra Neamț": 1160, "Slatina": 1300, "Ploiești": 1280, "Satu Mare": 1140, 
    "Zalău": 1130, "Sibiu": 1190, "Suceava": 1110, "Alexandria": 1330, "Timișoara": 1260, "Tulcea": 1360, 
    "Vaslui": 1190, "Râmnicu Vâlcea": 1250, "Focșani": 1280, "Aiud": 1240, "Blaj": 1240, "Sebeș": 1250, 
    "Câmpulung": 1260, "Curtea de Argeș": 1260, "Onești": 1180, "Moinești": 1170, "Beiuș": 1220, "Marghita": 1230, 
    "Salonta": 1250, "Făgăraș": 1190, "Săcele": 1180, "Codlea": 1180, "Oltenița": 1340, "Turda": 1160, 
    "Dej": 1150, "Câmpia Turzii": 1160, "Gherla": 1150, "Mangalia": 1390, "Medgidia": 1370, "Pașcani": 1170, 
    "Sighetu Marmației": 1110, "Roman": 1170, "Caracal": 1310, "Câmpina": 1270, "Carei": 1140, "Mediaș": 1180, 
    "Vatra Dornei": 1090, "Rădăuți": 1100, "Fălticeni": 1120, "Lugoj": 1260, "Bârlad": 1200, "Huși": 1180, 
    "Drăgășani": 1260, "Adjud": 1260, "Tecuci": 1300, "Dorohoi": 1150, "Lupeni": 1190, "Petroșani": 1180, 
    "Vulcan": 1180, "Hunedoara": 1210, "Orăștie": 1220, "Brad": 1200, "Motru": 1250, "Moreni": 1270, 
    "Târgu Secuiesc": 1170, "Gheorgheni": 1130, "Toplița": 1120, "Odorheiu Secuiesc": 1160, "Reghin": 1160, 
    "Târnăveni": 1170, "Luduş": 1170, "Turnu Măgurele": 1350, "Roșiorii de Vede": 1330, "Caransebeș": 1230, 
    "Urziceni": 1310, "Fetești": 1320
}

D = {"Sud": 1.0, "Sud-Est": 0.96, "Sud-Vest": 0.96, "Est": 0.85, "Vest": 0.85, "Nord": 0.55}
P = {f"~ {w} W": [w, 2.27, 1.13] for w in [380, 410, 430, 450, 550, 580, 600, 650, 670]}

# --- NOUA CLASA DE DESIGN PDF ---
class PDF_Ofertare(FPDF):
    def header(self):
        # Header colorat (Albastru solar)
        self.set_fill_color(0, 51, 102)
        self.rect(0, 0, 210, 35, 'F')
        self.set_text_color(255, 255, 255)
        self.set_font('Arial', 'B', 20)
        self.cell(0, 15, 'OFERTA TEHNICA SISTEM FOTOVOLTAIC', ln=True, align='C')
        self.set_font('Arial', 'I', 10)
        self.cell(0, -5, 'Generat prin Configurator Profesional Pro v12.7', ln=True, align='C')
        self.ln(25)

    def footer(self):
        self.set_y(-30)
        self.set_font('Arial', 'I', 8)
        self.set_text_color(128, 128, 128)
        self.line(10, self.get_y(), 200, self.get_y())
        self.ln(2)
        # Disclaimer-ul cerut
        disclaimer = "Nota tehnica: Datele prezentate au caracter informativ. Toate calculele sunt orientative si necesita validare printr-un proiect tehnic detaliat si vizita la amplasament."
        self.multi_cell(0, 5, disclaimer, align='C')

# FUNCȚIE GENERARE PDF ÎMBUNĂTĂȚITĂ
def generate_pdf(loc, kw_i, p_inv, nr_p, suprafata, cap_bat, investitie, amortizare, bom_list):
    pdf = PDF_Ofertare()
    pdf.add_page()
    
    # 1. Sumar Tehnic
    pdf.set_text_color(0, 51, 102)
    pdf.set_font("Arial", 'B', 14)
    pdf.cell(0, 10, f"SUMAR PROIECT: {loc}", ln=True)
    pdf.set_draw_color(0, 51, 102)
    pdf.line(10, pdf.get_y(), 60, pdf.get_y())
    pdf.ln(5)
    
    pdf.set_text_color(0, 0, 0)
    pdf.set_font("Arial", size=11)
    
    # Date pe doua coloane
    pdf.cell(95, 8, f"Putere Instalata: {kw_i:.2f} kWp", border=0)
    pdf.cell(95, 8, f"Sistem Invertor: {p_inv} kW", border=0, ln=True)
    pdf.cell(95, 8, f"Numar Panouri: {nr_p} buc", border=0)
    pdf.cell(95, 8, f"Suprafata necesara: {suprafata:.1f} m2", border=0, ln=True)
    
    if cap_bat > 0:
        pdf.cell(95, 8, f"Capacitate Stocare: {cap_bat} kWh", border=0, ln=True)
        
    pdf.ln(5)
    
    # 2. Sumar Economic (Caseta evidențiată)
    pdf.set_fill_color(240, 240, 240)
    pdf.rect(10, pdf.get_y(), 190, 15, 'F')
    pdf.set_font("Arial", 'B', 11)
    pdf.cell(95, 15, f"  INVESTITIE ESTIMATA: {int(investitie)} EUR", border=0)
    pdf.cell(95, 15, f"  AMORTIZARE: {amortizare:.1f} ANI", border=0, ln=True)
    
    pdf.ln(10)
    
    # 3. Tabel Materiale (BoM)
    pdf.set_text_color(0, 51, 102)
    pdf.set_font("Arial", 'B', 14)
    pdf.cell(0, 10, "EXTRAS DE MATERIALE (BoM)", ln=True)
    pdf.line(10, pdf.get_y(), 85, pdf.get_y())
    pdf.ln(5)
    
    # Header Tabel
    pdf.set_fill_color(0, 51, 102)
    pdf.set_text_color(255, 255, 255)
    pdf.set_font("Arial", 'B', 10)
    pdf.cell(60, 10, " Componenta", border=0, fill=True)
    pdf.cell(30, 10, " Cantitate", border=0, fill=True)
    pdf.cell(100, 10, " Detalii", border=0, fill=True, ln=True)
    
    # Randuri Tabel
    pdf.set_text_color(0, 0, 0)
    pdf.set_font("Arial", size=9)
    fill = False
    for item in bom_list:
        pdf.set_fill_color(245, 245, 245) if fill else pdf.set_fill_color(255, 255, 255)
        
        # Inlocuim diacriticele pentru a evita erorile in PDF
        mat = str(item['Material']).replace('ș','s').replace('ț','t').replace('ă','a').replace('â','a').replace('î','i').replace('Ț','T').replace('Ș','S')
        cant = str(item['Cantitate'])
        det = str(item['Detalii']).replace('ș','s').replace('ț','t').replace('ă','a').replace('â','a').replace('î','i')
        
        pdf.cell(60, 8, f" {mat}", border='B', fill=True)
        pdf.cell(30, 8, f" {cant}", border='B', fill=True)
        pdf.cell(100, 8, f" {det}", border='B', fill=True, ln=True)
        fill = not fill
    
    return pdf.output(dest='S').encode('latin-1')

# 2. SIDEBAR (LOGICA TA RAMANE ACEEASI)
with st.sidebar:
    st.header("⚙️ Parametri Proiect")
    loc = st.selectbox("Locație Proiect:", sorted(O.keys()))
    bran = st.radio("Tip Branșament:", ["Monofazat", "Trifazat"], index=1)
    tip_montaj = st.selectbox("Tip Suport Panouri:", ["Acoperiș Șarpantă", "Acoperiș Terasă", "Montaj pe Sol"])
    ori = st.selectbox("Orientare Azimut:", list(D.keys()))
    mod_p = st.selectbox("Echipament Panouri:", list(P.keys()), index=6) 
    
    st.divider()
    metoda = st.selectbox("Sursă Dimensionare:", ["Consum ANUAL (kWh)", "Suma facturii (RON)", "Consum lunar (kWh)", "Putere INSTALATĂ (kWp)"])
    
    W_p, L, A = P[mod_p]
    R_specific = O[loc] * D[ori]
    
    if metoda == "Putere INSTALATĂ (kWp)":
        manual_kwp = st.number_input("Introdu puterea (kWp):", min_value=0.1, value=10.0, step=0.5)
        KW_I = manual_kwp
        con_anual_input = (KW_I * R_specific) / 1.25
    else:
        if metoda == "Consum ANUAL (kWh)":
            con_anual_input = st.number_input("Consum anual (kWh):", min_value=1, value=5625)
        elif metoda == "Suma facturii (RON)":
            f_ron = st.number_input("Factură medie (RON):", min_value=1, value=350)
            con_anual_input = (f_ron / 1.6) * 12
        else:
            con_l_input = st.number_input("Consum lunar (kWh):", min_value=1, value=400)
            con_anual_input = con_l_input * 12
        
        KW_I = math.ceil(((con_anual_input / R_specific) * 1.25) * 1000 / W_p) * W_p / 1000

    NR_P = math.ceil(KW_I * 1000 / W_p)
    KW_I = (NR_P * W_p) / 1000
    suprafata = NR_P * (L * A)

    st.divider()
    mod_stocare = st.selectbox("Configurație Stocare:", ["Fără Baterii", "Stocare 1:1", "Autonomie 2h", "Autonomie 4h", "Autonomie 6h"])

# 3. LOGICĂ INVERTOR & BATERII (Neschimbată)
safe_system = True
if bran == "Monofazat":
    if KW_I > 6.0: safe_system = False
    p_inv_val = min(max(math.ceil(KW_I), 3), 6)
else:
    praguri_tri = [3, 4, 5, 6, 8, 10, 12, 15, 17, 20, 25, 30, 40, 50, 60, 80, 100, 125, 150, 200, 250, 300, 400, 500]
    p_inv_val = next((p for p in praguri_tri if p >= KW_I), math.ceil(KW_I / 50) * 50)

bat_on = False
capacitate_bat = 0
if mod_stocare == "Stocare 1:1":
    bat_on = True
    capacitate_bat = math.ceil(KW_I)
elif "Autonomie" in mod_stocare:
    bat_on = True
    ore = int(''.join(filter(str.isdigit, mod_stocare)))
    capacitate_bat = math.ceil(KW_I * ore)

# 4. AFIȘARE REZULTATE STREAMLIT
st.title("☀️ Configurator profesional sisteme fotovoltaice")
st.subheader(f"Analiză Tehnică și Economică - Locație: {loc}")

if not safe_system:
    st.error(f"⚠️ ATENȚIE: Puterea de {KW_I:.2f} kWp depășește limita standard pentru branșament Monofazat.")
else:
    m1, m2, m3, m4, m5 = st.columns(5)
    m1.metric("PUTERE INSTALATĂ", f"{KW_I:.2f} kWp")
    m2.metric("SISTEM INVERTOR", f"{p_inv_val} kW")
    m3.metric("NUMĂR PANOURI", f"{NR_P} buc")
    m4.metric("SUPRAFAȚĂ NECESARĂ", f"{suprafata:.1f} m²")
    m5.metric("STOCARE BATERII", f"{capacitate_bat} kWh" if bat_on else "N/A")

    st.divider()
    col_a, col_b = st.columns([1.5, 1])

    with col_a:
        st.subheader("📋 Specificații Hardware")
        if tip_montaj == "Acoperiș Șarpantă": extra_cost = 0
        elif tip_montaj == "Acoperiș Terasă": extra_cost = 50 
        else: extra_cost = 110 
        tabel_echipamente = [
            {"Componentă": "Module Fotovoltaice", "Specificații": f"{NR_P} buc x {W_p}W (~{KW_I:.2f} kWp)"},
            {"Componentă": f"Invertor Hibrid {bran}", "Specificații": f"Invertor profesional {p_inv_val} kW"},
            {"Componentă": f"Structură {tip_montaj}", "Specificații": "Kit complet aluminiu/metalic conform BoM"}
        ]
        if bat_on:
            tabel_echipamente.append({"Componentă": "Sistem Stocare", "Specificații": f"Baterii LiFePO4 {capacitate_bat} kWh"})
        st.table(tabel_echipamente)

    with col_b:
        st.subheader("💰 Investiție & ROI")
        cost_baterii = capacitate_bat * 400 if bat_on else 0
        cost_kwp_base = 820 if KW_I > 15 else 950
        investitie_totala = (KW_I * (cost_kwp_base + extra_cost)) + cost_baterii + 800
        economie_anuala_ron = con_anual_input * 1.6
        ani_amortizare = investitie_totala / (economie_anuala_ron / 4.97)
        st.write(f"Investiție Totală Estimată: **{int(investitie_totala)} €**")
        st.metric("AMORTIZARE (ANI)", f"{ani_amortizare:.1f}")
        
        # PREGATIRE BoM PENTRU EXPORT (FARA DIACRITICE PENTRU PDF)
        nr_randuri = math.ceil(NR_P / 12)
        bom_data = [
            {"Material": "Panouri PV", "Cantitate": f"{NR_P} buc", "Detalii": f"{W_p}W High-Efficiency"},
            {"Material": "Invertor", "Cantitate": "1 buc", "Detalii": f"Hybrid {p_inv_val}kW {bran}"},
            {"Material": "Smart Meter", "Cantitate": "1 buc", "Detalii": f"Monitorizare {bran}"},
            {"Material": "Sina Aluminiu", "Cantitate": f"{math.ceil(NR_P * (A + 0.05) * 2)} ml", "Detalii": "Profil 40x40"},
            {"Material": "Cleme Capat", "Cantitate": f"{nr_randuri * 4} buc", "Detalii": "Fixare laterala"},
            {"Material": "Cleme Intermed.", "Cantitate": f"{(NR_P - nr_randuri) * 2} buc", "Detalii": "Fixare intre module"},
            {"Material": "Cablu Solar", "Cantitate": f"{math.ceil(NR_P * 4 + 25)} ml", "Detalii": "6mm2"},
            {"Material": "Conectori MC4", "Cantitate": f"{math.ceil(nr_randuri * 2 + 6)} set", "Detalii": "IP68 standard"},
            {"Material": "Tablou Protectii", "Cantitate": "1 set", "Detalii": "DC/AC Pre-wired"}
        ]
        if bat_on:
            bom_data.append({"Material": "Baterii", "Cantitate": f"{math.ceil(capacitate_bat/5)} buc", "Detalii": "Module LiFePO4 5kWh"})

        # BUTON DOWNLOAD
        pdf_bytes = generate_pdf(loc, KW_I, p_inv_val, NR_P, suprafata, capacitate_bat, investitie_totala, ani_amortizare, bom_data)
        st.download_button(label="📥 DESCARCĂ OFERTA PDF PROFESIONALĂ", data=pdf_bytes, file_name=f"Oferta_Solar_{loc}.pdf", mime="application/pdf")

    st.divider()
    st.subheader("📦 Extras de Materiale (Bill of Materials)")
    st.table(bom_data)
    
    st.divider()
    st.markdown(
        """
        <div style="text-align: center; color: #666; border-top: 1px solid #eee; padding-top: 25px; margin-top: 40px; font-size: 0.85em;">
            <i>⚠️ <b>Notă tehnică:</b> Datele prezentate au caracter informativ. <br>
            Toate calculele sunt orientative și necesită validare printr-un proiect tehnic detaliat și vizită la amplasament.</i>
        </div>
        """, 
        unsafe_allow_html=True
    )