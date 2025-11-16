#!/usr/bin/env python3
"""
Email Archive Analyzer - Explore and analyze your email archive interactively
"""

import re
from pathlib import Path
from collections import defaultdict, Counter
from datetime import datetime
from typing import List, Dict, Tuple
import email
from email.parser import BytesParser

class EmailAnalyzer:
    def __init__(self, mbox_path: str):
        self.mbox_path = Path(mbox_path)
        self.emails = []
        self.load_emails()
    
    def load_emails(self):
        """Load all emails from MBOX file"""
        print(f"📧 Carregando emails de {self.mbox_path.name}...")
        
        with open(self.mbox_path, 'rb') as f:
            content = f.read()
        
        # Split by message boundaries (From at start of line)
        messages = re.split(b'^From ', content, flags=re.MULTILINE)[1:]
        
        for i, msg_content in enumerate(messages):
            try:
                parser = BytesParser()
                msg = parser.parsebytes(b'From ' + msg_content)
                
                # Extract key fields
                from_addr = msg.get('From', 'Unknown')
                to_addr = msg.get('To', 'Unknown')
                subject = msg.get('Subject', '(no subject)')
                date_str = msg.get('Date', 'Unknown')
                
                # Decode if needed
                if isinstance(subject, bytes):
                    subject = subject.decode('utf-8', errors='ignore')
                
                self.emails.append({
                    'from': from_addr,
                    'to': to_addr,
                    'subject': subject,
                    'date': date_str,
                    'index': i
                })
            except Exception as e:
                continue
        
        print(f"✅ {len(self.emails)} emails carregados!\n")
    
    def get_top_senders(self, limit: int = 10) -> List[Tuple[str, int]]:
        """Get top senders"""
        senders = Counter(e['from'] for e in self.emails)
        return senders.most_common(limit)
    
    def search_by_sender(self, sender_name: str, limit: int = 10) -> List[Dict]:
        """Search emails by sender name (case-insensitive)"""
        results = [e for e in self.emails 
                  if sender_name.lower() in e['from'].lower()]
        return results[:limit]
    
    def search_by_subject(self, subject_text: str, limit: int = 10) -> List[Dict]:
        """Search emails by subject (case-insensitive)"""
        results = [e for e in self.emails 
                  if subject_text.lower() in e['subject'].lower()]
        return results[:limit]
    
    def get_statistics(self) -> Dict:
        """Get overall statistics"""
        senders = Counter(e['from'] for e in self.emails)
        subjects = Counter(e['subject'] for e in self.emails)
        
        return {
            'total_emails': len(self.emails),
            'unique_senders': len(senders),
            'top_senders': senders.most_common(5),
            'top_subjects': subjects.most_common(5),
        }
    
    def display_email(self, email_dict: Dict):
        """Display formatted email"""
        print(f"\n{'='*80}")
        print(f"De: {email_dict['from']}")
        print(f"Para: {email_dict['to']}")
        print(f"Assunto: {email_dict['subject']}")
        print(f"Data: {email_dict['date']}")
        print(f"{'='*80}\n")


def menu():
    """Display interactive menu"""
    mbox_file = "/Users/feliphequeiroz/Documents/vscode/mbox/Todos os e-mails, incluindo Spam e Lixeira-002.mbox"
    
    analyzer = EmailAnalyzer(mbox_file)
    
    while True:
        print("\n" + "="*80)
        print("📬 EMAIL ARCHIVE ANALYZER")
        print("="*80)
        print("1. 📊 Ver estatísticas gerais")
        print("2. 👤 Listar top 10 remetentes")
        print("3. 🔍 Buscar emails de uma pessoa")
        print("4. 📝 Buscar por assunto")
        print("5. 📈 Análise detalhada de remetente")
        print("6. 💬 Conversa com uma pessoa")
        print("7. ❌ Sair")
        print("="*80)
        
        choice = input("\nEscolha uma opção (1-7): ").strip()
        
        if choice == '1':
            stats = analyzer.get_statistics()
            print(f"\n📊 ESTATÍSTICAS GERAIS")
            print(f"   Total de emails: {stats['total_emails']}")
            print(f"   Remetentes únicos: {stats['unique_senders']}")
            print(f"\n   Top 5 Remetentes:")
            for sender, count in stats['top_senders']:
                print(f"      • {sender}: {count} emails")
            print(f"\n   Top 5 Assuntos:")
            for subject, count in stats['top_subjects']:
                truncated = (subject[:50] + '...') if len(subject) > 50 else subject
                print(f"      • {count}x: {truncated}")
        
        elif choice == '2':
            print(f"\n👤 TOP 10 REMETENTES")
            for i, (sender, count) in enumerate(analyzer.get_top_senders(10), 1):
                print(f"   {i:2d}. {sender}: {count} emails")
        
        elif choice == '3':
            name = input("\n🔍 Digite o nome da pessoa: ").strip()
            if not name:
                print("   ⚠️ Nome vazio!")
                continue
            
            results = analyzer.search_by_sender(name, limit=5)
            print(f"\n   Encontrados {len(results)} emails de '{name}':")
            
            for i, email_dict in enumerate(results, 1):
                print(f"\n   {i}. {email_dict['subject']}")
                print(f"      Data: {email_dict['date']}")
        
        elif choice == '4':
            subject = input("\n📝 Digite o termo de busca: ").strip()
            if not subject:
                print("   ⚠️ Termo vazio!")
                continue
            
            results = analyzer.search_by_subject(subject, limit=5)
            print(f"\n   Encontrados {len(results)} emails com '{subject}':")
            
            for i, email_dict in enumerate(results, 1):
                print(f"\n   {i}. {email_dict['subject']}")
                print(f"      De: {email_dict['from']}")
                print(f"      Data: {email_dict['date']}")
        
        elif choice == '5':
            name = input("\n📈 Digite o nome para análise detalhada: ").strip()
            if not name:
                print("   ⚠️ Nome vazio!")
                continue
            
            results = analyzer.search_by_sender(name, limit=1000)
            subjects = Counter(e['subject'] for e in results)
            
            print(f"\n   📊 ANÁLISE DE: {name}")
            print(f"      Total de emails: {len(results)}")
            print(f"      Assuntos principais:")
            for subject, count in subjects.most_common(5):
                truncated = (subject[:40] + '...') if len(subject) > 40 else subject
                print(f"         • {count}x: {truncated}")
        
        elif choice == '6':
            name = input("\n💬 Digite o nome da pessoa para conversa: ").strip()
            if not name:
                print("   ⚠️ Nome vazio!")
                continue
            
            results = analyzer.search_by_sender(name, limit=20)
            
            if not results:
                print(f"   ❌ Nenhum email encontrado de '{name}'")
                continue
            
            print(f"\n   💬 CONVERSAS COM {name} ({len(results)} emails)")
            print(f"   {'='*76}")
            
            for i, email_dict in enumerate(results, 1):
                analyzer.display_email(email_dict)
                if i % 5 == 0:
                    cont = input("   Pressione ENTER para continuar (ou 'q' para sair): ").strip()
                    if cont.lower() == 'q':
                        break
        
        elif choice == '7':
            print("\n👋 Até logo!\n")
            break
        
        else:
            print("   ⚠️ Opção inválida!")


if __name__ == "__main__":
    menu()
