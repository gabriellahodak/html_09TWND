
import os
import re

# HTML for the Modal (to be added before </body>)
modal_html = """
    <!-- Image Modal -->
    <div id="imageModal" class="fixed inset-0 z-[100] hidden bg-black/90 backdrop-blur-sm flex items-center justify-center p-4 transition-all duration-300 opacity-0 pointer-events-none" onclick="closeModal()">
        <button onclick="closeModal()" class="absolute top-6 right-6 text-white/70 hover:text-white transition-colors">
            <svg class="w-10 h-10" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"></path></svg>
        </button>
        <div class="relative max-w-5xl w-full max-h-[90vh] flex flex-col items-center" onclick="event.stopPropagation()">
            <img id="modalImage" src="" alt="Fullscreen view" class="max-w-full max-h-[80vh] rounded-lg shadow-2xl border border-white/10">
            <p id="modalCaption" class="mt-4 text-center text-lg text-white/90 font-medium"></p>
        </div>
    </div>

    <script>
        function openModal(imageSrc, caption) {
            const modal = document.getElementById('imageModal');
            const img = document.getElementById('modalImage');
            const cap = document.getElementById('modalCaption');
            
            img.src = imageSrc;
            cap.textContent = caption || '';
            
            modal.classList.remove('hidden');
            // Small delay to allow display:flex to apply before opacity transition
            setTimeout(() => {
                modal.classList.remove('opacity-0', 'pointer-events-none');
            }, 10);
        }

        function closeModal() {
            const modal = document.getElementById('imageModal');
            modal.classList.add('opacity-0', 'pointer-events-none');
            setTimeout(() => {
                modal.classList.add('hidden');
                document.getElementById('modalImage').src = '';
            }, 300);
        }
        
        // Close on Escape key
        document.addEventListener('keydown', function(event) {
            if (event.key === "Escape") {
                closeModal();
            }
        });
    </script>
"""

# HTML for the interactive Resultaat section (replaces the previous one)
# Using placeholder images from a placeholder service for demonstration, 
# but the user can replace src later.
interactive_image_section = """
        <div class="mt-12">
            <h3 class="text-2xl font-semibold mb-6 text-gold text-center">Resultaat</h3>
            <div class="grid md:grid-cols-2 gap-6">
                <!-- Image 1 -->
                <div class="group relative overflow-hidden rounded-xl border border-white/10 shadow-lg cursor-pointer bg-black/40" onclick="openModal('https://placehold.co/800x600/320f0f/fbbf24?text=Afbeelding+1', 'Resultaat Afbeelding 1')">
                    <div class="aspect-video relative">
                        <!-- Placeholder Image (replace src with actual image) -->
                        <img src="https://placehold.co/600x400/320f0f/fbbf24?text=Klik+om+te+openen" alt="Resultaat 1" class="w-full h-full object-cover opacity-80 group-hover:opacity-100 group-hover:scale-105 transition-all duration-500">
                        
                        <!-- Overlay with Icon -->
                        <div class="absolute inset-0 flex items-center justify-center opacity-0 group-hover:opacity-100 transition-opacity duration-300 bg-black/30">
                            <div class="bg-gold text-deepred p-3 rounded-full transform translate-y-4 group-hover:translate-y-0 transition-transform duration-300">
                                <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0zM10 7v3m0 0v3m0-3h3m-3 0H7"></path></svg>
                            </div>
                        </div>
                    </div>
                    <div class="p-4 bg-black/40 border-t border-white/5">
                        <p class="font-semibold text-gold">Project Screenshot 1</p>
                        <p class="text-xs opacity-60 mt-1">Klik om te vergroten</p>
                    </div>
                </div>

                <!-- Image 2 -->
                <div class="group relative overflow-hidden rounded-xl border border-white/10 shadow-lg cursor-pointer bg-black/40" onclick="openModal('https://placehold.co/800x600/320f0f/fbbf24?text=Afbeelding+2', 'Resultaat Afbeelding 2')">
                    <div class="aspect-video relative">
                         <!-- Placeholder Image -->
                        <img src="https://placehold.co/600x400/320f0f/fbbf24?text=Klik+om+te+openen" alt="Resultaat 2" class="w-full h-full object-cover opacity-80 group-hover:opacity-100 group-hover:scale-105 transition-all duration-500">
                        
                        <div class="absolute inset-0 flex items-center justify-center opacity-0 group-hover:opacity-100 transition-opacity duration-300 bg-black/30">
                            <div class="bg-gold text-deepred p-3 rounded-full transform translate-y-4 group-hover:translate-y-0 transition-transform duration-300">
                                <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0zM10 7v3m0 0v3m0-3h3m-3 0H7"></path></svg>
                            </div>
                        </div>
                    </div>
                    <div class="p-4 bg-black/40 border-t border-white/5">
                        <p class="font-semibold text-gold">Project Screenshot 2</p>
                        <p class="text-xs opacity-60 mt-1">Klik om te vergroten</p>
                    </div>
                </div>
            </div>
            <p class="text-center text-sm mt-4 opacity-60 italic">Klik op een afbeelding om deze in het groot te bekijken</p>
        </div>
"""

# Regex pattern to find the old result section
# It starts with <div class="mt-12"> and ends with the closing div before the back button
# Since matching distinct large blocks with regex can be tricky with nesting, 
# I'll target the specific unique string I added in the previous step.

old_section_start = '<div class="mt-12">'
old_section_marker = '<h3 class="text-2xl font-semibold mb-6 text-gold text-center">Resultaat</h3>'

for i in range(1, 14):
    filename = f"week{i}.html"
    if os.path.exists(filename):
        with open(filename, "r") as f:
            content = f.read()
        
        # 1. Replace the Resultaat section
        # We can split by the start tag and find the part that looks like our previous addition
        # Or simpler: The previous code replaced content *before* <div class="mt-16 flex justify-center">
        # So I can just look for the block between "mt-12" (which I added) and "mt-16" (the back button).
        
        # Construct a robust replacement logic
        # Find the index of the old section start
        start_idx = content.find(old_section_start)
        # Find the index of the back button container (which follows it)
        end_marker = '<div class="mt-16 flex justify-center">'
        end_idx = content.find(end_marker)
        
        if start_idx != -1 and end_idx != -1 and old_section_marker in content[start_idx:end_idx]:
            # Remove old section and insert new one
            new_content = content[:start_idx] + interactive_image_section + "\n\n        " + content[end_idx:]
            
            # 2. Add Modal before </body>
            # Check if modal is already there (idempotency)
            if "id=\"imageModal\"" not in new_content:
                body_end_idx = new_content.rfind('</body>')
                if body_end_idx != -1:
                    new_content = new_content[:body_end_idx] + modal_html + '\n' + new_content[body_end_idx:]
            
            with open(filename, "w") as f:
                f.write(new_content)
            print(f"Updated interactive images in {filename}")
        else:
            print(f"Could not find section to replace in {filename}")

