import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Rubrik, färg på sidebar och storlek på sidan
st.set_page_config(page_title='Pokedex', layout='wide')
st.header('POKEDEX')
st.markdown("""
<style>
/* SIDOPANEL */
[data-testid="stSidebar"] {
    background-color: #e67300 !important; /* mörkare orange */
}

/* SLIDER — spår (linjen) */
[data-testid="stSlider"] > div:nth-child(1) div[data-baseweb="slider"] > div > div {
    background: linear-gradient(to right, #0077ff, #0077ff) !important; /* blå linje */
}

/* SLIDER — handtag (runda cirklar) */
[data-testid="stSlider"] [role="slider"] {
    background-color: #0077ff !important;  /* blå knapp */
    border: 2px solid white !important;
}

/* SLIDER — värdetext (ovanpå slidern) */
[data-testid="stThumbValue"] {
    color: white !important;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)
df = pd.read_csv(r"C:\Users\sebas\python projekt from okt o fram\pokemonn.csv")
df['Legendary'] = df['Legendary'].replace({0:'No', 1:'Yes'})


# Widget
with st.sidebar:
    st.container()
    st.subheader('Filter Pokemon')
    st.subheader('Search Pokemon')
    search_term = st.text_input('Search by name:', value='').title()

# Slider för längd
    min_length, max_length = st.slider(
        'Filter Pokemon (m)',
        min_value=0.2,
        max_value=8.8,
        value=(0.2, 8.8),
        step=0.1
)

# Slider för vikt
    min_weight, max_weight = st.slider(
        'Filter Pokemon (kg)',
        min_value=0.1,
        max_value=460.0,
        value=(0.1, 460.0),
        step=1.0
)

# Checkbox för Legendary status
    legendary_only = st.checkbox('Show Legendary only')

# Användarens val
st.write('### Filtered search')
st.write(f'**Height:** {min_length}m - {max_length}m')
st.write(f'**Weigth:** {min_weight}kg - {max_weight}kg')
st.write(f'**Only Legendary:** {legendary_only}')


# Definierar innehållet för kolumnerna 
HEIGHT_COL = 'Height'
WEIGHT_COL = 'Weight'
LEG_COL = 'Legendary'
mask = (
    df[HEIGHT_COL].between(min_length, max_length)
    & df[WEIGHT_COL].between(min_weight, max_weight)
)
# filtrerar dataset om användare väljer endast legendary pokemons
if legendary_only:
    mask &= df[LEG_COL].eq('Yes')

# med denna rad så gör vi att vi bara får fram villkor som är True och copy så vi inte påverkar df
filtered = df.loc[mask].copy()


# csv filen
with st.expander('Show raw data(CSV)'):
    st.dataframe(df, width=500, height=300)

# visa pokemon efter sökning
if search_term:
    matched = df[df['Name'].str.contains(search_term, case=False, na=False)]
    if not matched.empty:
        p = matched.iloc[0]
        st.markdown(
             f"""### {p['Name']}
            Type 1: {p['Type1']}  
            Type 2: {p['Type2'] if pd.notna(p['Type2']) else '—'}  
            Height: {p['Height']} m  
            Weight: {p['Weight']} kg"""
        )

#  diagram för typ1 och 2
col1, col2 = st.columns(2)

# Typ1 diagram
with col1:
    type1_counts = filtered['Type1'].value_counts(dropna=True)
    if not type1_counts.empty:
        type1_percent = (type1_counts / type1_counts.sum() * 100).round(1).sort_values(ascending=True)
        fig1, ax1 = plt.subplots()
        ax1.barh(type1_percent.index, type1_percent.values)
        ax1.set_xlabel('Percentage(%)')
        ax1.set_title('Type 1 - Distribution (%)')
        colors = list(plt.cm.tab20.colors)
        for bar, color in zip(ax1.patches, colors):
            bar.set_color(color)

        for i, v in enumerate(type1_percent.values):
            ax1.text(v + 0.3, i, f'{v:.1f}%', va='center')
        st.pyplot(fig1)
    else:
        st.info('No Pokemons w Type 1 filtered')

# Typ 2 pie chart
with col2:
    total = len(filtered)
    if total > 0:
        has_t2 = filtered['Type2'].notna().sum()
        no_t2 = filtered['Type2'].isna().sum()
        vals = pd.Series({'Has Type 2': has_t2, 'Does not have Type 2': no_t2})
        fig2, ax2 = plt.subplots()
        wedges, texts, autotexts = ax2.pie(
            vals.values,
            labels=vals.index,
            autopct='%1.1f%%',
            colors=["#1e01f9","#f80909"],
            startangle=90,
            wedgeprops=dict(width=0.40, edgecolor='white', linewidth=2)
        )
        ax2.axis('equal')
        ax2.set_title('Percentage with/without Type 2')
        st.pyplot(fig2)
    else:
        st.info('No Pokemons w Type 2 filtered')


print(df)