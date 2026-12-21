# Schémas « Qui fait quoi » de l'Union européenne et de l'ONU (même style que les schémas des pays, c_pouvoirs.py)
from html import escape as _esc


def _base(W, H):
    return ['<svg viewBox="0 0 %d %d" xmlns="http://www.w3.org/2000/svg" font-family="Helvetica Neue,Helvetica,Arial,sans-serif">' % (W, H),
            '<defs><marker id="pa" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 10 5 0 10z" fill="#192940"/></marker>'
            '<marker id="pr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 10 5 0 10z" fill="#a3342a"/></marker></defs>']


def _tools(o):
    def box(x, y, w, h, l1, l2, dark=False, gold=False):
        fill = "#192940" if dark else ("#f6efe1" if gold else "#fff")
        stroke = "#c9a96e" if gold else "#192940"
        c1 = "#f3efe6" if dark else "#0e0e0e"
        c2 = "#c9cfd9" if dark else "#4b5462"
        o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="{fill}" stroke="{stroke}"/>'
                 f'<text x="{x + w / 2}" y="{y + 27}" text-anchor="middle" font-weight="700" font-size="15" fill="{c1}">{_esc(l1)}</text>'
                 f'<text x="{x + w / 2}" y="{y + 47}" text-anchor="middle" font-size="12.5" fill="{c2}">{_esc(l2)}</text>')

    def arrow(d, red=False, dash=False, both=False):
        col = "#a3342a" if red else "#192940"
        mk = "pr" if red else "pa"
        o.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="2"{" stroke-dasharray=\"6 4\"" if dash else ""} marker-end="url(#{mk})"{f" marker-start=\"url(#{mk})\"" if both else ""}/>')

    def label(x, y, lines, red=False, anchor="start"):
        col = "#a3342a" if red else "#192940"
        for i, ln in enumerate(lines):
            o.append(f'<text x="{x}" y="{y + 16 * i}" font-size="12.5" fill="{col}" text-anchor="{anchor}">{_esc(ln)}</text>')
    return box, arrow, label


def svg_eu(r):
    L = lambda fr, en: r.t((fr, en))
    o = _base(960, 450)
    box, arrow, label = _tools(o)
    box(110, 16, 310, 56, L("Les gouvernements des 27", "The 27 national governments"), L("issus des élections nationales", "chosen through national elections"), gold=True)
    box(600, 16, 300, 56, L("Les citoyens européens", "EU citizens"), L("votent dans leur pays", "vote in their own country"), gold=True)
    box(20, 150, 260, 64, L("Conseil européen", "European Council"), L("chefs d'État ou de gouvernement", "heads of state or government"), dark=True)
    box(350, 150, 260, 64, L("Conseil de l'UE", "Council of the EU"), L("un ministre par pays", "one minister per country"))
    box(680, 150, 260, 64, L("Parlement européen", "European Parliament"), L("720 députés, élus pour cinq ans", "720 MEPs, elected for five years"))
    box(350, 320, 260, 64, L("Commission européenne", "European Commission"), L("27 commissaires, un par pays", "27 commissioners, one per country"), dark=True)
    box(20, 320, 260, 64, L("Cour de justice de l'UE", "Court of Justice of the EU"), L("fait respecter le droit de l'UE", "upholds EU law"))
    arrow("M200 72 L160 148")
    label(40, 104, [L("leurs chefs y siègent", "their leaders sit there")])
    arrow("M340 72 L460 148")
    label(408, 104, [L("leurs ministres y siègent", "their ministers sit there")])
    arrow("M750 72 L800 148")
    label(786, 110, [L("élisent", "elect")])
    arrow("M612 182 L678 182", both=True)
    label(618, 124, [L("votent les lois", "pass laws"), L("ensemble", "together")])
    arrow("M480 318 L480 216")
    label(490, 262, [L("propose les lois", "proposes laws")])
    arrow("M230 216 C260 280 300 320 348 336")
    label(30, 248, [L("propose le président", "nominates the President"), L("de la Commission", "of the Commission")])
    arrow("M700 216 L612 330")
    label(694, 288, [L("élit le président,", "elects the President,"), L("approuve le collège", "approves the College")])
    arrow("M840 216 C840 390 720 400 612 372", red=True)
    label(640, 420, [L("peut la renverser (motion de censure)", "can dismiss it (motion of censure)")], red=True)
    o.append("</svg>")
    return "".join(o)


def svg_un(r):
    L = lambda fr, en: r.t((fr, en))
    o = _base(960, 430)
    box, arrow, label = _tools(o)
    box(330, 16, 300, 56, L("Les 193 États membres", "The 193 member states"), L("une voix chacun", "one vote each"), gold=True)
    box(20, 160, 280, 64, L("Assemblée générale", "General Assembly"), L("tous les États membres", "all member states"), dark=True)
    box(350, 160, 260, 64, L("Conseil de sécurité", "Security Council"), L("15 membres, dont 5 avec un veto", "15 members, 5 with a veto"), dark=True)
    box(680, 160, 260, 64, L("Cour internationale de justice", "International Court of Justice"), L("15 juges élus pour neuf ans", "15 judges elected for nine years"))
    box(20, 340, 280, 64, L("Conseil économique et social", "Economic and Social Council"), L("54 États élus pour trois ans", "54 states elected for three years"))
    box(350, 340, 260, 64, L("Secrétaire général", "Secretary-General"), L("dirige le Secrétariat, cinq ans", "heads the Secretariat, five years"))
    arrow("M400 72 L180 158")
    label(214, 104, [L("y siègent tous", "all sit there")])
    arrow("M302 192 L348 192")
    label(306, 128, [L("élit 10 des", "elects 10 of"), L("15 membres", "the 15 members")])
    arrow("M110 226 L110 338")
    label(120, 300, [L("élit les 54 membres", "elects the 54 members")])
    arrow("M250 226 C300 290 330 320 348 350")
    label(326, 292, [L("nomme", "appoints")])
    arrow("M560 226 L560 338")
    label(570, 284, [L("recommande", "recommends"), L("un candidat", "a candidate")])
    arrow("M612 192 L678 192")
    label(690, 254, [L("élit les juges, en même", "elects the judges, at the same"), L("temps que l'Assemblée", "time as the Assembly")])
    o.append("</svg>")
    return "".join(o)


def fig(r, slug):
    if slug == "eu":
        s = svg_eu(r)
        aria = r.t(("Schéma des institutions de l'UE : les citoyens élisent le Parlement européen ; les gouvernements siègent au Conseil européen et au Conseil de l'UE ; la Commission propose les lois, que le Parlement et le Conseil votent ensemble ; le Conseil européen propose le président de la Commission, que le Parlement élit et peut renverser ; la Cour de justice fait respecter le droit de l'UE.",
                    "Diagram of the EU institutions: citizens elect the European Parliament; governments sit in the European Council and the Council of the EU; the Commission proposes laws, which Parliament and the Council pass together; the European Council nominates the Commission President, whom Parliament elects and can dismiss; the Court of Justice upholds EU law."))
        note = r.t(("Schéma simplifié des sept institutions prévues par les traités ; la Banque centrale européenne et la Cour des comptes n'y figurent pas. Source : traité sur l'Union européenne, articles 13 à 19.",
                    "Simplified diagram of the institutions set up by the treaties; the European Central Bank and the Court of Auditors are not shown. Source: Treaty on European Union, Articles 13 to 19."))
    elif slug == "un":
        s = svg_un(r)
        aria = r.t(("Schéma des organes de l'ONU : les 193 États siègent à l'Assemblée générale ; elle élit 10 des 15 membres du Conseil de sécurité et les 54 membres du Conseil économique et social ; elle nomme le Secrétaire général sur recommandation du Conseil de sécurité ; les deux élisent les juges de la Cour internationale de justice.",
                    "Diagram of the UN organs: the 193 states sit in the General Assembly; it elects 10 of the 15 Security Council members and the 54 members of the Economic and Social Council; it appoints the Secretary-General on the Security Council's recommendation; both elect the judges of the International Court of Justice."))
        note = r.t(("Schéma simplifié des organes principaux. Le Conseil de tutelle, sixième organe, est en sommeil depuis 1994. Source : Charte des Nations unies, articles 7, 18, 23, 61, 97 ; Statut de la Cour, article 8.",
                    "Simplified diagram of the principal organs. The Trusteeship Council, the sixth organ, has been dormant since 1994. Source: Charter of the United Nations, Articles 7, 18, 23, 61, 97; Statute of the Court, Article 8."))
    else:
        return ""
    return (f'<h3 class="sub" id="instances">{r.t(("Instances internes", "Internal bodies"))}</h3>'
            f'<div class="fig" role="img" aria-label="{_esc(aria)}">{s}</div>'
            f'<p class="fig-n">{_esc(note)}</p>')
