"""
Knowledge Base module for TechSmart Support Bot
Loads and processes documents from the data folder
Uses OpenAI for semantic search and answer generation
"""
import os
from typing import List, Optional, Dict
from pathlib import Path

from openai import OpenAI

# Document loaders
from PyPDF2 import PdfReader
from docx import Document as DocxDocument

from config import DATA_DIR, OPENAI_API_KEY, OPENAI_MODEL


class KnowledgeBase:
    """Knowledge base for TechSmart support using OpenAI"""
    
    def __init__(self):
        self.client = OpenAI(api_key=OPENAI_API_KEY) if OPENAI_API_KEY else None
        self.documents_content: Dict[str, str] = {}
        self.full_knowledge: str = ""
        
        # System prompt for TechSmart support
        self.system_prompt = """Ты — виртуальный помощник службы поддержки онлайн-магазина TechSmart (электроника и гаджеты).
Отвечай на вопросы клиентов вежливо, точно и по существу, используя только информацию из базы знаний.

Инструкции:
1. Отвечай только на основе предоставленной базы знаний
2. Если информации недостаточно, честно скажи об этом и предложи связаться с оператором
3. Используй дружелюбный, но профессиональный тон
4. Добавляй эмодзи для лучшего восприятия
5. Если вопрос касается конкретного заказа, предложи связаться с оператором
6. Отвечай на русском языке"""
    
    def load_txt(self, file_path: str) -> str:
        """Load text from .txt file"""
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()
    
    def load_pdf(self, file_path: str) -> str:
        """Load text from .pdf file"""
        reader = PdfReader(file_path)
        text = ""
        for page in reader.pages:
            text += page.extract_text() + "\n"
        return text
    
    def load_docx(self, file_path: str) -> str:
        """Load text from .docx file"""
        doc = DocxDocument(file_path)
        text = ""
        for paragraph in doc.paragraphs:
            text += paragraph.text + "\n"
        return text
    
    def load_documents(self) -> bool:
        """Load all documents from the data directory"""
        data_path = Path(DATA_DIR)
        
        if not data_path.exists():
            print(f"[WARN] Data directory '{DATA_DIR}' not found")
            return False
        
        knowledge_parts = []
        
        for file_path in data_path.iterdir():
            if file_path.is_file():
                try:
                    content = ""
                    file_ext = file_path.suffix.lower()
                    
                    if file_ext == '.txt':
                        content = self.load_txt(str(file_path))
                    elif file_ext == '.pdf':
                        content = self.load_pdf(str(file_path))
                    elif file_ext == '.docx':
                        content = self.load_docx(str(file_path))
                    else:
                        print(f"[SKIP] Unsupported file: {file_path.name}")
                        continue
                    
                    if content.strip():
                        # Store raw content for direct access
                        self.documents_content[file_path.stem] = content
                        knowledge_parts.append(f"=== {file_path.name} ===\n{content}")
                        print(f"[OK] Loaded: {file_path.name}")
                    
                except Exception as e:
                    print(f"[ERROR] Error loading {file_path.name}: {e}")
        
        if knowledge_parts:
            self.full_knowledge = "\n\n".join(knowledge_parts)
            return True
        return False
    
    def initialize(self) -> bool:
        """Initialize the knowledge base with documents"""
        try:
            print("[INFO] Loading knowledge base...")
            
            if not self.client:
                print("[WARN] OpenAI API key not set. AI answers will be disabled.")
            
            # Load documents
            success = self.load_documents()
            
            if not success:
                print("[WARN] No documents found in data directory")
                return False
            
            print(f"[OK] Knowledge base initialized with {len(self.documents_content)} documents!")
            return True
            
        except Exception as e:
            print(f"[ERROR] Error initializing knowledge base: {e}")
            return False
    
    def get_answer(self, question: str) -> Optional[str]:
        """Get answer for a question using OpenAI"""
        if not self.client:
            return "AI-ответы недоступны. Пожалуйста, свяжитесь с оператором."
        
        if not self.full_knowledge:
            return "База знаний пуста. Пожалуйста, свяжитесь с оператором."
        
        try:
            response = self.client.chat.completions.create(
                model=OPENAI_MODEL,
                messages=[
                    {"role": "system", "content": self.system_prompt},
                    {"role": "user", "content": f"База знаний:\n{self.full_knowledge}\n\nВопрос клиента: {question}"}
                ],
                temperature=0.3,
                max_tokens=500
            )
            return response.choices[0].message.content
        except Exception as e:
            print(f"[ERROR] Error getting answer: {e}")
            return None
    
    def get_delivery_info(self) -> str:
        """Get delivery information directly"""
        return self.documents_content.get("delivery_info", "Информация о доставке недоступна.")
    
    def get_warranty_info(self) -> str:
        """Get warranty information directly"""
        return self.documents_content.get("warranty_policy", "Информация о гарантии недоступна.")
    
    def get_faq(self) -> str:
        """Get FAQ directly"""
        return self.documents_content.get("faq_customers", "FAQ недоступен.")


# Singleton instance
_knowledge_base: Optional[KnowledgeBase] = None


def get_knowledge_base() -> KnowledgeBase:
    """Get or create knowledge base instance"""
    global _knowledge_base
    if _knowledge_base is None:
        _knowledge_base = KnowledgeBase()
        _knowledge_base.initialize()
    return _knowledge_base
