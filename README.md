# Assinaturas de email SURE

Página para copiar as assinaturas: **https://sure-pt.github.io/assinaturas/**

Cada consultor tem duas assinaturas: a **completa**, para emails novos, e a **curta**, para respostas e reencaminhamentos. A página explica como as pôr no Gmail para ele escolher a certa sozinho.

## Atualizar
1. Editar os dados dos consultores em `gerador/gerar.py` (lista `agents`).
2. Na raiz do repositório: `python gerador/gerar.py` (precisa de Pillow, da fonte Outfit e do logótipo SURE nos caminhos indicados no ficheiro).
3. Subir o número da versão `V` no gerador sempre que as imagens mudarem, para o Gmail não mostrar versões guardadas em cache.
4. Fazer commit e push. O GitHub Pages publica em cerca de 1 minuto.

As fotos originais estão em `C:/Users/Pedro/Documents/Codex/2026-11-10/tr/outputs` (não estão no repositório).
