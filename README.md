# ⚡ Zero 1 - Ativador do Sistema

Uma interface gráfica simples, leve, portátil e autossuficiente para ativação rápida e permanente do **Windows** e do **Microsoft Office**.

O projeto foi desenvolvido para oferecer uma solução visual limpa e automatizada de 1-clique, utilizando os métodos mais seguros e modernos mantidos pela comunidade de código aberto.

---

## 📸 Demonstração

![Demonstração da Interface](https://github.com/EuAres56/Ativador-Windows/blob/main/interface.png?raw=true)

---

## ✨ Recursos

- **Portátil e Único:** Arquivo único `.exe`, sem necessidade de instalação.
- **Detecção Automática:** Identifica a edição exata do Windows e a versão do Office instalada.
- **Execução Silenciosa:** Oculta janelas de terminal ou prompt de comando (CMD) durante o processo.
- **Elevação Automática (UAC):** Solicita privilégios de Administrador automaticamente ao iniciar.
- **Instância Única:** Impede a abertura duplicada do aplicativo na memória RAM.
- **Sem Modificações Maliciosas:** Não instala serviços em segundo plano, mineradores ou arquivos ocultos.
- **Limpeza Automática:** Remove quaisquer arquivos temporários ao encerrar.

---

## 🛡️ Entendendo a Segurança (Para Tranquilizar o Usuário)

Como o aplicativo interage com o sistema de licenciamento da Microsoft, **os antivírus rotulam qualquer ativador como um "falso-positivo"** (geralmente sob as categorias *HackTool* ou *AutoKMS*).

Este projeto utiliza **exclusivamente os métodos oficiais e abertos do repositório Massgrave (MAS)**, que são auditados publicamente por milhares de desenvolvedores no GitHub:

1. **Ativação do Windows (Método HWID):** Não instala programas "piratas" ou servidores locais no seu computador. Ele gera uma **Licença Digital Permanente** diretamente nos servidores de ativação da Microsoft. Se você formatar o PC amanhã, o Windows continuará ativado automaticamente.
2. **Ativação do Office (Método Ohook):** Não utiliza programas em segundo plano consumindo memória RAM ou bateria. Trata-se de uma injeção limpa de DLL que faz a suíte do Office reconhecer a licença como perpétua de forma transparente.

---

## 🚀 Como Usar (Passo a Passo)

### 1️⃣ Desative Temporariamente o Antivírus

Para que o Windows não bloqueie ou apague o executável antes ou durante o uso, desative a proteção em tempo real:

#### No Windows Defender:
1. Abra o Menu Iniciar e pesquise por **Segurança do Windows**.
2. Clique em **Proteção contra vírus e ameaças**.
3. Em *Configurações de proteção contra vírus e ameaças*, clique em **Gerenciar configurações**.
4. Desative a opção **Proteção em tempo real**.

> 💡 **Nota para Antivírus de Terceiros:** Se você utiliza antivírus como *Avast, AVG, Kaspersky, Norton, Bitdefender ou McAfee*, abra o painel do seu antivírus e pause a proteção/módulo de arquivos por 10 minutos antes de realizar o download.

---

### 2️⃣ Execução e Ativação

1. Acesse a aba **[Releases](https://github.com/EuAres56/Ativador-Windows/releases)** deste repositório.
2. Baixe o executável `Zero1-Ativador.exe`.
3. Execute o arquivo com **dois cliques** (clique em "Sim" na janela de permissão do Administrador).
4. Clique no botão **Ativar Agora** e aguarde alguns segundos.
5. Quando a mensagem de sucesso aparecer, clique em **Finalizar**.
6. **Pronto!** Você já pode reativar a proteção do seu antivírus.

---

## 🛠️ Documentação Técnica e Arquitetura (Para DEVs)

Esta seção detalha a arquitetura interna do sistema, as decisões de engenharia e a explicação técnica detalhada sobre como os métodos HWID e Ohook operam no SO.

```mermaid
flowchart TD
    classDef startEnd fill:#2d3748,stroke:#4a5568,stroke-width:2px,color:#fff;
    classDef process fill:#1e293b,stroke:#007acc,stroke-width:2px,color:#fff;
    classDef decision fill:#334155,stroke:#f59e0b,stroke-width:2px,color:#fff;
    classDef success fill:#064e3b,stroke:#10b981,stroke-width:2px,color:#fff;
    classDef error fill:#7f1d1d,stroke:#ef4444,stroke-width:2px,color:#fff;

    A([🚀 Início do Executável .exe]):::startEnd --> B{1. Checagem de Mutex<br/>kernel32.dll}:::decision

    B -- Instância já aberta --> C([🛑 Encerra silenciosamente - exit 0]):::error
    B -- Instância Única --> D[2. Extrai recursos para %TEMP%<br/>_MEIPASS]:::process

    D --> E[📄 MAS_AIO.cmd]:::process
    D --> F[🖼️ logo.ico]:::process

    D --> G[3. Consulta winreg HKLM]:::process
    G --> H[Identifica Edição do Windows]:::process
    G --> I[Identifica Instalação do Office]:::process

    H --> J[4. Renderiza Interface Tkinter<br/>Tema Escuro / Componentes TTK]:::process
    I --> J

    J --> K[5. Usuário clica em 'Ativar Agora']:::process
    K --> L[6. Dispara Thread Secundária<br/>threading.Thread]:::process

    L --> M[7. Subprocesso Oculto<br/>subprocess.run sem console]:::process
    M --> N[cmd.exe /c MAS_AIO.cmd /Z-Windows /Ohook]:::process

    N --> O{8. Retorno do Processo}:::decision
    O -- Sucesso returncode 0 --> P[✔ Exibe: Ativação Concluída]:::success
    O -- Falha/Erro --> Q[✖ Exibe: Erro na Ativação]:::error

    P --> R[Substitui Botão Ativar por Finalizar]:::process
    Q --> R
    R --> S([🏁 Usuário clica em Finalizar e encerra app]):::startEnd
