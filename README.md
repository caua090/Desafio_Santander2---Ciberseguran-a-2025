# Simulação de Malware com Python em Ambiente Controlado

## 1. Objetivo do Projeto

Este projeto tem como finalidade demonstrar, de forma prática e segura, como certas funcionalidades de malwares podem ser replicadas utilizando a linguagem de programação Python. O objetivo é puramente **educacional**, visando entender as técnicas utilizadas por softwares maliciosos para, assim, desenvolver melhores estratégias de defesa e detecção.

**AVISO IMPORTANTE:** Todos os scripts e técnicas aqui descritos devem ser executados **exclusivamente** em um ambiente seguro, isolado e controlado, como uma **Máquina Virtual (VM)**. Executar esses scripts em um sistema real pode causar danos irreversíveis.

---

## 2. Como Funciona na Prática

A simulação de um malware em Python envolve a criação de scripts que imitam comportamentos maliciosos comuns. Abaixo estão os componentes principais de uma simulação típica:

### a. Ambiente Seguro (Sandbox)

Antes de tudo, é crucial configurar um ambiente isolado. A forma mais comum é usar um software de virtualização como [VirtualBox](https://www.virtualbox.org/) ou [VMware](https://www.vmware.com/) para criar uma máquina virtual.

- **Isolamento:** A VM funciona como um computador dentro do seu computador, mas completamente separado. Se algo der errado, apenas o ambiente virtual será afetado.
- **Snapshots:** Antes de executar qualquer script, tire um "snapshot" (uma foto do estado atual) da VM. Se o script causar problemas, você pode restaurar a VM para o estado anterior em segundos.
- **Rede Limitada:** Configure a rede da VM em modo "Host-Only" ou sem acesso à internet para evitar que o script se comunique com o exterior.

### b. Simulação de Comportamentos

Com o ambiente pronto, podemos usar Python para simular ações típicas de um malware.

#### i. Persistência

Um malware tenta se manter ativo no sistema mesmo após uma reinicialização. Em Python, podemos simular isso de algumas formas:

- **No Windows:** Adicionando uma entrada no registro do sistema para que o script seja executado na inicialização.
  ```python
  # Exemplo conceitual para Windows
  import os
  import winreg as reg

  # Caminho para o script
  script_path = os.path.abspath(__file__)

  # Chave de registro para inicialização
  key = reg.HKEY_CURRENT_USER
  key_path = r"Software\Microsoft\Windows\CurrentVersion\Run"

  # Adiciona o script à inicialização
  with reg.OpenKey(key, key_path, 0, reg.KEY_SET_VALUE) as reg_key:
      reg.SetValueEx(reg_key, "MeuMalwareSimulado", 0, reg.REG_SZ, script_path)
  ```

#### ii. Coleta de Informações

Malwares frequentemente coletam dados sobre o sistema infectado.

- **Em Python:** Podemos usar bibliotecas nativas para obter informações do sistema.
  ```python
  # Exemplo conceitual
  import platform
  import getpass

  # Coleta informações do sistema
  os_info = platform.system() + " " + platform.release()
  username = getpass.getuser()

  print(f"Sistema Operacional: {os_info}")
  print(f"Usuário: {username}")
  ```

#### iii. Manipulação de Arquivos (Simulação de Ransomware)

Um ransomware busca por arquivos importantes e os criptografa.

- **Em Python:** Podemos criar um script que procura por arquivos com extensões específicas (ex: `.txt`, `.jpg`) e aplica uma criptografia simples.
  ```python
  # Exemplo conceitual de busca de arquivos
  import os

  # Procura por arquivos .txt no diretório do usuário
  for root, dirs, files in os.walk(os.path.expanduser('~')):
      for file in files:
          if file.endswith(".txt"):
              file_path = os.path.join(root, file)
              print(f"Arquivo encontrado: {file_path}")
              # Aqui entraria a lógica de criptografia
  ```

### c. Execução e Análise

1.  **Transferir o Script:** Copie o script Python para dentro da sua Máquina Virtual.
2.  **Executar:** Abra o terminal na VM e execute o script com `python nome_do_script.py`.
3.  **Observar:** Monitore o comportamento do sistema.
    -   O script criou alguma chave de registro? (Use o `regedit` no Windows).
    -   Arquivos foram modificados?
    -   Houve alguma tentativa de conexão de rede? (Use ferramentas como o Wireshark).
4.  **Restaurar:** Após a análise, desligue a VM e restaure o snapshot para limpar completamente o ambiente.

---

Este projeto oferece uma visão prática e controlada sobre cibersegurança, permitindo que estudantes e profissionais aprendam sobre ameaças digitais em um ambiente que não oferece riscos.
