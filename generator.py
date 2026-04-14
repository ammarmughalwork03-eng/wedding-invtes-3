import os

guests = ["Faisal Mughal Family", "Ahmar Kamboh Family", "Ahsan"]

if not os.path.exists('output'): os.makedirs('output')

with open('template.html', 'r', encoding='utf-8') as f:
    template_content = f.read()

for guest in guests:
    name = guest.strip()
    invite_line = "We request the honor of your presence with your family." if "Family" in name else "We request the honor of your presence."
    
    content = template_content.replace('GUEST_NAME', name)
    content = content.replace('INVITE_LINE', invite_line)
    
    file_path = f"output/{name.replace(' ', '_').lower()}.html"
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)

print(f"Done! {len(guests)} Royal Invites ready!")