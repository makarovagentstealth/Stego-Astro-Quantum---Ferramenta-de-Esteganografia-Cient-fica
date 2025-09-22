Stego Astro-Quantum - Ferramenta de Esteganografia Científica

https://img.shields.io/badge/Python-3.6%2B-blue.svg
https://img.shields.io/badge/Astropy-5.0%2B-green.svg
https://img.shields.io/badge/NumPy-1.20%2B-orange.svg
https://img.shields.io/badge/License-MIT-lightgrey.svg

Uma ferramenta avançada de esteganografia que camufla dados secretos em relatórios científicos plausíveis com coordenadas astronômicas e estados quânticos simulados.

✨ Características Únicas

· 🌌 Camuflagem Científica: Converte dados em coordenadas astronômicas (RA/Dec) estilo Astropy
· ⚛️ Simulação Quântica: Gera estados quânticos simulados para cada bloco de dados
· 🔒 Canal Invisível: Usa caracteres zero-width Unicode para embedding invisível
· 🎭 Dupla Camada: Texto científico plausível + esteganografia invisível
· 📊 Header Robusto: Header de 32 bits para integridade dos dados
· 🔍 Visual Opcional: Marcadores em negrito para sinalização visual

🚀 Instalação

```bash
# Instale as dependências
pip install astropy numpy

# Baixe o script
wget https://raw.githubusercontent.com/seu-usuario/stego-astro-quantum/main/stego_astropy_quantum.py

# Torne executável
chmod +x stego_astropy_quantum.py
```

📋 Pré-requisitos

· Python 3.6+
· Astropy 5.0+
· NumPy 1.20+

🎯 Como Usar

Codificar uma Mensagem

```bash
# Método básico com texto
python stego_astropy_quantum.py encode \
    --text "Mensagem ultra secreta" \
    --out relatorio_cientifico.txt

# Com arquivo binário
python stego_astropy_quantum.py encode \
    --in arquivo_secreto.zip \
    --out observacoes.txt \
    --bold

# Com texto hospedeiro personalizado
python stego_astropy_quantum.py encode \
    --host-text "RELATÓRIO CONFIDENCIAL - " \
    --text "dados classificados" \
    --out relatorio_final.txt
```

Decodificar uma Mensagem

```bash
# De arquivo
python stego_astropy_quantum.py decode \
    --in relatorio_cientifico.txt \
    --out dados_recuperados.bin

# Mostrar diretamente no terminal
python stego_astropy_quantum.py decode \
    --in observacoes.txt
```

⚙️ Opções de Comando

Comando encode

Opção Descrição Exemplo
--host-file Arquivo de texto hospedeiro --host-file intro.txt
--host-text Texto hospedeiro direto --host-text "Análise: "
--in Arquivo payload binário --in secret.data
--text Texto payload direto --text "confidencial"
--out Arquivo de saída --out relatorio.txt
--bold Adicionar marcadores em negrito --bold

Comando decode

Opção Descrição Exemplo
--in Arquivo com texto codificado --in relatorio.txt
--text Texto codificado direto --text "$(cat file.txt)"
--out Output para arquivo binário --out recovered.bin

🧠 Exemplos Práticos

1. Criar Relatório Científico com Mensagem

```bash
python stego_astropy_quantum.py encode \
    --text "Reunião no observatório às 23h" \
    --out relatorio_observacoes.txt
```

2. Esconder Arquivo com Camuflagem

```bash
python stego_astropy_quantum.py encode \
    --in chaves_cripto.pem \
    --host-text "ANÁLISE ASTRO-QUÂNTICA - " \
    --bold \
    --out analise_cientifica.md
```

3. Recuperar Dados Ocultos

```bash
python stego_astropy_quantum.py decode \
    --in analise_cientifica.md \
    --out chaves_recuperadas.pem
```

🔍 Como Funciona

Técnica de Camuflagem

1. Conversão Científica: Dados são convertidos em coordenadas astronômicas
2. Simulação Quântica: Gera estados quânticos simulados para cada bloco
3. Formatação Astropy: Usa biblioteca astropy para coordenadas realistas

Esteganografia Invisível

· \u200B (Zero Width Space) = bit 0
· \u200C (Zero Width Non-Joiner) = bit 1

Estrutura do Header

```
[32 bits: comprimento do payload] = 32 bits total
```

🌟 Exemplo de Saída

```text
=== Relatório preliminar de Observações Astro-Quânticas ===
Fonte: Observatório Experimental - Lote de Medições Simuladas
Resumo: coordenadas e estados quânticos gerados por conversão binária.

Observation #0001: RA=184.632510 deg, Dec=-45.326781 deg
  Simulated qubit state |ψ⟩ = 0.9239|0⟩ + 0.3827|1⟩   (theta=0.785 rad)
  Notes: sinal fraco; ruído dentro do esperado.

Observation #0002: RA=92.415723 deg, Dec=+12.673219 deg
  Simulated qubit state |ψ⟩ = 0.7071|0⟩ + 0.7071|1⟩   (theta=1.571 rad)
  Notes: sinal fraco; ruído dentro do esperado.

=== Fim do relatório ===
```

⚠️ Considerações Importantes

✅ Vantagens

· Camuflagem plausível: Parece um relatório científico real
· Dupla camada: invisível + visual opcional
· Alta capacidade: suporte a arquivos grandes
· Robusto: header com verificação de integridade

⚠️ Limitações

· Dependências: Requer Astropy e NumPy
· Tamanho: Texto de saída é maior que o payload original
· Editores: Alguns editores podem remover caracteres especiais

🛠️ Solução de Problemas

Erro: "ModuleNotFoundError"

```bash
# Instale as dependências faltantes
pip install astropy numpy
```

Erro: "not enough hidden bits"

```bash
# O texto pode ter sido corrompido
# Use --bold para redundância visual
python stego_astropy_quantum.py encode --text "test" --bold --out test.txt
```

Verificar Instalação

```bash
python -c "import astropy, numpy; print('Dependências OK')"
```

📊 Estrutura do Código

```python
stego_astropy_quantum.py
├── payload_to_covertext()    # Conversão para texto científico
├── embed_zero_width()        # Embedding invisível
├── extract_zero_width()      # Extração de dados
├── cli_encode()              # Interface de codificação
└── cli_decode()              # Interface de decodificação
```

🎨 Personalização

Modificar o Formato do Relatório

Edite a função payload_to_covertext() para personalizar:

· Formato das coordenadas
· Texto do relatório
· Estilo da simulação quântica

Adicionar Novas Camadas

```python
def custom_camouflage(payload: bytes) -> str:
    # Sua implementação personalizada
    return "Seu texto camuflado aqui"
```

📝 Licença

MIT License - veja o arquivo LICENSE para detalhes.

🤝 Contribuindo

1. Fork o projeto
2. Crie sua feature branch
3. Commit suas mudanças
4. Push para a branch
5. Abra um Pull Request

🔗 Links Úteis

· Astropy Documentation
· NumPy Documentation
· Unicode Zero-Width Characters

---

⚠️ Aviso Legal: Use esta ferramenta apenas para fins legítimos e educacionais. Respeite as leis de privacidade e segurança de dados da sua jurisdição.

📞 Suporte

Para issues e dúvidas:

1. Verifique as dependências estão instaladas
2. Teste com payloads pequenos primeiro
3. Use a opção --bold para redundância

---

✨ Dica: Use em combinação com criptografia para camadas adicionais de segurança!

___________________________________________________________________###__________________________

https://renan21002200.wixsite.com/renansantoscyberseo

https://counterintelligencecoursescybernetics.wordpress.com/

https://cyberwarfarecounterintelligence.wordpress.com/

https://cyberaptsecurity.wordpress.com/

https://darkstrikaptevilcorpcounterintelligency.wordpress.com/

https://safehousessecurity.wordpress.com/

no nosso website completo tbm: https://darkstrikaptevilcorpcounterintelligency.wordpress.com/2025/09/22/stego-astro-quantum-ferramenta-de-esteganografia-cientifica/
