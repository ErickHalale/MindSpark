#!/usr/bin/env python3
"""
PDF Generator for Application Controls Assignment
Converts the markdown document to a properly formatted PDF with required styling.
"""

import markdown
from weasyprint import HTML, CSS
from pathlib import Path
import re

def read_markdown_file(filename):
    """Read the markdown content from file."""
    with open(filename, 'r', encoding='utf-8') as file:
        return file.read()

def convert_markdown_to_html(markdown_content):
    """Convert markdown to HTML with proper formatting."""
    # Configure markdown extensions
    extensions = [
        'markdown.extensions.tables',
        'markdown.extensions.fenced_code',
        'markdown.extensions.codehilite',
        'markdown.extensions.toc'
    ]
    
    # Convert markdown to HTML
    html_content = markdown.markdown(markdown_content, extensions=extensions)
    
    # Create the full HTML document with CSS styling
    html_template = f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Framework of Application Controls: SmartLearn Quiz Application</title>
    <style>
        @page {{
            margin: 1in;
            size: A4;
        }}
        
        body {{
            font-family: "Times New Roman", Times, serif;
            font-size: 12pt;
            line-height: 1.5;
            color: #000;
            margin: 0;
            padding: 20px;
        }}
        
        h1 {{
            font-size: 18pt;
            font-weight: bold;
            text-align: center;
            margin-bottom: 30px;
            margin-top: 20px;
            page-break-after: avoid;
        }}
        
        h2 {{
            font-size: 14pt;
            font-weight: bold;
            margin-top: 25px;
            margin-bottom: 15px;
            page-break-after: avoid;
        }}
        
        h3 {{
            font-size: 12pt;
            font-weight: bold;
            margin-top: 20px;
            margin-bottom: 10px;
            page-break-after: avoid;
        }}
        
        p {{
            margin-bottom: 12px;
            text-align: justify;
        }}
        
        ul, ol {{
            margin-bottom: 12px;
            padding-left: 20px;
        }}
        
        li {{
            margin-bottom: 6px;
        }}
        
        code {{
            font-family: "Courier New", Courier, monospace;
            background-color: #f5f5f5;
            padding: 2px 4px;
            border-radius: 3px;
            font-size: 11pt;
        }}
        
        pre {{
            background-color: #f5f5f5;
            padding: 15px;
            border-radius: 5px;
            overflow-x: auto;
            margin: 15px 0;
            font-family: "Courier New", Courier, monospace;
            font-size: 11pt;
        }}
        
        pre code {{
            background-color: transparent;
            padding: 0;
        }}
        
        blockquote {{
            border-left: 4px solid #ccc;
            margin: 15px 0;
            padding-left: 15px;
            font-style: italic;
        }}
        
        table {{
            border-collapse: collapse;
            width: 100%;
            margin: 15px 0;
        }}
        
        th, td {{
            border: 1px solid #ddd;
            padding: 8px;
            text-align: left;
        }}
        
        th {{
            background-color: #f2f2f2;
            font-weight: bold;
        }}
        
        .section {{
            margin-bottom: 25px;
        }}
        
        .subsection {{
            margin-left: 20px;
            margin-bottom: 15px;
        }}
        
        .code-block {{
            background-color: #f8f8f8;
            border: 1px solid #ddd;
            border-radius: 5px;
            padding: 15px;
            margin: 15px 0;
            font-family: "Courier New", Courier, monospace;
            font-size: 11pt;
            overflow-x: auto;
        }}
        
        .highlight {{
            background-color: #ffffcc;
            padding: 2px 4px;
        }}
        
        .page-break {{
            page-break-before: always;
        }}
        
        .no-break {{
            page-break-inside: avoid;
        }}
    </style>
</head>
<body>
    {html_content}
</body>
</html>
"""
    return html_template

def clean_html_content(html_content):
    """Clean and improve the HTML content for better PDF rendering."""
    # Replace markdown code blocks with proper HTML
    html_content = re.sub(
        r'<pre><code>(.*?)</code></pre>',
        r'<div class="code-block">\1</div>',
        html_content,
        flags=re.DOTALL
    )
    
    # Add section classes for better organization
    html_content = re.sub(
        r'<h2>(.*?)</h2>',
        r'<h2 class="section">\1</h2>',
        html_content
    )
    
    # Add subsection classes
    html_content = re.sub(
        r'<h3>(.*?)</h3>',
        r'<h3 class="subsection">\1</h3>',
        html_content
    )
    
    return html_content

def generate_pdf(html_content, output_filename):
    """Generate PDF from HTML content."""
    try:
        # Create HTML object
        html = HTML(string=html_content)
        
        # Generate PDF
        html.write_pdf(output_filename)
        print(f"✅ PDF generated successfully: {output_filename}")
        
    except Exception as e:
        print(f"❌ Error generating PDF: {str(e)}")
        print("Make sure you have WeasyPrint installed: pip install weasyprint")

def main():
    """Main function to convert markdown to PDF."""
    input_file = "Application_Controls_Assignment.md"
    output_file = "Application_Controls_Assignment.pdf"
    
    # Check if input file exists
    if not Path(input_file).exists():
        print(f"❌ Input file '{input_file}' not found!")
        return
    
    try:
        # Read markdown content
        print("📖 Reading markdown file...")
        markdown_content = read_markdown_file(input_file)
        
        # Convert to HTML
        print("🔄 Converting markdown to HTML...")
        html_content = convert_markdown_to_html(markdown_content)
        
        # Clean HTML content
        print("🧹 Cleaning HTML content...")
        html_content = clean_html_content(html_content)
        
        # Generate PDF
        print("📄 Generating PDF...")
        generate_pdf(html_content, output_file)
        
        print(f"\n🎉 Success! Your PDF has been created: {output_file}")
        print("The PDF includes:")
        print("• Times New Roman font, size 12")
        print("• 1.5 line spacing")
        print("• Professional formatting")
        print("• Proper page margins")
        
    except Exception as e:
        print(f"❌ An error occurred: {str(e)}")

if __name__ == "__main__":
    main()

