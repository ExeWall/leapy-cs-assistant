"""
Módulo de Geração de Documentos Fictícios — Leapy CS Assistant
==============================================================
Cria a pasta `leapy_docs/` com pelo menos 3 arquivos .txt contendo
políticas fictícias da empresa Leapy para uso pelo motor de busca.
"""

import os
from pathlib import Path

DOCS_DIR = Path(__file__).parent / "leapy_docs"

DOCUMENTS = {
    "politica_reembolso.txt": """\
=== POLÍTICA DE REEMBOLSO — LEAPY ===

1. PRAZO PARA SOLICITAÇÃO
O cliente tem direito a solicitar reembolso integral em até 7 dias corridos \
após a data de contratação do plano, conforme o Código de Defesa do Consumidor.

2. REEMBOLSO PARCIAL
Após o período de 7 dias, o cliente pode solicitar reembolso parcial proporcional \
ao tempo restante de assinatura, descontada uma taxa administrativa de 15%.

3. COMO SOLICITAR
Para solicitar reembolso, o cliente deve abrir um chamado no painel de suporte \
ou enviar e-mail para financeiro@leapy.com.br com o assunto "Solicitação de Reembolso" \
e informar o CPF cadastrado e o motivo da solicitação.

4. PRAZO DE PROCESSAMENTO
O reembolso será processado em até 10 dias úteis após a aprovação da solicitação. \
O valor será estornado na mesma forma de pagamento original (cartão de crédito, boleto ou Pix).

5. EXCEÇÕES
Não são elegíveis para reembolso: planos promocionais com desconto superior a 50%, \
contas suspensas por violação dos Termos de Uso, e assinaturas corporativas com contrato vigente.

6. CONTATO DO SETOR FINANCEIRO
Telefone: (11) 4002-8922 | E-mail: financeiro@leapy.com.br | Horário: Seg a Sex, 9h às 18h.
""",

    "alteracao_cadastro.txt": """\
=== POLÍTICA DE ALTERAÇÃO DE CADASTRO — LEAPY ===

1. DADOS PESSOAIS
O cliente pode alterar nome, telefone e endereço diretamente pelo painel do usuário, \
na seção "Minha Conta > Dados Pessoais". As alterações entram em vigor imediatamente.

2. ALTERAÇÃO DE E-MAIL
A troca de e-mail principal requer confirmação dupla: um código é enviado ao e-mail antigo \
e outro ao novo e-mail. O prazo máximo para conclusão deste processo é de 24 horas. \
Caso o código expire, será necessário iniciar uma nova solicitação.

3. ALTERAÇÃO DE CPF OU CNPJ
Alterações de CPF ou CNPJ não podem ser realizadas pelo painel e exigem envio de \
documentação comprobatória para cadastro@leapy.com.br. O prazo de análise é de até 3 dias úteis.

4. TROCA DE TITULARIDADE
A transferência de titularidade da conta para outro responsável requer aprovação do \
setor jurídico e pode levar até 5 dias úteis. Ambos os titulares (atual e novo) devem \
assinar digitalmente o termo de transferência disponível no painel.

5. DADOS DE PAGAMENTO
A atualização de cartão de crédito, dados bancários ou chave Pix pode ser feita a \
qualquer momento pelo painel, em "Minha Conta > Pagamento". A alteração é efetivada \
no próximo ciclo de cobrança.

6. HISTÓRICO DE ALTERAÇÕES
Todas as alterações cadastrais ficam registradas no log de auditoria acessível ao \
time de CS pelo painel administrativo, com data, hora e IP de origem.
""",

    "integracoes_ativas.txt": """\
=== INTEGRAÇÕES ATIVAS — PLATAFORMA LEAPY ===

1. INTEGRAÇÃO COM SLACK
A Leapy oferece integração nativa com o Slack para notificações em tempo real. \
O cliente pode configurar alertas de novos chamados, atualizações de status e \
relatórios diários diretamente em canais específicos do Slack. \
Para ativar: Painel > Configurações > Integrações > Slack > Conectar Workspace.

2. INTEGRAÇÃO COM WHATSAPP (VIA API OFICIAL META)
A integração com WhatsApp permite envio de mensagens automáticas de boas-vindas, \
confirmações de agendamento e pesquisas de satisfação (NPS). O cliente precisa \
possuir uma conta verificada no WhatsApp Business API (Meta). \
Configuração: Painel > Integrações > WhatsApp > Inserir Token de Acesso.

3. INTEGRAÇÃO COM GOOGLE CALENDAR
Permite sincronizar agendamentos da plataforma Leapy com o Google Calendar dos \
atendentes. Reuniões e follow-ups são criados automaticamente. \
Ativação: Painel > Integrações > Google Calendar > Autorizar Conta Google.

4. INTEGRAÇÃO COM HUBSPOT CRM
Dados de clientes e histórico de interações podem ser sincronizados bidirecionalmente \
com o HubSpot CRM. Novos contatos criados na Leapy são automaticamente espelhados no HubSpot. \
Configuração: Painel > Integrações > HubSpot > Conectar via OAuth 2.0.

5. WEBHOOKS PERSONALIZADOS
Para integrações customizadas, a Leapy disponibiliza webhooks configuráveis que disparam \
eventos HTTP POST para URLs externas. Eventos suportados: novo_chamado, chamado_fechado, \
nps_recebido, pagamento_confirmado. \
Documentação técnica: https://docs.leapy.com.br/api/webhooks

6. LIMITES E SUPORTE
Cada plano possui um limite de integrações ativas simultâneas: Básico (2), Profissional (5), \
Enterprise (ilimitado). Para suporte técnico em integrações: integracoes@leapy.com.br.
""",

    "planos_precos.txt": """\
=== PLANOS E PREÇOS — LEAPY ===

1. PLANO BÁSICO — R$ 97/mês
Inclui: até 500 contatos, 2 integrações ativas, suporte por e-mail com resposta em até 48h, \
1 usuário administrador. Ideal para pequenas empresas e profissionais autônomos.

2. PLANO PROFISSIONAL — R$ 297/mês
Inclui: até 5.000 contatos, 5 integrações ativas, suporte prioritário com resposta em até 12h, \
até 5 usuários administradores, relatórios avançados e automações de fluxo. \
Desconto de 20% no pagamento anual (R$ 237,60/mês).

3. PLANO ENTERPRISE — Sob consulta
Inclui: contatos ilimitados, integrações ilimitadas, gerente de conta dedicado, SLA de 99,9%, \
suporte 24/7 com resposta em até 2h, onboarding personalizado e treinamento da equipe. \
Para cotação: comercial@leapy.com.br ou (11) 4002-8922.

4. PERÍODO DE TESTE
Todos os planos oferecem 14 dias de teste gratuito com acesso completo às funcionalidades. \
Não é necessário cadastrar cartão de crédito durante o trial. Após o período de teste, \
o cliente pode escolher o plano desejado ou a conta é automaticamente suspensa.

5. UPGRADE E DOWNGRADE
O cliente pode fazer upgrade de plano a qualquer momento, com cobrança proporcional. \
O downgrade só é efetivado no próximo ciclo de cobrança e está sujeito à perda de \
funcionalidades excedentes do plano inferior.

6. FORMAS DE PAGAMENTO
Aceitos: cartão de crédito (Visa, Mastercard, Elo), boleto bancário e Pix. \
Faturas são emitidas no 1º dia útil de cada mês com vencimento no dia 10.
""",
}


def generate_documents(target_dir: Path | None = None) -> list[str]:
    """
    Gera os documentos fictícios na pasta especificada.

    Returns:
        Lista com os nomes dos arquivos criados.
    """
    docs_path = target_dir or DOCS_DIR
    docs_path.mkdir(parents=True, exist_ok=True)

    created = []
    for filename, content in DOCUMENTS.items():
        filepath = docs_path / filename
        filepath.write_text(content, encoding="utf-8")
        created.append(filename)

    return created


if __name__ == "__main__":
    files = generate_documents()
    print(f"✅ {len(files)} documentos criados em '{DOCS_DIR}':")
    for f in files:
        print(f"   📄 {f}")
