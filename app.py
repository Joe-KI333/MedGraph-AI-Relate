"""Interactive demo UI: no AI API or remote database required."""
import streamlit as st
from graph import connect, seed, cases, explain, related, STORE

st.set_page_config(page_title='MedGraph AI | Relate', page_icon='🧠', layout='wide')
st.title('🧠 MedGraph AI')
st.caption('Explainable anatomy knowledge graph · Embedded Relate database · Synthetic demo data only')
st.warning('Educational demonstration, not medical advice, diagnosis or patient-care software.')

def database():
    # Relate connections are thread-affine: never cache across Streamlit reruns.
    db = connect()
    try:
        seed(db)
        return db
    except Exception:
        db.close()
        raise

db = None
try:
    db = database()
    records = cases(db)
except Exception as exc:
    st.error(f'Relate could not open the graph store: {exc}')
    st.code('python -m pip install -r requirements.txt\npython graph.py\nstreamlit run app.py')
    if db is not None:
        db.close()
    st.stop()

try:
    left, right = st.columns([1,2])
    with left:
        st.subheader('Knowledge graph explorer')
        choice = st.selectbox('Select a fictional imaging case', [r['id'] for r in records])
        st.metric('Synthetic cases', len(records))
        st.write('**Persistent Relate store**')
        st.code(str(STORE.relative_to(STORE.parent.parent)))
    with right:
        result = explain(db,choice)
        if result:
            r = result[0]
            st.subheader(f"{r['case_id']} · Explanation path")
            st.markdown(f"**Case → EXAMINES → Anatomy → HAS_EDUCATIONAL_EXAMPLE → Finding**")
            st.info(f"{r['case_id']} → {r['anatomy']} ({r['system']}) → {r['finding']}")
            st.write(r['summary'])
            st.write('**Observation definition:**',r['description'])
            st.caption('Provenance: '+r['provenance'])
            st.subheader('Connected cases')
            nearby=related(db,choice)
            if nearby: st.dataframe(nearby,use_container_width=True)
            else: st.write('No other cases share this exact teaching relationship.')

    st.divider()
    st.subheader('Cypher-powered case catalogue')
    st.dataframe(records,use_container_width=True)
    st.caption('All case data and relationships are read from Relate using Cypher queries executed in-process.')
finally:
    db.close()
