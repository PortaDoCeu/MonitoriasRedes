# Linha de base: os fluxos que aparecem em TODA janela de 10 s.
# É o retrato da ficha: (origem, destino, protocolo, operação).
LINHA_DE_BASE = {
    ("192.168.0.29", "192.168.0.11", "modbus", "leitura"),
    ("192.168.0.11", "192.168.0.29", "modbus", "leitura"),
    ("192.168.0.11", "192.168.0.12", "s7", "leitura"),
    ("192.168.0.12", "192.168.0.11", "s7", "leitura"),
}
