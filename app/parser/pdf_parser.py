import fitz
import pdfplumber
import pytesseract
from PIL import Image
import io
import re
from typing import List
from app.schemas.parser import ParsedNode

class PDFParser:
    def __init__(self, file_path: str):
        self.file_path = file_path
        
    def parse(self) -> List[ParsedNode]:
        nodes = []
        doc = fitz.open(self.file_path)
        
        font_sizes = self._get_font_sizes(doc)
        if not font_sizes:
            return self._fallback_ocr_parse(doc)
            
        base_font_size = self._get_base_font_size(font_sizes)
        
        order_index = 0
        with pdfplumber.open(self.file_path) as plumber_doc:
            for page_num in range(len(doc)):
                page = doc.load_page(page_num)
                plumber_page = plumber_doc.pages[page_num]
                
                tables = plumber_page.extract_tables()
                
                blocks = page.get_text("dict")["blocks"]
                for b in blocks:
                    if b['type'] == 0:
                        text = ""
                        max_size = 0
                        for l in b["lines"]:
                            for s in l["spans"]:
                                text += s["text"] + " "
                                if s["size"] > max_size:
                                    max_size = s["size"]
                        
                        text = text.strip()
                        if not text:
                            continue
                            
                        node_type = "paragraph"
                        level = None
                        
                        if max_size > base_font_size + 1:
                            node_type = "heading"
                            level = self._calculate_heading_level(max_size, font_sizes)
                        elif self._is_list_item(text):
                            node_type = "list"
                            
                        nodes.append(ParsedNode(
                            node_type=node_type,
                            content=text,
                            level=level,
                            order_index=order_index,
                            metadata={"page": page_num + 1, "font_size": max_size}
                        ))
                        order_index += 1
                        
                for t in tables:
                    if t:
                        table_text = "\n".join([" | ".join([str(c) if c else "" for c in row]) for row in t])
                        nodes.append(ParsedNode(
                            node_type="table",
                            content=table_text,
                            order_index=order_index,
                            metadata={"page": page_num + 1}
                        ))
                        order_index += 1

        return nodes

    def _get_font_sizes(self, doc) -> dict:
        fonts = {}
        for page in doc:
            blocks = page.get_text("dict")["blocks"]
            for b in blocks:
                if b.get('type') == 0:
                    for l in b.get("lines", []):
                        for s in l.get("spans", []):
                            size = round(s["size"])
                            fonts[size] = fonts.get(size, 0) + len(s["text"].strip())
        return fonts
        
    def _get_base_font_size(self, font_sizes: dict) -> int:
        if not font_sizes:
            return 12
        return max(font_sizes.items(), key=lambda x: x[1])[0]
        
    def _calculate_heading_level(self, size: float, font_sizes: dict) -> int:
        sizes = sorted([s for s, count in font_sizes.items() if count > 20], reverse=True)
        for i, s in enumerate(sizes):
            if round(size) >= s:
                return i + 1
        return 1

    def _is_list_item(self, text: str) -> bool:
        return bool(re.match(r'^(\d+\.|[a-zA-Z]\.|[IVX]+\.|-|\u2022)\s', text.strip()))

    def _fallback_ocr_parse(self, doc) -> List[ParsedNode]:
        nodes = []
        order_index = 0
        for page_num in range(len(doc)):
            page = doc.load_page(page_num)
            pix = page.get_pixmap()
            img = Image.open(io.BytesIO(pix.tobytes()))
            text = pytesseract.image_to_string(img)
            if text.strip():
                nodes.append(ParsedNode(
                    node_type="paragraph",
                    content=text.strip(),
                    order_index=order_index,
                    metadata={"ocr": True, "page": page_num + 1}
                ))
                order_index += 1
        return nodes
