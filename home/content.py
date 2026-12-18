"""Conteúdo institucional da página inicial.

Fonte: currículo e relato de vida de Victor Alexandre Berselli (dez/2026).
As experiências estão em ordem cronológica decrescente (mais recente primeiro).
"""

from datetime import date

LINKEDIN_URL = 'https://www.linkedin.com/in/victorberselli/'

EXPERIENCES = [
    {
        'role': 'Analista de Tecnologia',
        'company': 'Prefeitura de Cuiabá',
        'sector': 'Serviço público',
        'start': date(2026, 11, 23),
        'end': None,
        'summary': (
            'Novo capítulo: servidor público, com o desafio de ser o mais novo '
            'funcionário do cidadão cuiabano.'
        ),
        'highlights': [
            'Aprovado em 4º lugar no concurso público da Prefeitura de Cuiabá '
            'de 2022.',
            'Convocação publicada em 2026 e posse em 23/11/2026.',
        ],
        'tags': ['Serviço público', 'Tecnologia da Informação'],
    },
    {
        'role': 'Analista de Sistemas · Desenvolvedor',
        'company': 'EMAL – Empresa de Mineração Aripuanã LTDA.',
        'sector': 'Mineração',
        'start': date(2024, 10, 2),
        'end': date(2026, 11, 10),
        'summary': (
            'Mais perto da gestão, conectando tecnologia aos processos de '
            'negócio da mineradora.'
        ),
        'highlights': [
            'Levantamento de requisitos e análise de processos com modelagem BPMN.',
            'Formulários, regras de negócio e consultas SQL que alimentam os '
            'workflows na plataforma SoftExpert.',
            'Relatórios customizados para o ERP SGA da Minerion.',
        ],
        'tags': ['BPMN', 'SoftExpert', 'SQL', 'ERP Minerion'],
    },
    {
        'role': 'Analista de Sistemas Pleno',
        'company': 'Grupo Delta Energia',
        'sector': 'Indústria · Biodiesel',
        'start': date(2021, 2, 9),
        'end': date(2023, 10, 2),
        'summary': (
            'Responsável pela Tecnologia da Informação da planta fabril de '
            'biodiesel em Cuiabá-MT.'
        ),
        'highlights': [
            'Levantamento de demandas de software e hardware e gestão de '
            'prestadores de serviço terceirizados.',
            'Administração de Windows Server, Active Directory, DHCP, SQL Server '
            'e Print Server.',
            'Suporte N1 em SAP Business One e parametrização de controle de '
            'acesso (Servcom, DMPAccess).',
            'Extração de dados para tomadores de decisão, rotinas de backup e '
            'garantia de segurança e integridade das informações.',
        ],
        'tags': ['Windows Server', 'AD', 'SQL Server', 'SAP B1', 'Backup'],
    },
    {
        'role': 'Analista de Suporte Técnico de TI',
        'company': 'RMC – Rede Mato-grossense de Comunicação (TVCA)',
        'sector': 'Comunicação',
        'start': date(2017, 5, 22),
        'end': date(2020, 3, 9),
        'summary': (
            'Sustentação de sistemas corporativos e da infraestrutura que '
            'suporta a operação da emissora.'
        ),
        'highlights': [
            'SQL (DDL e DML) e manutenção de bases de dados de sistemas distintos.',
            'Sustentação de ambientes Linux/Unix: diretórios, permissões, '
            'espaço em disco e processamento.',
            'ERP Logix (TOTVS) e integração Logix/Pulsar: usuários, grupos e '
            'apoio aos processos de compras, faturamento e contabilidade.',
            'HCM Senior: gestão de acessos, processos de pessoas e integração '
            'de controle de acesso.',
        ],
        'tags': ['SQL', 'Linux', 'TOTVS Logix', 'Senior HCM'],
    },
    {
        'role': 'Analista de Suporte Técnico',
        'company': 'RMC – Rede Mato-grossense de Comunicação (TVCA)',
        'sector': 'Broadcast',
        'start': date(2013, 1, 2),
        'end': date(2017, 5, 19),
        'summary': (
            'Engenharia de TV: do estúdio ao satélite, levando o sinal a todo '
            'o estado de Mato Grosso.'
        ),
        'highlights': [
            'Sistemas de áudio e vídeo para broadcast: ilhas de edição, estúdio '
            'e play-out (máster), além da monitoração (NOC).',
            'Implantação do ISDB-Tb (TV digital) e manutenção de repetidoras em '
            '114 municípios de MT.',
            'Sistemas supervisórios e de telecomando TSDA, cabos e guias de RF, '
            'sistemas irradiantes e rádio enlace.',
            'Uplink em Banda C nos satélites C1, C2 e C3 (Embratel) e Amazonas '
            '(Hispamar).',
        ],
        'tags': ['Broadcast', 'ISDB-Tb', 'RF', 'Satélite', 'NOC'],
    },
    {
        'role': 'Analista de Suporte Técnico',
        'company': 'Hprint Reprografia e Automação',
        'sector': 'Automação de escritório',
        'start': date(2011, 1, 24),
        'end': date(2012, 12, 26),
        'summary': 'Primeiro passo no mercado de TI, logo após a formação técnica.',
        'highlights': [
            'Manutenção de impressoras Xerox, Kyocera, Lexmark e Canon de '
            'pequeno, médio e grande porte.',
            'Implantação de sistema de bilhetagem e de gestão eletrônica de '
            'documentos (GED) com Apache Tomcat e MySQL.',
        ],
        'tags': ['Hardware', 'Tomcat', 'MySQL', 'GED'],
    },
]

EDUCATION = [
    {
        'title': 'Pós-graduação em Redes e Computação Distribuída',
        'institution': 'IFMT',
        'status': 'Concluída',
        'note': 'Pesquisa sobre blockchain e mecanismos de consenso na '
                'distribuição de medicamentos e processos públicos.',
    },
    {
        'title': 'Pós-graduação em Ciência de Dados Aplicada à Inteligência de Negócio',
        'institution': 'FATEC SENAI',
        'status': 'Concluída',
        'note': '',
    },
    {
        'title': 'Tecnologia em Análise e Desenvolvimento de Sistemas',
        'institution': 'UNIVAG',
        'status': 'Concluída',
        'note': '',
    },
    {
        'title': 'Técnico em Telecomunicações',
        'institution': 'IFMT (antigo CEFET)',
        'status': 'Concluído',
        'note': 'Onde, como bolsista no setor de tecnologia, descobri a profissão.',
    },
]

SKILLS = [
    {
        'group': 'Processos e sistemas',
        'items': ['Levantamento de requisitos', 'BPMN', 'SoftExpert', 'ERP Minerion',
                  'TOTVS Logix', 'Senior HCM', 'SAP Business One'],
    },
    {
        'group': 'Dados',
        'items': ['SQL', 'SQL Server', 'Oracle (SQL e PL/SQL)', 'PostgreSQL',
                  'MySQL', 'Business Intelligence'],
    },
    {
        'group': 'Infraestrutura',
        'items': ['Windows Server', 'Active Directory', 'Linux/Unix', 'Proxmox',
                  'Hyper-V', 'Docker', 'Kubernetes', 'Backup e restauração'],
    },
    {
        'group': 'Telecom e broadcast',
        'items': ['ISDB-Tb', 'Radiofrequência', 'Rádio enlace',
                  'Uplink em Banda C', 'NOC'],
    },
]


def _month_label(value):
    months = ['jan', 'fev', 'mar', 'abr', 'mai', 'jun',
              'jul', 'ago', 'set', 'out', 'nov', 'dez']
    return f'{months[value.month - 1]}/{value.year}'


def _duration_label(start, end):
    months = (end.year - start.year) * 12 + (end.month - start.month)
    if end.day < start.day:
        months -= 1
    months = max(months, 1)
    years, rest = divmod(months, 12)
    parts = []
    if years:
        parts.append(f'{years} ano' + ('s' if years > 1 else ''))
    if rest:
        parts.append(f'{rest} ' + ('meses' if rest > 1 else 'mês'))
    return ' e '.join(parts)


def timeline(today=None):
    """Experiências com rótulos de período prontos para exibição."""
    today = today or date.today()
    items = []
    for experience in EXPERIENCES:
        end = experience['end']
        items.append({
            **experience,
            'current': end is None,
            'period': f"{_month_label(experience['start'])} – "
                      f"{_month_label(end) if end else 'atual'}",
            'duration': _duration_label(experience['start'], end or today),
        })
    return items


def career_years(today=None):
    today = today or date.today()
    first = min(experience['start'] for experience in EXPERIENCES)
    return today.year - first.year - ((today.month, today.day) < (first.month, first.day))


# Fotos do carrossel do topo, em ordem cronológica: (arquivo, legenda, ano).
# Os arquivos ficam em home/static/home/fotos/. Para remover uma foto, apague
# a linha e o arquivo; não é preciso renumerar as demais.
_PHOTOS = [
    ('02.webp', 'Encontro com jogadoras da Seleção Brasileira de futebol', '2015'),
    ('03.webp', 'Torres de transmissão ao entardecer', ''),
    ('04.webp', 'Na estrutura de uma antena parabólica de grande porte', ''),
    ('05.webp', 'Unidade móvel de transmissão via satélite', ''),
    ('06.webp', 'Torre de transmissão iluminada à noite', ''),
    ('07.webp', 'Analisador de espectro medindo um sinal em 2,25 GHz', '2017'),
    ('08.webp', 'Rack de áudio e vídeo em cabine de transmissão', '2017'),
    ('09.webp', 'Estúdio montado para uma transmissão esportiva', '2017'),
    ('10.webp', 'Cabine de transmissão de futebol no estádio', '2017'),
    ('11.webp', 'Crachá de Analista de Suporte Técnico de TI', '2017'),
    ('12.webp', 'No alto de uma torre, com equipamento de segurança', '2019'),
    ('13.webp', 'Selfie no topo de uma torre', '2019'),
    ('14.webp', 'Equipe trabalhando em uma torre de telecomunicações', '2019'),
    ('15.webp', 'Antenas no alto de um prédio com vista de Cuiabá', '2019'),
    ('16.webp', 'Antena de enlace sobre veículo de transmissão', '2019'),
    ('17.webp', 'Manutenção de equipamentos com a equipe', '2019'),
    ('18.webp', 'Organização de rack de rede', '2020'),
    ('19.webp', 'Planta industrial de biodiesel', '2022'),
    ('20.webp', 'Planta industrial ao pôr do sol', '2022'),
    ('21.webp', 'Placa eletrônica em manutenção', '2023'),
    ('22.webp', 'Arquitetura de dados desenhada no quadro', '2023'),
    ('23.webp', 'Centro de operações com painéis de monitoramento', '2024'),
    ('24.webp', 'Correia transportadora na mineração', '2024'),
    ('25.webp', 'Fusão de fibra óptica e conversor de mídia', '2024'),
    ('26.webp', 'Terminais de pesagem da britagem', '2025'),
    ('27.webp', 'Placa de vídeo desmontada para manutenção', '2026'),
]

PHOTOS = [
    {'file': f'home/fotos/{name}', 'caption': caption, 'year': year}
    for name, caption, year in _PHOTOS
]
