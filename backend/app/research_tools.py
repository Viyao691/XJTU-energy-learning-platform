"""Read-only research tools. Only explicit table layouts are eligible for extraction."""
import re
import unicodedata
from decimal import Decimal
from .knowledge import sanitize_citation_markers

CODE = re.compile(r'(?<![a-z0-9])(?:CCP|CTM|CL|CK|CD|CE)\d+(?![a-z0-9])', re.I)


def query_text(question, history):
    if history and not CODE.search(question) and re.search("它|两者|上述|这几|这两|那么|呢", question):
        return history[-1].question + "\n" + question
    return question


def relevant(hits, query):
    # A conservative floor, not a calibrated probability. Explicit IDs must occur.
    codes = set(CODE.findall(query.upper()))
    return [h for h in hits if h.similarity >= 0.15 and (
        not codes or codes.intersection(CODE.findall(h.content.upper()))
    )]


def checked_answer(text, count):
    text = sanitize_citation_markers(text, count)
    if not any(f"[证据{i}]" in text for i in range(1, count + 1)):
        text += "\n\n本次回答未明确标注有效引用。下列候选材料仅供回查。"
    return text


def parameters(contexts):
    rows = []
    for c in contexts:
        if c.source_scope != "fulltext" or not c.page_number:
            continue
        text = " ".join(unicodedata.normalize("NFKC", c.excerpt).split())
        for table in re.finditer(r'(?i)\btable\s+(\d+)\b(.*?)(?=\btable\s+\d+|\bfigure\s+\d+|$)', text):
            block = table[2]
            header = CODE.split(block)[0].lower().replace(" ", "")
            if "specificheatcapacitysolid(j/kgk)" in header and "specificheatcapacityliquid(j/kgk)" in header:
                cols = [("比热容", p, "J/(kg·K)") for p in ("固相", "液相")]
            elif "thermalconductivitysolid(w/mk)" in header and "thermalconductivityliquid(w/mk)" in header:
                cols = [("导热系数", p, "W/(m·K)") for p in ("固相", "液相")]
            elif "meltingpoint(°c)density(kg/m3)latentheatoffusion(kj/kg)" in header:
                cols = [("熔点","","°C"),("密度","","kg/m³"),("潜热","","kJ/kg")]
            elif "heatcapacityratio(hrc)overallchargingefficiency" in header:
                cols = [("热容比","","1"),("总体充热效率","","%")]
            else:
                continue
            for match in CODE.finditer(block):
                cells = block[match.end():].split()
                values = cells[:len(cols)]
                if len(values) != len(cols) or not all(re.fullmatch(r'(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?', x) for x in values):
                    continue
                if len(cells)>len(cols) and re.match(r"[\d.,+-]",cells[len(cols)]):
                    continue
                for value, (name, phase, unit) in zip(values, cols):
                    rows.append(dict(material=match[0].upper(), property=name, phase=phase,
                                     value=float(value.replace(",","")), unit=unit, page=c.page_number,
                                     table=int(table[1]), evidence=c.citation_id))
    return rows


TOOLS = [
    {"type":"function","function":{"name":"inspect_table","description":"按材料代码读取已检索原表物性和效率",
     "parameters":{"type":"object","properties":{"material":{"type":"string"}},"required":["material"],"additionalProperties":False}}},
    {"type":"function","function":{"name":"compare_values","description":"比较相同论文同一表内两种材料的同一指标，计算前者减后者",
     "parameters":{"type":"object","properties":{k:{"type":"string"} for k in ("left","right","property","phase")},
                   "required":["left","right","property","phase"],"additionalProperties":False}}},
]


def execute(name, args, contexts):
    rows = parameters(contexts)
    if name == "inspect_table" and set(args) == {"material"}:
        return [r for r in rows if r["material"] == args["material"]][:16] or "未识别完整表头和数据行"
    if name == "compare_values" and set(args) == {"left","right","property","phase"}:
        pairs = []
        for key in ("left","right"):
            found = [r for r in rows if r["material"] == args[key] and
                     r["property"] == args["property"] and r["phase"] == args["phase"]]
            if len(found) != 1:
                return "缺少唯一对应的材料数据，请回查原表"
            pairs.append(found[0])
        a,b = pairs
        if a["evidence"] != b["evidence"] or a["table"] != b["table"]:
            return "不能跨来源直接相减"
        return dict(inputs=pairs, difference=str(Decimal(str(a["value"]))-Decimal(str(b["value"]))),
                    unit="百分点" if a["unit"] == "%" else a["unit"])
    return "工具或参数无效"

def research_answer(provider, question, contexts, emit, use_tools):
    from .providers import ModelProviderError
    import json
    messages, notes = [], []
    if provider.name not in {"deepseek", "openai_compatible", "zhipu"} or not hasattr(provider, "stream_research"):
        emit({"stage":"当前模型使用普通回答"})
        return provider.answer_question(question, contexts)
    if use_tools:
        summary = table_notes(contexts, question)
        if summary:
            emit({"tool":"原表参数（请复核）", "output":summary})
            notes.append(summary)
        for _ in range(2):
            emit({"stage":"正在选择核验工具"})
            try:
                calls = provider.plan_research(question, contexts, messages)
            except ModelProviderError:
                emit({"stage":"工具选择不可用，继续依据原文回答"})
                break
            if not calls:
                break
            if not isinstance(calls, list) or len(calls)>3:
                break
            messages.append({"role":"assistant","content":None,"tool_calls":calls})
            for call in calls:
                try:
                    name = call["function"]["name"]
                    args = json.loads(call["function"]["arguments"])
                    call_id = call["id"]
                    if not isinstance(args,dict) or not all(isinstance(v,str) for v in args.values()):
                        raise ValueError()
                    output = execute(name,args,contexts)
                except (KeyError,TypeError,ValueError):
                    raise ModelProviderError("工具参数无效，请关闭工具后重试。") from None
                label = {"inspect_table":"原表参数","compare_values":"差值计算"}.get(name,"未授权工具")
                body = json.dumps(output,ensure_ascii=False)
                if isinstance(output, dict):
                    display = f"{args['left']} − {args['right']} = {output['difference']} {output['unit']}"
                elif isinstance(output, list):
                    display = table_notes(contexts, args["material"])
                else:
                    display = str(output)
                emit({"tool":label, "output":display})
                messages.append({"role":"tool","tool_call_id":call_id,"content":body})
                notes.append(label+body)
    emit({"stage":"正在生成回答"})
    return provider.stream_research(question, contexts, "\n".join(notes), emit)


def rerank(hits, question):
    """Boost exact tokens and tabular evidence without changing reported cosine scores."""
    terms = set(re.findall("[a-z0-9]+", question.lower()))

    def score(hit):
        words = set(re.findall("[a-z0-9]+", hit.content.lower()))
        overlap = len(words & terms) / max(len(terms), 1)
        table = bool(re.search(r"(?i)table\s*\d", hit.content))
        return hit.similarity + 0.25 * overlap + 0.09 * table

    return sorted(hits, key=score, reverse=True)


def table_notes(contexts, question):
    """Expose auditable cells, without claiming that the generated prose is verified."""
    codes = set(CODE.findall(question.upper()))
    matches = [row for row in parameters(contexts) if row["material"] in codes]
    if not matches:
        return ""
    lines = []
    for row in matches[:16]:
        lines.append("{material} {phase}{property} {value:g} {unit} （第 {page} 页表 {table}）[证据{evidence}]".format(**row))
    return "\n".join(lines)

