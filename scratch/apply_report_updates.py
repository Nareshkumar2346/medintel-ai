with open('scratch/generate_medintel_report.py', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Update imports
old_import = '''from report_docx_builder_helpers import (
    set_cell_background,
    set_cell_margins,
    create_styled_table,
    add_caption,
    add_figure
)'''

new_import = '''from report_docx_builder_helpers import (
    set_cell_background,
    set_cell_margins,
    create_styled_table,
    add_caption,
    add_figure,
    add_footer_page_number,
    add_header
)'''
content = content.replace(old_import, new_import)

# 2. Section 1 setup
old_sec_setup = '''    # Page Setup - A4
    for section in doc.sections:
        section.page_width = Inches(8.27)
        section.page_height = Inches(11.69)
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin = Inches(1.25) # Standard thesis binding margin
        section.right_margin = Inches(1.0)'''

new_sec_setup = '''    # Page Setup - A4 (Section 1: Preliminary Pages)
    s1 = doc.sections[0]
    s1.page_width = Inches(8.27)
    s1.page_height = Inches(11.69)
    s1.top_margin = Inches(1.0)
    s1.bottom_margin = Inches(1.0)
    s1.left_margin = Inches(1.25) # Standard thesis binding margin
    s1.right_margin = Inches(1.0)
    s1.different_first_page_header_footer = True
    add_footer_page_number(s1, num_format='upperRoman', start_at=1)'''

content = content.replace(old_sec_setup, new_sec_setup)

# 3. Update TOC Table call and data
old_toc_marker = 'create_styled_table(doc, ["SECTION TITLE", "PAGE NO."], toc_data, [Inches(5.0), Inches(1.2)])'
new_toc_marker = 'create_styled_table(doc, ["SECTION TITLE", "PAGE NO."], toc_data, [Inches(5.0), Inches(1.2)], font_size=9.0, pad_v=40)'
content = content.replace(old_toc_marker, new_toc_marker)

# Update Figures List call
old_fig_marker = 'create_styled_table(doc, ["FIGURE NO.", "TITLE", "PAGE NO."], figures_list, [Inches(1.2), Inches(4.3), Inches(0.9)])'
new_fig_marker = 'create_styled_table(doc, ["FIGURE NO.", "TITLE", "PAGE NO."], figures_list, [Inches(1.2), Inches(4.3), Inches(0.9)], font_size=9.0, pad_v=45)'
content = content.replace(old_fig_marker, new_fig_marker)

# Update Tables List call
old_tbl_marker = 'create_styled_table(doc, ["TABLE NO.", "TITLE", "PAGE NO."], tables_list, [Inches(1.2), Inches(4.3), Inches(0.9)])'
new_tbl_marker = 'create_styled_table(doc, ["TABLE NO.", "TITLE", "PAGE NO."], tables_list, [Inches(1.2), Inches(4.3), Inches(0.9)], font_size=9.0, pad_v=45)'
content = content.replace(old_tbl_marker, new_tbl_marker)

# Update Abbrev List call
old_abb_marker = 'create_styled_table(doc, ["ACRONYM", "EXPANSION / DESCRIPTION"], abbrev_list, [Inches(1.8), Inches(4.6)])'
new_abb_marker = 'create_styled_table(doc, ["ACRONYM", "EXPANSION / DESCRIPTION"], abbrev_list, [Inches(1.6), Inches(4.8)], font_size=8.5, pad_v=30)'
content = content.replace(old_abb_marker, new_abb_marker)

# 4. Chapter 1 Section Break
old_ch1_break = '''    doc.add_page_break()

    # ==========================================================================
    # CHAPTER 1 - INTRODUCTION'''

new_ch1_break = '''    # Section 2: Chapter 1 to 5, References, Appendix
    s2 = doc.add_section(docx.enum.section.WD_SECTION.NEW_PAGE)
    s2.page_width = Inches(8.27)
    s2.page_height = Inches(11.69)
    s2.top_margin = Inches(1.0)
    s2.bottom_margin = Inches(1.0)
    s2.left_margin = Inches(1.25)
    s2.right_margin = Inches(1.0)
    s2.header.is_linked_to_previous = False
    s2.footer.is_linked_to_previous = False
    add_header(s2, "Dept. of AI and DS", "MedIntel AI - Academic Project Report")
    add_footer_page_number(s2, num_format='decimal', start_at=1)

    # ==========================================================================
    # CHAPTER 1 - INTRODUCTION'''

content = content.replace(old_ch1_break, new_ch1_break)

with open('scratch/generate_medintel_report.py', 'w', encoding='utf-8') as f:
    f.write(content)

print('Updated generate_medintel_report.py successfully!')
