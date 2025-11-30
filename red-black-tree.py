class Cor:
    """Enum para as cores dos nos"""
    VERMELHO = 0
    PRETO = 1


class NoRN:
    """Classe que representa um no da Arvore Rubro-Negra"""
    def __init__(self, chave):
        self.chave = chave
        self.cor = Cor.VERMELHO  # Novos nos sempre sao vermelhos
        self.esquerda = None
        self.direita = None
        self.pai = None


class ArvoreRubroNegra:
    """Classe que implementa uma Arvore Rubro-Negra"""
    
    def __init__(self):
        self.NIL = NoRN(None)  # No sentinela (folhas)
        self.NIL.cor = Cor.PRETO
        self.raiz = self.NIL
    
    # ========== FUNCOES AUXILIARES ==========
    
    def obter_cor(self, no):
        """Retorna a cor de um no"""
        if no is None or no == self.NIL:
            return "PRETO"
        return "VERMELHO" if no.cor == Cor.VERMELHO else "PRETO"
    
    def obter_cor_sigla(self, no):
        """Retorna sigla da cor (V ou P)"""
        if no is None or no == self.NIL:
            return "P"
        return "V" if no.cor == Cor.VERMELHO else "P"
    
    # ========== ROTACOES ==========
    
    def rotacao_esquerda(self, x):
        """Rotacao simples a esquerda"""
        y = x.direita
        x.direita = y.esquerda
        
        if y.esquerda != self.NIL:
            y.esquerda.pai = x
        
        y.pai = x.pai
        
        if x.pai is None:
            self.raiz = y
        elif x == x.pai.esquerda:
            x.pai.esquerda = y
        else:
            x.pai.direita = y
        
        y.esquerda = x
        x.pai = y
    
    def rotacao_direita(self, x):
        """Rotacao simples a direita"""
        y = x.esquerda
        x.esquerda = y.direita
        
        if y.direita != self.NIL:
            y.direita.pai = x
        
        y.pai = x.pai
        
        if x.pai is None:
            self.raiz = y
        elif x == x.pai.direita:
            x.pai.direita = y
        else:
            x.pai.esquerda = y
        
        y.direita = x
        x.pai = y
    
    # ========== INSERCAO ==========
    
    def inserir(self, chave):
        """Insere uma chave na arvore Rubro-Negra"""
        novo_no = NoRN(chave)
        novo_no.esquerda = self.NIL
        novo_no.direita = self.NIL
        
        pai = None
        atual = self.raiz
        
        # Encontra a posicao correta
        while atual != self.NIL:
            pai = atual
            if novo_no.chave < atual.chave:
                atual = atual.esquerda
            elif novo_no.chave > atual.chave:
                atual = atual.direita
            else:
                return  # Chave duplicada
        
        novo_no.pai = pai
        
        if pai is None:
            self.raiz = novo_no
        elif novo_no.chave < pai.chave:
            pai.esquerda = novo_no
        else:
            pai.direita = novo_no
        
        # Corrige as propriedades Rubro-Negras
        self._corrigir_insercao(novo_no)
    
    def _corrigir_insercao(self, z):
        """Corrige as propriedades apos insercao"""
        while z.pai and z.pai.cor == Cor.VERMELHO:
            if z.pai == z.pai.pai.esquerda:
                tio = z.pai.pai.direita
                
                # Caso 1: Tio vermelho - Recolorir
                if tio.cor == Cor.VERMELHO:
                    z.pai.cor = Cor.PRETO
                    tio.cor = Cor.PRETO
                    z.pai.pai.cor = Cor.VERMELHO
                    z = z.pai.pai
                else:
                    # Caso 2: Tio preto e z eh filho direito
                    if z == z.pai.direita:
                        z = z.pai
                        self.rotacao_esquerda(z)
                    
                    # Caso 3: Tio preto e z eh filho esquerdo
                    z.pai.cor = Cor.PRETO
                    z.pai.pai.cor = Cor.VERMELHO
                    self.rotacao_direita(z.pai.pai)
            else:
                tio = z.pai.pai.esquerda
                
                # Caso 1: Tio vermelho - Recolorir
                if tio.cor == Cor.VERMELHO:
                    z.pai.cor = Cor.PRETO
                    tio.cor = Cor.PRETO
                    z.pai.pai.cor = Cor.VERMELHO
                    z = z.pai.pai
                else:
                    # Caso 2: Tio preto e z eh filho esquerdo
                    if z == z.pai.esquerda:
                        z = z.pai
                        self.rotacao_direita(z)
                    
                    # Caso 3: Tio preto e z eh filho direito
                    z.pai.cor = Cor.PRETO
                    z.pai.pai.cor = Cor.VERMELHO
                    self.rotacao_esquerda(z.pai.pai)
        
        self.raiz.cor = Cor.PRETO  # Raiz sempre preta
    
    # ========== REMOCAO ==========
    
    def remover(self, chave):
        """Remove uma chave da arvore Rubro-Negra"""
        z = self._buscar_no(self.raiz, chave)
        if z == self.NIL:
            return
        
        y = z
        y_cor_original = y.cor
        
        if z.esquerda == self.NIL:
            x = z.direita
            self._transplantar(z, z.direita)
        elif z.direita == self.NIL:
            x = z.esquerda
            self._transplantar(z, z.esquerda)
        else:
            y = self._minimo(z.direita)
            y_cor_original = y.cor
            x = y.direita
            
            if y.pai == z:
                x.pai = y
            else:
                self._transplantar(y, y.direita)
                y.direita = z.direita
                y.direita.pai = y
            
            self._transplantar(z, y)
            y.esquerda = z.esquerda
            y.esquerda.pai = y
            y.cor = z.cor
        
        if y_cor_original == Cor.PRETO:
            self._corrigir_remocao(x)
    
    def _corrigir_remocao(self, x):
        """Corrige as propriedades apos remocao"""
        while x != self.raiz and x.cor == Cor.PRETO:
            if x == x.pai.esquerda:
                irmao = x.pai.direita
                
                # Caso 1: Irmao vermelho
                if irmao.cor == Cor.VERMELHO:
                    irmao.cor = Cor.PRETO
                    x.pai.cor = Cor.VERMELHO
                    self.rotacao_esquerda(x.pai)
                    irmao = x.pai.direita
                
                # Caso 2: Irmao preto com filhos pretos
                if irmao.esquerda.cor == Cor.PRETO and irmao.direita.cor == Cor.PRETO:
                    irmao.cor = Cor.VERMELHO
                    x = x.pai
                else:
                    # Caso 3: Irmao preto com filho direito preto
                    if irmao.direita.cor == Cor.PRETO:
                        irmao.esquerda.cor = Cor.PRETO
                        irmao.cor = Cor.VERMELHO
                        self.rotacao_direita(irmao)
                        irmao = x.pai.direita
                    
                    # Caso 4: Irmao preto com filho direito vermelho
                    irmao.cor = x.pai.cor
                    x.pai.cor = Cor.PRETO
                    irmao.direita.cor = Cor.PRETO
                    self.rotacao_esquerda(x.pai)
                    x = self.raiz
            else:
                irmao = x.pai.esquerda
                
                # Caso 1: Irmao vermelho
                if irmao.cor == Cor.VERMELHO:
                    irmao.cor = Cor.PRETO
                    x.pai.cor = Cor.VERMELHO
                    self.rotacao_direita(x.pai)
                    irmao = x.pai.esquerda
                
                # Caso 2: Irmao preto com filhos pretos
                if irmao.direita.cor == Cor.PRETO and irmao.esquerda.cor == Cor.PRETO:
                    irmao.cor = Cor.VERMELHO
                    x = x.pai
                else:
                    # Caso 3: Irmao preto com filho esquerdo preto
                    if irmao.esquerda.cor == Cor.PRETO:
                        irmao.direita.cor = Cor.PRETO
                        irmao.cor = Cor.VERMELHO
                        self.rotacao_esquerda(irmao)
                        irmao = x.pai.esquerda
                    
                    # Caso 4: Irmao preto com filho esquerdo vermelho
                    irmao.cor = x.pai.cor
                    x.pai.cor = Cor.PRETO
                    irmao.esquerda.cor = Cor.PRETO
                    self.rotacao_direita(x.pai)
                    x = self.raiz
        
        x.cor = Cor.PRETO
    
    def _transplantar(self, u, v):
        """Substitui a subarvore u pela subarvore v"""
        if u.pai is None:
            self.raiz = v
        elif u == u.pai.esquerda:
            u.pai.esquerda = v
        else:
            u.pai.direita = v
        v.pai = u.pai
    
    def _minimo(self, no):
        """Retorna o no com menor valor"""
        while no.esquerda != self.NIL:
            no = no.esquerda
        return no
    
    # ========== BUSCA ==========
    
    def buscar(self, chave):
        """Busca uma chave na arvore"""
        return self._buscar_no(self.raiz, chave) != self.NIL
    
    def _buscar_no(self, no, chave):
        """Busca e retorna o no com a chave"""
        if no == self.NIL or chave == no.chave:
            return no
        
        if chave < no.chave:
            return self._buscar_no(no.esquerda, chave)
        return self._buscar_no(no.direita, chave)
    
    # ========== PERCURSOS ==========
    
    def em_ordem(self):
        """Retorna os elementos em ordem crescente"""
        resultado = []
        self._em_ordem_recursivo(self.raiz, resultado)
        return resultado
    
    def _em_ordem_recursivo(self, no, resultado):
        if no != self.NIL:
            self._em_ordem_recursivo(no.esquerda, resultado)
            resultado.append(no.chave)
            self._em_ordem_recursivo(no.direita, resultado)
    
    # ========== VISUALIZACAO ==========
    
    def imprimir_arvore(self):
        """Imprime a estrutura da arvore com cores"""
        if self.raiz == self.NIL:
            print("Arvore vazia")
            return
        self._imprimir_recursivo(self.raiz, "", True)
    
    def _imprimir_recursivo(self, no, prefixo, eh_direita):
        if no != self.NIL:
            cor = self.obter_cor_sigla(no)
            print(f"{prefixo}{'`-- ' if eh_direita else '|-- '}{no.chave}({cor})")
            extensao = prefixo + ("    " if eh_direita else "|   ")
            if no.direita != self.NIL:
                self._imprimir_recursivo(no.direita, extensao, True)
            if no.esquerda != self.NIL:
                self._imprimir_recursivo(no.esquerda, extensao, False)


# ========== PROGRAMA PRINCIPAL ==========

def menu():
    """Menu interativo para operar a Arvore Rubro-Negra"""
    rbt = ArvoreRubroNegra()
    
    while True:
        print("\n" + "="*50)
        print("      ARVORE RUBRO-NEGRA - MENU")
        print("="*50)
        print("1. Inserir elemento")
        print("2. Remover elemento")
        print("3. Buscar elemento")
        print("4. Mostrar arvore")
        print("5. Mostrar elementos em ordem")
        print("0. Sair")
        print("="*50)
        print("Legenda: (V) = Vermelho, (P) = Preto")
        
        try:
            opcao = input("\nEscolha uma opcao: ").strip()
            
            if opcao == "1":
                valor = int(input("Digite o valor a inserir: "))
                rbt.inserir(valor)
                print(f"\nElemento {valor} inserido com sucesso!")
                rbt.imprimir_arvore()
            
            elif opcao == "2":
                valor = int(input("Digite o valor a remover: "))
                if rbt.buscar(valor):
                    rbt.remover(valor)
                    print(f"\nElemento {valor} removido com sucesso!")
                    rbt.imprimir_arvore()
                else:
                    print(f"\nErro: Elemento {valor} nao encontrado!")
            
            elif opcao == "3":
                valor = int(input("Digite o valor a buscar: "))
                if rbt.buscar(valor):
                    print(f"\nElemento {valor} ENCONTRADO na arvore!")
                else:
                    print(f"\nElemento {valor} NAO ENCONTRADO na arvore!")
            
            elif opcao == "4":
                print("\nEstrutura da arvore:")
                rbt.imprimir_arvore()
            
            elif opcao == "5":
                elementos = rbt.em_ordem()
                if elementos:
                    print(f"\nElementos em ordem: {elementos}")
                else:
                    print("\nArvore vazia!")
            
            elif opcao == "0":
                print("\nEncerrando programa...")
                break
            
            else:
                print("\nOpcao invalida! Tente novamente.")
        
        except ValueError:
            print("\nErro: Digite um numero inteiro valido!")
        except Exception as e:
            print(f"\nErro inesperado: {e}")


if __name__ == "__main__":
    print("="*50)
    print("  ARVORE RUBRO-NEGRA - IMPLEMENTACAO PYTHON")
    print("="*50)
    menu()