
import os
import re

def fix_week_file(filename):
    if not os.path.exists(filename):
        return

    with open(filename, "r") as f:
        content = f.read()

    # Pattern to find the grid container and the cards
    # <div class="grid md:grid-cols-2 gap-8">
    #     <div class="card">
    #         <h3 class="text-2xl font-semibold mb-4 text-gold">Deel 1</h3>
    #         <p class="leading-relaxed opacity-90">
    #             ...
    #         </p>
    #     </div>
    #     <div class="card">
    #         <h3 class="text-2xl font-semibold mb-4 text-gold">Deel 2</h3>
    #         <p class="leading-relaxed opacity-90">
    #             ...
    #         </p>
    #     </div>
    # </div>

    # We can do simple string replacements for the headers
    content = content.replace('<h3 class="text-2xl font-semibold mb-4 text-gold">Deel 1</h3>', '')
    
    # Check if Deel 2 has "Geen inhoud gevonden"
    if "Geen inhoud gevonden" in content:
        # Find the card containing "Geen inhoud gevonden" and remove it
        # This regex tries to find the card div wrapping Deel 2 and the specific text
        # It's a bit risky with regex on HTML, but the structure is consistent from my template
        
        # We look for the card div that contains "Deel 2" (or what was Deel 2) and "Geen inhoud gevonden"
        # Since I haven't replaced Deel 2 header yet:
        pattern = r'(<div class="card">\s*<h3 class="text-2xl font-semibold mb-4 text-gold">Deel 2</h3>\s*<p class="leading-relaxed opacity-90">\s*Geen inhoud gevonden\.?\s*</p>\s*</div>)'
        
        match = re.search(pattern, content, re.DOTALL)
        if match:
            # Remove the card
            content = content.replace(match.group(1), "")
            print(f"Removed empty Deel 2 card from {filename}")
            
            # Since we removed one card, we might want to change the grid to single column layout
            # or just let it be. If we want it full width, we should remove grid-cols-2
            content = content.replace('grid md:grid-cols-2 gap-8', 'flex flex-col gap-8')
    
    # If Deel 2 is still there (because it had content), remove the header
    content = content.replace('<h3 class="text-2xl font-semibold mb-4 text-gold">Deel 2</h3>', '')

    with open(filename, "w") as f:
        f.write(content)

# Run for weeks 1-5
for i in range(1, 6):
    fix_week_file(f"week{i}.html")
