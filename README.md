# ☀️ Shadow Sim Pro

**Shadow Sim Pro** é uma ferramenta técnica de análise solar desenvolvida para prever o impacto de sombreamento em projetos de engenharia e urbanismo. Através de cálculos astronômicos, o simulador determina o azimute e a altitude solar para gerar projeções de sombras em tempo real.

## 🚀 Funcionalidades
- **Cálculo Geográfico**: Baseado em latitude e data (dia do ano).
- **Trajetória Solar**: Visualização do rastro do sol no céu (sistema polar).
- **Relatório de Sombras**: Tabela horária com filtragem de valores astronômicos (limite de 1000x a altura).
- **Bússola de Engenharia**: Orientação intuitiva com Norte no topo (0°).
- **Interface Interativa**: Desenvolvido com Streamlit e Plotly.

## 🛠️ Stack Tecnológica
- **Linguagem**: Python 3.10
- **Dashboard**: Streamlit
- **Gráficos**: Plotly (Polar charts)
- **Containerização**: Docker Compose
- **CI/CD**: GitHub Actions (Build AMD64 para MiniMac)
- **Rede**: Nginx central e Cloudflare Tunnel

## 📦 Como Executar (Localmente)
1. Instale as dependências:
```bash
pip install -r requirements.txt
```

2. Execute o app:

```bash
streamlit run shadow_app.py
```
## Deploy — MiniMac

A pipeline testa o dashboard com os dados geográficos locais e pelo Nginx, e publica uma imagem linux/amd64 no GHCR. A ativação é manual e usa o Nginx central. Veja [deploy/README.md](deploy/README.md).

O arquivo docker-stack.yml é histórico (Raspberry Pi/Swarm), não deve ser usado no MiniMac.
