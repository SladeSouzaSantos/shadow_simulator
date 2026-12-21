# MiniMac — Shadow Simulator

A aplicação usa os dados geográficos versionados em data/localidades.json; não necessita banco nem segredos de aplicação. Nenhuma fórmula de cálculo foi modificada.

| Ambiente | Branch | Diretório | Domínio |
| --- | --- | --- | --- |
| DEV | dev | /opt/projects/shadow-simulator-dev | shadow-dev.greencity.net.br |
| PROD | main | /opt/projects/shadow-simulator | shadow.greencity.net.br |

- O proxy nginx-proxy deve incluir /opt/projects/*/nginx.conf e estar conectado à rede nginx_default. Não publicar portas no host nem iniciar outro Nginx.
- Registrar a rota do hostname no túnel MiniMac, origem HTTP localhost:80; não modificar as rotas dos demais projetos.
- Aguardar testes e conclusão do workflow MiniMac release na branch correspondente. O resumo contém digest e SHA.
- Executar o plano sem --apply; depois ativar com --apply.

```bash
bash deploy/minimac-deploy.sh development ghcr.io/sladesouzasantos/shadow_simulator@sha256:DIGEST GIT_SHA
```

Usar production para PROD. O script valida checkout, imagem por revisão, rede, Nginx e saúde. Se falhar, tenta restaurar a imagem anterior; na primeira instalação remove apenas containers/config do próprio projeto. Não reinicia o proxy, não altera DNS nem volumes. Validar publicamente com deploy/smoke.sh e fazer simulação interativa no navegador antes de promover PROD.
