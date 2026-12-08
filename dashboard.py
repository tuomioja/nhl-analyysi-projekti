import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime
import plotly.graph_objects as go

## Joukkueiden värit
TEAM_COLORS = {
    'ANA': {'line': '#F47A38', 'fill': 'rgba(244, 122, 56, 0.3)'},
    'BOS': {'line': '#141412', 'fill': 'rgba(255, 204, 0, 0.3)'},
    'BUF': {'line': '#003087', 'fill': 'rgba(255, 184, 28, 0.3)'},
    'CAR': {'line': '#CC0000', 'fill': 'rgba(204, 0, 0, 0.3)'},
    'CBJ': {'line': '#002654', 'fill': 'rgba(206, 17, 38, 0.3)'},
    'CGY': {'line': '#C8102E', 'fill': 'rgba(241, 190, 72, 0.3)'},
    'CHI': {'line': '#CF0A2C', 'fill': 'rgba(207, 10, 44, 0.3)'},
    'COL': {'line': '#6F263D', 'fill': 'rgba(35, 97, 146, 0.3)'},
    'DAL': {'line': '#006847', 'fill': 'rgba(0, 104, 71, 0.3)'},
    'DET': {'line': '#CE1126', 'fill': 'rgba(206, 17, 38, 0.3)'},
    'EDM': {'line': '#FF4C00', 'fill': 'rgba(4, 30, 66, 0.3)'},
    'FLA': {'line': '#C8102E', 'fill': 'rgba(185, 151, 91, 0.3)'},
    'LAK': {'line': '#111111', 'fill': 'rgba(162, 170, 173, 0.35)'},
    'MIN': {'line': '#154734', 'fill': 'rgba(166, 25, 46, 0.3)'},
    'MTL': {'line': '#AF1E2D', 'fill': 'rgba(25, 33, 104, 0.3)'},
    'NJD': {'line': '#CE1126', 'fill': 'rgba(0, 0, 0, 0.25)'},
    'NSH': {'line': '#041E42', 'fill': 'rgba(255, 184, 28, 0.35)'},
    'NYI': {'line': '#00539B', 'fill': 'rgba(244, 125, 48, 0.3)'},
    'NYR': {'line': '#CA282D', 'fill': 'rgba(0, 51, 204, 0.3)'},
    'OTT': {'line': '#C52032', 'fill': 'rgba(194, 145, 44, 0.3)'},
    'PHI': {'line': '#F74902', 'fill': 'rgba(247, 73, 2, 0.3)'},
    'PIT': {'line': '#000000', 'fill': 'rgba(252, 181, 20, 0.35)'},
    'SEA': {'line': '#001628', 'fill': 'rgba(153, 217, 217, 0.4)'},
    'SJS': {'line': '#006D75', 'fill': 'rgba(0, 109, 117, 0.3)'},
    'STL': {'line': '#002F87', 'fill': 'rgba(252, 181, 20, 0.3)'},
    'TBL': {'line': '#002868', 'fill': 'rgba(0, 40, 104, 0.3)'},
    'TOR': {'line': '#00205B', 'fill': 'rgba(0, 32, 91, 0.3)'},
    'UTA': {'line': '#010101', 'fill': 'rgba(105, 179, 231, 0.35)'},
    'VAN': {'line': '#003366', 'fill': 'rgba(0, 51, 102, 0.3)'},
    'VGK': {'line': '#B4975A', 'fill': 'rgba(51, 63, 72, 0.3)'},
    'WPG': {'line': '#041E42', 'fill': 'rgba(0, 76, 151, 0.3)'},
    'WSH': {'line': '#C8102E', 'fill': 'rgba(4, 30, 66, 0.3)'},
}


## Timestamp datan lataamiseen
st.cache_data(ttl="6h")
def get_data():
        url= "https://moneypuck.com/moneypuck/playerData/seasonSummary/2026/regular/teams.csv"
        df = pd.read_csv(url)
        timestamp = datetime.now().strftime("%d.%m.%Y klo %H:%M")
        return df, timestamp
df, timestamp = get_data()


st.title("NHL 26-27")
st.markdown("**Joukkueiden** edistyneistä tilastoista luotuja :rainbow[datavisualisointeja].")
st.markdown("Sivusto käyttää MoneyPuckin avointa dataa ja se päivittyy jokaisen ottelupäivän jälkeen.")
st.caption(f"Data haettu MoneyPuckista: {timestamp}")
if st.checkbox("Näytä esimerkki datasetistä"):
    st.write(df.head(5))

## Tarvittavat suodatukset datasta
team_5v5 = df.loc[df['situation'] == '5on5', ['team', 'iceTime', 'shotAttemptsFor', 'shotAttemptsAgainst', 'corsiPercentage', 'shotsOnGoalFor', 'goalsFor', 'xGoalsFor', 'xGoalsAgainst', 'shotsOnGoalAgainst', 'goalsAgainst']]
team_all = df.loc[df['situation'] == 'all', ['team', 'shotsOnGoalFor', 'goalsFor']]


## Scatter Plot Corsi-%
avg_for = team_5v5['shotAttemptsFor'].mean()
avg_against = team_5v5['shotAttemptsAgainst'].mean()

corsi_scatter_fig = px.scatter(
    team_5v5,
        x='shotAttemptsFor',
        y='shotAttemptsAgainst',
        text='team',
        labels={'shotAttemptsFor': 'Corsi puolesta (CF)', 'shotAttemptsAgainst': 'Corsi vastaan (CA)', 'corsiPercentage': 'Corsi-%'},
        title='5v5 Joukkueen laukaisuyritykset ja vastustajan laukaisuyritykset tällä kaudella',
        color='corsiPercentage',
        color_continuous_scale=["#ef4444", "#e5e7eb", "#22c55e"],
        height = 650,
        hover_data={
            "corsiPercentage": ":.1%"
        }
    )

corsi_scatter_fig.update_yaxes(autorange='reversed')
corsi_scatter_fig.update_traces(textposition='top center')
corsi_scatter_fig.update_coloraxes(colorbar_tickformat=".0%")
corsi_scatter_fig.add_vline(x=avg_for, line_dash="solid", line_color='gray')
corsi_scatter_fig.add_hline(y=avg_against, line_dash="solid", line_color='gray')


## Laukaisuprosentti
team_all['shootingPct'] = team_all['goalsFor'] / team_all['shotsOnGoalFor']
shpct_fig = px.bar(
    team_all,
    x='shootingPct',
    y='team',
    color='shootingPct',
    color_continuous_scale=['white', 'lightblue', 'blue'],
    labels={'shootingPct': 'Laukaisuprosentti', 'team': 'Joukkue'},
    hover_data={'shootingPct': ":.1%"},
    height=750
    )

shpct_fig.update_layout(barmode='stack', yaxis={'categoryorder':'total ascending'})
shpct_fig.update_coloraxes(colorbar_tickformat=".0%")
shpct_fig.update_yaxes(tickformat=".1%", dtick=1)
shpct_fig.update_xaxes(tickformat='.0%')
shpct_fig.add_vline(x=team_all["shootingPct"].mean(), line_dash="dash", line_color="rgba(86, 86, 86, 0.8)")
shpct_fig.add_annotation(text='Pystyviiva kuvaa tämän kauden liigan keskiarvoa.', xref='paper', yref='paper', xanchor='left', yanchor='top', x=0, y=1.05, showarrow=False)

## 5v5 xG taulukko
team_5v5['xGDif'] = team_5v5['xGoalsFor'] - team_5v5['xGoalsAgainst']
taulukko = team_5v5[["team", "xGoalsFor", "xGoalsAgainst", 'xGDif']].sort_values(by="xGoalsFor", ascending=False)

tyylit =  (
    taulukko.style
    .background_gradient(subset=["xGoalsFor"], cmap="coolwarm", low=0.5, high=0.5)
    .background_gradient(subset=["xGoalsAgainst", "xGDif"], cmap="PuBu", low=0.7, high=0.7)
    .background_gradient(subset=["xGDif"], cmap="RdYlGn", low=0.7, high=0.7)
    .format({
        "xGoalsFor": "{:.2f}",
        "xGoalsAgainst": "{:.2f}",
        "xGDif": "{:.2f}"
    })
)


##5v5 xG Scatter
team_5v5['xGoalsFor60'] = team_5v5['xGoalsFor'] / (team_5v5['iceTime'] / 3600)
team_5v5['xGoalsAgainst60'] = team_5v5['xGoalsAgainst'] / (team_5v5['iceTime'] / 3600)

xga_mean = team_5v5['xGoalsAgainst60'].mean()
xgf_mean = team_5v5['xGoalsFor60'].mean()

xg_scatter_fig = px.scatter(
    team_5v5,
    x='xGoalsFor60',
    y='xGoalsAgainst60',
    text='team',
    labels={'xGoalsAgainst60': 'xGA Per 60', 'xGoalsFor60': 'xGF Per 60'},
    hover_data={'xGoalsFor60': ":.2f", 'xGoalsAgainst60': ":.2f"}
)

xg_scatter_fig.update_yaxes(autorange="reversed", title_font=dict(weight="bold"))
xg_scatter_fig.update_xaxes(title_font=dict(weight="bold"))
xg_scatter_fig.update_traces(textposition='top center')
xg_scatter_fig.add_vline(x=xgf_mean, line_dash="dash", line_color="gray")
xg_scatter_fig.add_hline(y=xga_mean, line_dash="dash", line_color="gray")
xg_scatter_fig.add_annotation(x=0.98, y=1.1, xref="paper", yref="paper",text="Tiivis puolustus, vahva hyökkäys", showarrow=False,font=dict(size=13),xanchor="right", yanchor="top")
xg_scatter_fig.add_annotation(x=0, y=1.1, xref="paper", yref="paper",text="Tiivis puolustus, heikko hyökkäys", showarrow=False,font=dict(size=13),xanchor="left", yanchor="top")
xg_scatter_fig.add_annotation(x=0, y=-0.2, xref="paper", yref="paper",text="Heikko puolustus, heikko hyökkäys", showarrow=False,font=dict(size=13),xanchor="left", yanchor="bottom")
xg_scatter_fig.add_annotation(x=0.98, y=-0.2, xref="paper", yref="paper",text="Heikko puolustus, vahva hyökkäys", showarrow=False,font=dict(size=13),xanchor="right", yanchor="bottom")


tab1, tab2, tab3 = st.tabs([
    "Pelinhallinta 5v5",
    "Maliodottamat ja laukaisuprosentit",
    'Joukkueiden tutkakaaviot'
])

with tab1:
    st.write("**Corsi** on yleisesti käytössä oleva mittari, mikä kuvaa pelinhallintaa laskemalla kaikki 5v5-laukaisuyritykset: maalia kohti menneet (myös maalit), ohi menneet ja blokatut.")
    st.markdown('_CF (Corsi For) joukkueen yritykset, CA (Corsi Against) vastustajan yritykset._')
    with st.expander("Corsi hajontakaavio"):
        st.plotly_chart(corsi_scatter_fig, width='content')
        st.caption("Datan lähde: Moneypuck.com")

with tab2:
    with st.expander("Maalidottama (5v5)"):
        st.markdown('**Maaliodottama (Expected Goals)** on jossain määrin subjektiivinen edistynyt tilasto, mikä muodostuu kun jokaisen laukauksen lähtökohtaa verrataan aikaisempien kausien laukaisudataan ja todennäköisyyteen tehdä maali.  \n\n' \
                    '_Tässä käytetyt maaliodottamat perustuvat MoneyPuckin malliin ja odottamissa voi olla poikkeamia eri datalähteiden välillä._')
        st.dataframe(
            tyylit,
            width=700,
            hide_index=True,
            column_config={
                "team": st.column_config.TextColumn("Joukkue", width=10),
                "xGoalsFor": "Luotu maaliodottama",
                "xGoalsAgainst": "Päästetty maalidottama",
                "xGDif": "Maaliodottaman erotus"
            }
            )
        st.caption('Datan lähde: Moneypuck.com')
        
    with st.expander("Hyökkäys- ja puolustusvoima (5v5)"):
        st.write('Tässä kuvaajassa maaliodottama on muutettu per 60 minuuttia.')
        st.markdown(
            '**xGF (Expected Goals For)** = Luotu maaliodottama  \n'
            '**xGA (Expected Goals Against)** = Päästetty maaliodottama'
            )
        st.plotly_chart(xg_scatter_fig, width='content')
        st.caption('Datan lähde: Moneypuck.com')
        
    with st.expander("Laukaisuprosentti (kaikki pelitilanteet)"):
        st.latex(r"\text{Laukaisuprosentti} = \frac{\text{tehdyt maalit}}{\text{laukaukset maalia kohti}} \times 100\,\%")
        st.plotly_chart(shpct_fig, width='content')
        st.caption('Datan lähde: Moneypuck.com')    

with tab3:
     st.markdown('Tutkakaavio kuvaa mihin persentiiliin joukke kuuluu eri osa-alueilla.')

     ## Team Spider Chart, vahvasti Geminin avustuksella toteutettu

     # Tarvittavat suodatukset ja persentiilit
     team_5v5['xGDif60'] = team_5v5['xGoalsFor60'] - team_5v5['xGoalsAgainst60']
     team_5v5['sv'] = 1 - (team_5v5['goalsAgainst'] / team_5v5['shotsOnGoalAgainst'])
     team_5v5['shootingPct'] = team_5v5['goalsFor'] / team_5v5['shotsOnGoalFor']
     team_5v5['xGoalsForPct'] = team_5v5['xGoalsFor60'].rank(pct=True) * 100
     team_5v5['xGoalsAgainstPct'] = team_5v5['xGoalsAgainst60'].rank(pct=True, ascending=False) * 100
     team_5v5['CorsiPct'] = team_5v5['corsiPercentage'].rank(pct=True) * 100
     team_5v5['ShPct'] = team_5v5['shootingPct'].rank(pct=True) * 100
     team_5v5['xGDifPct'] = team_5v5['xGDif60'].rank(pct=True) * 100
     team_5v5['svPct'] = team_5v5['sv'].rank(pct=True) * 100
    
     selected_team = st.selectbox('Valitse joukkue', team_5v5['team'].unique())
     team_row = team_5v5[team_5v5['team'] == selected_team].iloc[0]
     default_colors = {'line': "#1442a5", 'fill': 'rgba(31, 119, 180, 0.3)'}
     team_color = TEAM_COLORS.get(selected_team, default_colors)

     spider_stats = ['Hyökkäys (xGF/60)', 'Puolustus (xGA/60)', 'Kiekonhallinta (Corsi-%)', 'Viimeistely (Sh%)', 'Torjuntaprosentti (sv%)',  'xG erotus(xGDif)']
     spider_values = [team_row['xGoalsForPct'], team_row['xGoalsAgainstPct'], team_row['CorsiPct'], team_row['ShPct'], team_row['svPct'], team_row['xGDifPct']]

     stats_closed = spider_stats + [spider_stats[0]]
     values_closed = spider_values + [spider_values[0]]

     spider_fig = go.Figure()

     # Joukkueen profiili
     spider_fig.add_trace(go.Scatterpolar(
         r=values_closed,
         theta=stats_closed,
         fill='toself',
         mode='lines+markers',
         name=selected_team,
         line_color=team_color['line'],
         fillcolor=team_color['fill'],
         hovertemplate="%{theta}<br>Persentiili: <b>%{r:.0f}.</b><extra></extra>"
     ))

     # Liigan keskiarvo
     spider_fig.add_trace(go.Scatterpolar(
         r=[50] * len(stats_closed),
         theta=stats_closed,
         mode='lines',
         line=dict(color='rgba(65, 41, 145, 0.3)', dash='dash', width=1),
         hoverinfo="skip",
         showlegend=False
     )) 


     spider_fig.update_layout(
         polar=dict(
             bgcolor='rgba(78, 29, 241, 0.03)',
             gridshape="linear",
             # ulkoreunat ja sakarat
             angularaxis=dict(
                     categoryorder='array',
                     categoryarray=spider_stats,
                     showline=True,
                     gridwidth=1,
                     gridcolor='rgba(0, 0, 0, 0.08)',
                     rotation=90,
                     direction='clockwise',
                     linecolor='black',
                     linewidth=2,
                     tickfont=dict(size=12, color='gray', family='Courier New'),
             ), 
             # sisäasteikko
             radialaxis=dict(
                 visible=True,
                 range=[0,100],
                 tickvals=[25, 75],
                 angle=90,
                 showticklabels=False,
                 showgrid=True,
                 gridcolor='rgba(0, 0, 0, 0.2)',
                 showline=False,
                 tickfont=dict(size=9, color='gray'),
             ),
         ),
         showlegend=False,
         title=f'{selected_team} - Joukkueprofiili 5v5',
         template='plotly_white',
         margin=dict(t=80, b=40, l=80, r=80)
     )

     spider_fig.add_annotation(
         text="Katkoviiva kuvastaa liigan mediaania (50. persentiiliä)",
         xref="paper",
         yref="paper",
         x=-0.085,
         y=1.08,
         showarrow=False,
         font=dict(size=10, color='rgba(65, 41, 145, 0.35)'),
     )
     
     st.plotly_chart(spider_fig, width='content', theme=None)
st.divider()
st.caption("Datan lähde: Moneypuck.com")