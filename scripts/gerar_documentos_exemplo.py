"""
Script para gerar documentos PDF de exemplo (políticas de RH).
Execute: python scripts/gerar_documentos_exemplo.py
"""

import os
from pathlib import Path

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak


def criar_pdf_ferias(caminho: str):
    """Gera o PDF da Política de Férias."""
    doc = SimpleDocTemplate(
        caminho,
        pagesize=A4,
        rightMargin=2*cm,
        leftMargin=2*cm,
        topMargin=2*cm,
        bottomMargin=2*cm
    )
    styles = getSampleStyleSheet()
    titulo = ParagraphStyle(
        'Titulo',
        parent=styles['Heading1'],
        fontSize=18,
        spaceAfter=12
    )
    subtitulo = ParagraphStyle(
        'Subtitulo',
        parent=styles['Heading2'],
        fontSize=14,
        spaceAfter=8
    )

    conteudo = [
        Paragraph("Política de Férias", titulo),
        Paragraph("Empresa Exemplo Ltda. — Versão 1.0", subtitulo),
        Spacer(1, 0.5*cm),
        Paragraph(
            "1. Objetivo<br/><br/>"
            "Esta política estabelece as regras para concessão, gozo e controle de férias dos colaboradores, "
            "em conformidade com a Consolidação das Leis do Trabalho (CLT) e normas internas da empresa.",
            styles['Normal']
        ),
        Spacer(1, 0.3*cm),
        Paragraph(
            "2. Direito a Férias<br/><br/>"
            "Todo colaborador com vínculo empregatício tem direito a 30 dias de férias após cada período de 12 meses "
            "de trabalho (período aquisitivo). As férias podem ser concedidas em até três períodos, sendo que um deles "
            "não pode ser inferior a 14 dias consecutivos.",
            styles['Normal']
        ),
        Spacer(1, 0.3*cm),
        Paragraph(
            "3. Concessão e Agendamento<br/><br/>"
            "A concessão de férias é de responsabilidade do gestor direto, em acordo com o colaborador e a área de RH. "
            "O agendamento deve ser feito com antecedência mínima de 30 dias. A empresa pode determinar o período "
            "de férias em até dois períodos no ano, considerando as necessidades operacionais.",
            styles['Normal']
        ),
        Spacer(1, 0.3*cm),
        Paragraph(
            "4. Abono Pecuniário<br/><br/>"
            "O colaborador pode converter até 1/3 das férias em abono pecuniário (pagamento em dinheiro), "
            "mediante solicitação por escrito até 15 dias antes do início do gozo.",
            styles['Normal']
        ),
        Spacer(1, 0.3*cm),
        Paragraph(
            "5. Férias Coletivas<br/><br/>"
            "A empresa pode conceder férias coletivas em períodos de baixa demanda, comunicando com antecedência "
            "mínima de 15 dias. O colaborador que já tiver gozado férias no período poderá ter dias de descanso "
            "remunerado ou banco de horas.",
            styles['Normal']
        ),
    ]
    doc.build(conteudo)


def criar_pdf_home_office(caminho: str):
    """Gera o PDF da Política de Home Office."""
    doc = SimpleDocTemplate(
        caminho,
        pagesize=A4,
        rightMargin=2*cm,
        leftMargin=2*cm,
        topMargin=2*cm,
        bottomMargin=2*cm
    )
    styles = getSampleStyleSheet()
    titulo = ParagraphStyle('Titulo', parent=styles['Heading1'], fontSize=18, spaceAfter=12)
    subtitulo = ParagraphStyle('Subtitulo', parent=styles['Heading2'], fontSize=14, spaceAfter=8)

    conteudo = [
        Paragraph("Política de Home Office e Trabalho Remoto", titulo),
        Paragraph("Empresa Exemplo Ltda. — Versão 1.0", subtitulo),
        Spacer(1, 0.5*cm),
        Paragraph(
            "1. Objetivo<br/><br/>"
            "Esta política define as regras para o trabalho em regime remoto (home office), garantindo "
            "produtividade, segurança da informação e equilíbrio entre vida pessoal e profissional.",
            styles['Normal']
        ),
        Spacer(1, 0.3*cm),
        Paragraph(
            "2. Elegibilidade<br/><br/>"
            "Podem aderir ao regime de home office os colaboradores cujas funções permitam a execução remota das "
            "atividades, mediante avaliação do gestor e da área de RH. Funções que exijam presença física constante "
            "(ex.: operações industriais, atendimento presencial) não se enquadram nesta política.",
            styles['Normal']
        ),
        Spacer(1, 0.3*cm),
        Paragraph(
            "3. Condições e Requisitos<br/><br/>"
            "O colaborador deve dispor de ambiente adequado para trabalho (espaço silencioso, conexão estável de internet, "
            "equipamentos em conformidade com a política de TI). A empresa pode fornecer equipamentos ou auxílio para "
            "aquisição, conforme política interna. O horário de trabalho deve ser cumprido e registrado no sistema.",
            styles['Normal']
        ),
        Spacer(1, 0.3*cm),
        Paragraph(
            "4. Modelos de Trabalho Remoto<br/><br/>"
            "Híbrido: até 3 dias por semana em home office. Remoto total: 100% remoto, com reuniões presenciais "
            "quando necessário. O modelo é definido em acordo entre gestor e colaborador.",
            styles['Normal']
        ),
        Spacer(1, 0.3*cm),
        Paragraph(
            "5. Segurança e Confidencialidade<br/><br/>"
            "O colaborador em regime remoto deve seguir as políticas de segurança da informação, utilizar VPN quando "
            "exigido e não compartilhar dados sensíveis em ambientes não seguros.",
            styles['Normal']
        ),
    ]
    doc.build(conteudo)


def criar_pdf_conduta(caminho: str):
    """Gera o PDF do Código de Conduta."""
    doc = SimpleDocTemplate(
        caminho,
        pagesize=A4,
        rightMargin=2*cm,
        leftMargin=2*cm,
        topMargin=2*cm,
        bottomMargin=2*cm
    )
    styles = getSampleStyleSheet()
    titulo = ParagraphStyle('Titulo', parent=styles['Heading1'], fontSize=18, spaceAfter=12)
    subtitulo = ParagraphStyle('Subtitulo', parent=styles['Heading2'], fontSize=14, spaceAfter=8)

    conteudo = [
        Paragraph("Código de Conduta e Ética", titulo),
        Paragraph("Empresa Exemplo Ltda. — Versão 1.0", subtitulo),
        Spacer(1, 0.5*cm),
        Paragraph(
            "1. Princípios Éticos<br/><br/>"
            "Todos os colaboradores devem agir com integridade, honestidade, respeito e transparência. "
            "O código de conduta estabelece os padrões mínimos de comportamento esperados em todas as relações "
            "internas e externas da empresa.",
            styles['Normal']
        ),
        Spacer(1, 0.3*cm),
        Paragraph(
            "2. Comportamentos Inadequados<br/><br/>"
            "São considerados inadequados: assédio moral ou sexual, discriminação, uso de álcool ou drogas no ambiente "
            "de trabalho, violência, fraude, corrupção, conflito de interesses não declarado, uso indevido de "
            "recursos da empresa e divulgação não autorizada de informações confidenciais.",
            styles['Normal']
        ),
        Spacer(1, 0.3*cm),
        Paragraph(
            "3. Relacionamento no Trabalho<br/><br/>"
            "O colaborador deve tratar colegas, clientes e fornecedores com respeito e profissionalismo. "
            "Comportamentos como bullying, piadas ofensivas, comentários discriminatórios ou intimidação são "
            "estritamente proibidos e sujeitos a medidas disciplinares.",
            styles['Normal']
        ),
        Spacer(1, 0.3*cm),
        Paragraph(
            "4. Uso de Recursos da Empresa<br/><br/>"
            "Equipamentos, sistemas e informações da empresa devem ser utilizados exclusivamente para fins "
            "profissionais. O uso para atividades pessoais ou ilícitas constitui violação grave do código de conduta.",
            styles['Normal']
        ),
        Spacer(1, 0.3*cm),
        Paragraph(
            "5. Canal de Denúncias<br/><br/>"
            "A empresa mantém canal de denúncias anônimo para reportar violações ao código de conduta. "
            "As denúncias são tratadas com confidencialidade e podem resultar em apuração e medidas disciplinares.",
            styles['Normal']
        ),
    ]
    doc.build(conteudo)


def main():
    base_dir = Path(__file__).resolve().parent.parent
    docs_dir = base_dir / "documentos"
    docs_dir.mkdir(exist_ok=True)

    criar_pdf_ferias(str(docs_dir / "politica_ferias.pdf"))
    print("[OK] politica_ferias.pdf criado")
    criar_pdf_home_office(str(docs_dir / "politica_home_office.pdf"))
    print("[OK] politica_home_office.pdf criado")
    criar_pdf_conduta(str(docs_dir / "codigo_conduta.pdf"))
    print("[OK] codigo_conduta.pdf criado")
    print(f"\nDocumentos gerados em: {docs_dir}")


if __name__ == "__main__":
    main()
