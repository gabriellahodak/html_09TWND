
import os
import re

def refactor_week_content(filename):
    if not os.path.exists(filename):
        return

    with open(filename, "r") as f:
        content = f.read()

    # Identify the section between the intro paragraph and the Resultaat section
    # Intro ends around <p ...> ... </p> followed by <div class="grid ..."> or <div class="flex ...">
    # Resultaat starts with <div class="mt-12"> (which I added previously)
    
    # Let's find the Resultaat start index
    result_start_marker = '<div class="mt-12">'
    result_idx = content.find(result_start_marker)
    
    if result_idx == -1:
        print(f"Warning: Resultaat section not found in {filename}")
        return

    # The content we want to replace is before result_idx.
    # It starts after the intro paragraph. 
    # The intro paragraph is usually the first <p> inside <main>.
    # <main ...> ... <div class="text-center ..."> ... </div> <p ...> Intro </p>
    
    # Let's try to capture the block containing the cards.
    # It usually starts with <div class="grid md:grid-cols-2 gap-8"> or <div class="flex flex-col gap-8">
    # And ends before <div class="mt-12">
    
    # We can use regex to extract paragraphs from the region between "Intro" and "Resultaat"
    # But finding the exact start of the region is tricky without a clear marker.
    
    # Strategy: 
    # 1. Find the substring *before* Resultaat.
    # 2. Look for the specific container divs we used.
    
    pre_result_content = content[:result_idx]
    post_result_content = content[result_idx:]
    
    # Regex for the container. It might be grid or flex.
    # capturing the whole div block is hard with regex due to nesting.
    # However, we know the structure:
    # <div class="grid/flex ...">
    #    <div class="card"> ... </div>
    #    <div class="card"> ... </div>
    # </div>
    
    # Let's find the start of this container.
    container_start_regex = re.compile(r'<div class="(grid md:grid-cols-2|flex flex-col) gap-8">')
    match = container_start_regex.search(pre_result_content)
    
    if not match:
        print(f"Could not find content container in {filename}")
        # It might be that I already removed it or structure is different?
        # Let's dump the file to check if needed, but for now skip.
        return

    start_pos = match.start()
    
    # Extract the text content from this block
    block_to_replace = pre_result_content[start_pos:]
    
    # Extract all <p> content inside this block
    # We want to ignore the <h3> headers which we are deleting.
    paragraphs = re.findall(r'<p class="leading-relaxed opacity-90">\s*(.*?)\s*</p>', block_to_replace, re.DOTALL)
    
    # Filter out empty or "Geen inhoud gevonden" paragraphs
    cleaned_paragraphs = []
    for p in paragraphs:
        text = p.strip()
        if text and "Geen inhoud gevonden" not in text:
            cleaned_paragraphs.append(text)
            
    # Create new HTML block
    # Single card with paragraphs
    new_html = '<div class="card mb-12">\n'
    if cleaned_paragraphs:
        for p_text in cleaned_paragraphs:
            new_html += f'            <p class="leading-relaxed opacity-90 mb-4 last:mb-0">{p_text}</p>\n'
    else:
         new_html += '            <p class="leading-relaxed opacity-90">Beschrijf hier wat je deze week hebt gedaan.</p>\n'
    new_html += '        </div>\n\n        '

    # Reassemble content
    # Everything before the container start + new html + everything from result section onwards
    final_content = pre_result_content[:start_pos] + new_html + post_result_content
    
    with open(filename, "w") as f:
        f.write(final_content)
    print(f"Refactored {filename}")

for i in range(1, 14):
    refactor_week_content(f"week{i}.html")
