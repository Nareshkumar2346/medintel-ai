import os
import sys
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

from report_docx_builder_helpers import (
    add_footer_page_number,
    add_header
)
from report_preliminary import build_preliminary_pages
from report_toc_and_weekly import build_toc_and_weekly_tables
from report_chapters_1_3 import build_chapters_1_to_3
from report_chapters_4_6 import build_chapters_4_to_6
from report_chapters_7_8 import build_chapters_7_to_8_and_references

def create_master_report():
    print("=" * 60)
    print("BUILDING MASTER MEDINTEL AI PROJECT REPORT")
    print("=" * 60)

    doc = Document()

    # Section 1 Setup - A4 Preliminary Pages
    s1 = doc.sections[0]
    s1.page_width = Inches(8.27)
    s1.page_height = Inches(11.69)
    s1.top_margin = Inches(1.0)
    s1.bottom_margin = Inches(1.0)
    s1.left_margin = Inches(1.25) # Standard academic binding margin
    s1.right_margin = Inches(1.0)
    s1.different_first_page_header_footer = True
    add_footer_page_number(s1, num_format='upperRoman', start_at=1)

    # Styles
    normal_style = doc.styles['Normal']
    normal_style.font.name = 'Times New Roman'
    normal_style.font.size = Pt(12)
    normal_style.font.color.rgb = RGBColor(30, 30, 30)
    normal_style.paragraph_format.line_spacing = 1.15
    normal_style.paragraph_format.space_after = Pt(6)
    normal_style.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    def add_chapter_title(text):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(18)
        p.paragraph_format.space_after = Pt(12)
        run = p.add_run(text)
        run.font.name = 'Times New Roman'
        run.font.size = Pt(16)
        run.font.bold = True
        run.font.color.rgb = RGBColor(15, 23, 42)
        return p

    def add_heading_1(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(14)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.keep_with_next = True
        run = p.add_run(text)
        run.font.name = 'Times New Roman'
        run.font.size = Pt(13.5)
        run.font.bold = True
        run.font.color.rgb = RGBColor(31, 78, 121)
        return p

    def add_heading_2(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(10)
        p.paragraph_format.space_after = Pt(3)
        p.paragraph_format.keep_with_next = True
        run = p.add_run(text)
        run.font.name = 'Times New Roman'
        run.font.size = Pt(12)
        run.font.bold = True
        run.font.color.rgb = RGBColor(40, 40, 40)
        return p

    def add_body_p(text):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.space_after = Pt(6)
        p.paragraph_format.line_spacing = 1.15
        run = p.add_run(text)
        run.font.name = 'Times New Roman'
        run.font.size = Pt(12)
        return p

    def add_bullet_p(title, text):
        p = doc.add_paragraph(style='List Bullet')
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.line_spacing = 1.15
        run_t = p.add_run(title + ": ")
        run_t.font.name = 'Times New Roman'
        run_t.font.size = Pt(12)
        run_t.font.bold = True
        run = p.add_run(text)
        run.font.name = 'Times New Roman'
        run.font.size = Pt(12)
        return p

    def add_code_block(code_text):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_before = Pt(4)
        p.paragraph_format.space_after = Pt(8)
        p.paragraph_format.left_indent = Inches(0.2)
        p.paragraph_format.right_indent = Inches(0.2)
        run = p.add_run(code_text)
        run.font.name = 'Courier New'
        run.font.size = Pt(9)
        run.font.color.rgb = RGBColor(20, 20, 20)

    # 1. Preliminary Pages (Cover, Certificate, Acknowledgement, Abstract)
    print("Adding Preliminary Pages...")
    build_preliminary_pages(doc, add_chapter_title, add_body_p)

    # 2. TOC, Lists of Figures/Tables/Abbreviations, Weekly Overview Tables
    print("Adding TOC, Lists, and Weekly Overview Tables...")
    build_toc_and_weekly_tables(doc, add_chapter_title)

    # 3. Section 2: Chapter 1 to Chapter 8, References, Appendix
    print("Creating Section 2 (Main Chapters)...")
    s2 = doc.add_section(docx.enum.section.WD_SECTION.NEW_PAGE)
    s2.page_width = Inches(8.27)
    s2.page_height = Inches(11.69)
    s2.top_margin = Inches(1.0)
    s2.bottom_margin = Inches(1.0)
    s2.left_margin = Inches(1.25)
    s2.right_margin = Inches(1.0)
    s2.header.is_linked_to_previous = False
    s2.footer.is_linked_to_previous = False
    add_header(s2, "Dept. of AI & DS, KCE", "MedIntel AI - Academic Project Report")
    add_footer_page_number(s2, num_format='decimal', start_at=1)

    print("Adding Chapters 1 to 3...")
    build_chapters_1_to_3(doc, add_chapter_title, add_heading_1, add_heading_2, add_body_p, add_bullet_p)

    print("Adding Chapters 4 to 6...")
    build_chapters_4_to_6(doc, add_chapter_title, add_heading_1, add_heading_2, add_body_p, add_bullet_p, add_code_block)

    print("Adding Chapters 7 to 8, References, and Appendix...")
    build_chapters_7_to_8_and_references(doc, add_chapter_title, add_heading_1, add_heading_2, add_body_p, add_bullet_p, add_code_block)

    output_docx = "MedIntel_AI_Project_Report_Nareshkumar_M.docx"
    doc.save(output_docx)
    print("=" * 60)
    print(f"REPORT GENERATED SUCCESSFULLY: {output_docx}")
    print("=" * 60)

if __name__ == "__main__":
    create_master_report()
