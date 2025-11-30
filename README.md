# Árvore Rubro-Negra (Red-Black Tree) - Implementação em Python

## 📋 Descrição

Implementação completa de uma **Árvore Rubro-Negra** (Red-Black Tree) em Python, desenvolvida do zero sem bibliotecas externas. A Árvore Rubro-Negra é uma árvore binária de busca auto-balanceada que usa coloração (vermelho/preto) e rotações para garantir operações eficientes com complexidade O(log n).

## 🌳 O que é uma Árvore Rubro-Negra?

Uma Árvore Rubro-Negra é uma árvore binária de busca que mantém o balanceamento através de cinco propriedades fundamentais relacionadas à coloração dos nós.

### As 5 Propriedades da Árvore Rubro-Negra

1. **Propriedade 1**: Cada nó é vermelho ou preto
2. **Propriedade 2**: A raiz é sempre preta
3. **Propriedade 3**: Todas as folhas (NIL) são pretas
4. **Propriedade 4**: Se um nó é vermelho, ambos os filhos são pretos (não pode haver dois nós vermelhos consecutivos)
5. **Propriedade 5**: Para cada nó, todos os caminhos do nó até as folhas descendentes contêm o mesmo número de nós pretos (altura negra)

### Coloração

- **Vermelho (V)**: Nós recém-inseridos começam vermelhos
- **Preto (P)**: Nós que garantem o balanceamento da árvore

## 🔄 Casos de Rotação e Recoloração

### Inserção

#### Caso 1: Tio Vermelho
- **Situação**: Pai vermelho e tio vermelho
- **Ação**: Recolorir (pai → preto, tio → preto, avô → vermelho)
- **Rotação**: Não necessária

#### Caso 2: Tio Preto - Triângulo
- **Situação**: Pai vermelho, tio preto, nó em forma de "triângulo"
- **Ação**: Rotação simples para transformar em "linha"
- **Rotação**: Uma rotação (esquerda ou direita)

#### Caso 3: Tio Preto - Linha
- **Situação**: Pai vermelho, tio preto, nó em forma de "linha"
- **Ação**: Rotação e recoloração
- **Rotação**: Uma rotação (esquerda ou direita) + recolorir

### Remoção

A remoção é mais complexa e possui 4 casos principais:

#### Caso 1: Irmão Vermelho
- **Ação**: Rotação + recoloração
- Transforma em um dos casos 2, 3 ou 4

#### Caso 2: Irmão Preto com Filhos Pretos
- **Ação**: Recolorir o irmão para vermelho
- Propaga o problema para cima

#### Caso 3: Irmão Preto com Filho Próximo Vermelho
- **Ação**: Rotação + recoloração
- Transforma no caso 4

#### Caso 4: Irmão Preto com Filho Distante Vermelho
- **Ação**: Rotação + recoloração
- Resolve o problema definitivamente

## 🚀 Operações Implementadas

### Operações Básicas
- ✅ **Inserção**: Adiciona elementos com recoloração e rotações automáticas
- ✅ **Remoção**: Remove elementos mantendo as propriedades RB
- ✅ **Busca**: Busca eficiente em O(log n)

### Rotações
- ✅ Rotação Simples à Esquerda
- ✅ Rotação Simples à Direita

### Correções (Fixup)
- ✅ Correção após inserção (3 casos)
- ✅ Correção após remoção (4 casos)
- ✅ Recoloração automática
- ✅ Manutenção das 5 propriedades

### Extras
- Percurso em ordem (in-order)
- Visualização da estrutura com cores
- Nó sentinela NIL para folhas

## 📦 Estrutura do Projeto

```
red-black-tree/
│
├── red_black_tree.py    # Código completo da Árvore RB
└── README.md            # Esta documentação
```

## 💻 Como Compilar e Executar

### Pré-requisitos
- Python 3.6 ou superior instalado

### Passos para Execução

1. **Clone ou baixe o repositório**
```bash
git clone https://github.com/apccarvalho/red-black-tree.git
cd red-black-tree
```

2. **Execute o programa**
```bash
python red_black_tree.py
```

3. **Use o menu interativo**
```
==================================================
      ARVORE RUBRO-NEGRA - MENU
==================================================
1. Inserir elemento
2. Remover elemento
3. Buscar elemento
4. Mostrar arvore
5. Mostrar elementos em ordem
0. Sair
==================================================
Legenda: (V) = Vermelho, (P) = Preto

Escolha uma opcao:
```

### Uso Interativo

O programa oferece um menu com as seguintes opções:

- **Opção 1 - Inserir**: Digite um número inteiro para adicionar (com balanceamento automático)
- **Opção 2 - Remover**: Digite um número para remover (mantém propriedades RB)
- **Opção 3 - Buscar**: Verifica se um número está presente na árvore
- **Opção 4 - Mostrar**: Visualiza a estrutura completa com cores (V=Vermelho, P=Preto)
- **Opção 5 - Em ordem**: Lista todos os elementos em ordem crescente
- **Opção 0 - Sair**: Encerra o programa

### Uso no Código

Se desejar usar a classe em outro programa:

```python
from red_black_tree import ArvoreRubroNegra

# Criar uma árvore Rubro-Negra
rbt = ArvoreRubroNegra()

# Inserir elementos
rbt.inserir(50)
rbt.inserir(25)
rbt.inserir(75)

# Buscar elemento
existe = rbt.buscar(25)  # Retorna True

# Remover elemento
rbt.remover(25)

# Visualizar estrutura com cores
rbt.imprimir_arvore()

# Obter elementos ordenados
lista = rbt.em_ordem()  # [50, 75]
```

## 🧪 Exemplo de Uso Interativo

```
==================================================
      ARVORE RUBRO-NEGRA - MENU
==================================================

Escolha uma opcao: 1
Digite o valor a inserir: 50

Elemento 50 inserido com sucesso!
`-- 50(P)

Escolha uma opcao: 1
Digite o valor a inserir: 25

Elemento 25 inserido com sucesso!
`-- 50(P)
    |-- 25(V)

Escolha uma opcao: 1
Digite o valor a inserir: 75

Elemento 75 inserido com sucesso!
`-- 50(P)
    `-- 75(V)
    |-- 25(V)

Escolha uma opcao: 1
Digite o valor a inserir: 10

Elemento 10 inserido com sucesso!
`-- 50(P)
    `-- 75(P)
    |-- 25(P)
        |-- 10(V)
```

## 📝 Observações

- **Chaves duplicadas**: Não são permitidas na implementação
- **Nó NIL**: Usado como sentinela para simplificar o código
- **Cores**: Implementadas como enum (VERMELHO=0, PRETO=1)
- **Compatibilidade**: Testado em Windows, Linux e macOS
- **Balanceamento**: Sempre mantém as 5 propriedades RB

## 🆚 Comparação: AVL vs Rubro-Negra

| Característica        | AVL           | Rubro-Negra   |
|----------------------|---------------|---------------|
| Balanceamento        | Mais rígido   | Mais relaxado |
| Altura máxima        | ~1.44×log(n)  | ~2×log(n)     |
| Rotações (inserção)  | Mais          | Menos         |
| Rotações (remoção)   | Mais          | Menos         |
| Busca                | Mais rápida   | Ligeiramente mais lenta |
| Inserção/Remoção     | Mais lenta    | Mais rápida   |
| Uso recomendado      | Muitas buscas | Muitas inserções/remoções |

## 📄 Licença

Projeto desenvolvido para fins educacionais. Código aberto para uso acadêmico.
