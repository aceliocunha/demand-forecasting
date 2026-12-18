import json
from pathlib import Path
import pandas as pd

def gerar():
    d=pd.read_csv('dados/custos.csv')
    a,b=json.loads(Path('dados/metricas.json').read_text()).keys()
    nomes={'media4':'Média de 4 semanas','anual':'Mesmo período anterior','linear':'Regressão linear','boosting':'Gradient boosting','floresta':'Floresta aleatória'}
    def pct(x):return f'{x:.2%}'.replace('.',',')
    def reais(x):return 'R$ '+f'{x:,.0f}'.replace(',','.')
    def w(x,k):return (x[k]-x.y).abs().sum()/x.y.sum()
    rows=''
    for cd,g in d.groupby('cd'):
        rows+=f'<tr><td>CD {cd}</td><td>{pct(w(g,"base"))}</td><td>{pct(w(g,"prev"))}</td><td>{reais((g.custo_base-g.custo_modelo).sum())}</td></tr>'
    s=d.groupby('sem')[['y','base','prev']].sum()
    lines=''
    for col,color in zip(s,['#133550','#ce5b24','#00847b']):
        pontos=' '.join(f'{20+28*i},{185-165*v/s.max().max()}' for i,v in enumerate(s[col]))
        lines+=f'<polyline points="{pontos}" fill="none" stroke="{color}" stroke-width="3"/>'
    html=f"""<div style="font:16px system-ui;background:#f2f5f7;color:#133550;padding:5%;max-width:930px;margin:auto">
    <b style="color:#00766e">OPERAÇÕES &nbsp; / &nbsp; SIMULAÇÃO • 26 SEMANAS</b>
    <h1>Demanda de bebidas</h1>
    <p>5 centros de distribuição · 50 produtos · 6.500 previsões semanais</p>
    <div style="background:#133550;color:white;padding:22px;border-radius:14px">
    <strong style="font-size:28px">{reais((d.custo_base-d.custo_modelo).sum())}</strong> de redução simulada de custo
    <p>WAPE de {pct(w(d,'base'))} para {pct(w(d,'prev'))} · {nomes[a]} versus {nomes[b]}</p></div>
    <h3>Caixas por semana · semanas 130 a 155</h3>
    <b>Pedidos</b> &nbsp; <b style="color:#ce5b24">{nomes[a]}</b> &nbsp; <b style="color:#00847b">{nomes[b]}</b>
    <svg viewBox="0 0 760 210" width="100%">{lines}<text x="10" y="205">130</text><text x="700" y="205">155</text></svg>
    <p>Pico observado de {int(s.y.max())} caixas na semana {s.y.idxmax()}.</p>
    <table style="width:100%;text-align:left;line-height:2"><tr><th>Local</th><th>WAPE base</th><th>WAPE modelo</th><th>Diferença de custo</th></tr>{rows}</table>
    <p>Dados fictícios. Cada falta custa R$ 8 por caixa e cada sobra R$ 2. Sem saldo entre semanas. O benefício depende desses pressupostos e precisa de validação em campo.</p></div>"""
    Path('index.html').write_text('<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Demanda de bebidas</title>'+html)
    return html
