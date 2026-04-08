import streamlit as st
import pandas as pd
st.set_page_config(page_title='Urban Intelligence', layout='wide')
st.title('🏙️ Urban Planning Intelligence Dashboard')
st.subheader('Megacity Blueprint Simulator')
st.write('This dashboard provides real-time insights based on the Master Urban Blueprint developed by our multi-agent pipeline.')
col1, col2, col3 = st.columns(3)
with col1:
    st.metric(label='Current Green Cover', value='8%', delta='-22% (Target: 30%)', delta_color='inverse')
with col2:
    st.metric(label='Average Commute Speed', value='10 km/h', delta='+15 km/h Target', delta_color='normal')
with col3:
    st.metric(label='Municipal Water Deficit', value='30%', delta='-30% Target', delta_color='inverse')
st.markdown('### Projected Arterial Traffic Volume over 10 Years')
chart_data = pd.DataFrame(
    [
        [100, 100], [105, 95], [108, 85], [112, 75], [115, 65],
        [118, 55], [120, 50], [125, 45], [128, 40], [130, 35]
    ],
    columns=['Without Intervention', 'With Master Blueprint']
)
st.line_chart(chart_data)
st.write('---')
st.write('Developed by the Urban Planning Agent Pipeline.')
  def generate_ai_plan(city):
    return f"""
### 🧠 AI Urban Plan for {city}

**Key Problems:**
- Traffic congestion
- Water shortage
- Low green cover

**Solutions:**
- 🚗 Expand metro → reduce traffic by 35%
- 🌱 Increase green cover to 30%
- 💧 Rainwater harvesting → improve water by 25%

**Impact:**
- Traffic ↓ 30%
- Pollution ↓ 20%
- Livability ↑
"""