import re
import os

# Read the HTML file
with open('/home/ubuntu/framer_code_extraction/index.html', 'r', encoding='utf-8') as f:
    html_content = f.read()

# Create output directories
os.makedirs('/home/ubuntu/framer_code_extraction/css', exist_ok=True)
os.makedirs('/home/ubuntu/framer_code_extraction/js', exist_ok=True)

# Extract inline CSS from <style> tags
style_pattern = r'<style[^>]*>(.*?)</style>'
styles = re.findall(style_pattern, html_content, re.DOTALL)

print(f"Found {len(styles)} style blocks")

# Save each style block
for i, style in enumerate(styles):
    with open(f'/home/ubuntu/framer_code_extraction/css/inline_styles_{i+1}.css', 'w', encoding='utf-8') as f:
        f.write(style.strip())

# Extract inline JavaScript from <script> tags
script_pattern = r'<script[^>]*>(.*?)</script>'
scripts = re.findall(script_pattern, html_content, re.DOTALL)

print(f"Found {len(scripts)} script blocks")

# Save each script block (excluding empty ones)
js_count = 0
for i, script in enumerate(scripts):
    script_clean = script.strip()
    if script_clean and len(script_clean) > 10:  # Only save non-trivial scripts
        js_count += 1
        with open(f'/home/ubuntu/framer_code_extraction/js/inline_script_{js_count}.js', 'w', encoding='utf-8') as f:
            f.write(script_clean)

print(f"Saved {js_count} non-trivial script blocks")

# Extract external resource URLs
css_urls = re.findall(r'href="([^"]*\.css[^"]*)"', html_content)
js_urls = re.findall(r'src="([^"]*\.js[^"]*)"', html_content)
font_urls = re.findall(r'url\("([^"]*\.woff2[^"]*)"\)', html_content)

print(f"\nExternal CSS files: {len(css_urls)}")
print(f"External JS files: {len(js_urls)}")
print(f"Font files: {len(font_urls)}")

# Save resource lists
with open('/home/ubuntu/framer_code_extraction/external_resources.txt', 'w', encoding='utf-8') as f:
    f.write("=== EXTERNAL CSS FILES ===\n")
    for url in css_urls:
        f.write(f"{url}\n")
    
    f.write("\n=== EXTERNAL JAVASCRIPT FILES ===\n")
    for url in js_urls:
        f.write(f"{url}\n")
    
    f.write("\n=== FONT FILES ===\n")
    for url in set(font_urls):  # Use set to remove duplicates
        f.write(f"{url}\n")

print("\nExtraction complete!")
