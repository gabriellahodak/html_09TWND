
import os

# HTML block to insert for images
image_section = """
        <div class="mt-12">
            <h3 class="text-2xl font-semibold mb-6 text-gold text-center">Resultaat</h3>
            <div class="grid md:grid-cols-2 gap-6">
                <div class="group relative overflow-hidden rounded-xl border border-white/10 shadow-lg">
                    <div class="aspect-video bg-black/40 flex items-center justify-center group-hover:bg-black/30 transition-colors">
                        <span class="text-white/40 font-medium">Afbeelding 1 Placeholder</span>
                    </div>
                    <!-- Example of how to use a real image:
                    <img src="path/to/image1.jpg" alt="Beschrijving 1" class="w-full h-full object-cover transform group-hover:scale-105 transition-transform duration-500">
                    -->
                </div>
                <div class="group relative overflow-hidden rounded-xl border border-white/10 shadow-lg">
                    <div class="aspect-video bg-black/40 flex items-center justify-center group-hover:bg-black/30 transition-colors">
                        <span class="text-white/40 font-medium">Afbeelding 2 Placeholder</span>
                    </div>
                </div>
            </div>
            <p class="text-center text-sm mt-4 opacity-60 italic">Voeg hier je screenshots of foto's toe</p>
        </div>
"""

# Iterate over all week files
for i in range(1, 14):
    filename = f"week{i}.html"
    if os.path.exists(filename):
        with open(filename, "r") as f:
            content = f.read()
        
        # Insert before the back button container
        # Pattern: <div class="mt-16 flex justify-center">
        if "Resultaat" not in content:
            new_content = content.replace('<div class="mt-16 flex justify-center">', image_section + '\n        <div class="mt-16 flex justify-center">')
            
            with open(filename, "w") as f:
                f.write(new_content)
            print(f"Added images to {filename}")
        else:
            print(f"Images already in {filename}")
