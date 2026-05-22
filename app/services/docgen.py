import re
from docxtpl import DocxTemplate

def render_docx(template_path:str, out_path:str, context:dict)->list[str]:
    doc=DocxTemplate(template_path)
    doc.render(context)
    doc.save(out_path)
    leftovers=[]
    t="\n".join([p.text for p in __import__('docx').Document(out_path).paragraphs])
    leftovers.extend(re.findall(r"\{\{[^}]+\}\}", t))
    return sorted(set(leftovers))
