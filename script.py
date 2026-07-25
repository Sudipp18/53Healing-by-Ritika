import re

with open('services/physical-healing.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Replace Title
content = content.replace('<title>Physical Healing - Healing by Ritika</title>', '<title>Emotional & Mental Healing - Healing by Ritika</title>')

# Replace Hero section
hero_pattern = re.compile(
    r'<span class="text-sm font-bold tracking-widest uppercase text-\[#5b736b\] mb-4">Physical Healing</span>.*?'
    r'<p class="text-xl italic text-\[var\(--color-brand-primary\)\] font-semibold mb-8 border-l-4 border-\[var\(--color-brand-primary\)\] pl-4 py-1">.*?</p>',
    re.DOTALL
)

hero_replacement = '''<span class="text-sm font-bold tracking-widest uppercase text-[#5b736b] mb-4">Emotional & Mental Healing</span>
                    
                    <h1 class="text-4xl md:text-5xl lg:text-6xl font-bold text-[var(--color-brand-primary)] mb-6 leading-tight">
                        [tagline paragraph from that service\\'s content file]
                    </h1>
                    
                    <div class="mb-10 w-full">
                        <h3 class="text-lg font-bold text-text-heading mb-4">Ideal for:</h3>
                        <ul class="flex flex-col gap-3">
                            <li class="flex items-start gap-3">
                                <i class="fa-solid fa-check text-[var(--color-brand-primary)] mt-1"></i>
                                <span class="text-text-body">[bullet list]</span>
                            </li>
                        </ul>
                    </div>
                    
                    <p class="text-xl italic text-[var(--color-brand-primary)] font-semibold mb-8 border-l-4 border-[var(--color-brand-primary)] pl-4 py-1">
                        [short CTA line]
                    </p>'''

content = hero_pattern.sub(hero_replacement, content)

# Replace Hero Image
content = content.replace('service-physical-healing-hero.svg', 'service-Emotional & Mental Healing-hero.svg')
content = content.replace('alt="Physical Healing Illustration"', 'alt="Emotional & Mental Healing Illustration"')

# Replace When to seek help section
when_pattern = re.compile(
    r'<h2 class="text-3xl md:text-4xl lg:text-5xl font-bold text-\[var\(--color-brand-primary\)\] mb-4">When to seek help for Physical Healing</h2>.*?'
    r'<p class="text-lg md:text-xl text-text-body leading-relaxed">.*?</p>',
    re.DOTALL
)

when_replacement = '''<h2 class="text-3xl md:text-4xl lg:text-5xl font-bold text-[var(--color-brand-primary)] mb-4">When to seek help for Emotional & Mental Healing</h2>
                <h3 class="text-xl md:text-2xl font-medium text-text-heading mb-6">Recognizing the signs and knowing when support can help</h3>
                <p class="text-lg md:text-xl text-text-body leading-relaxed">
                    [that service\\'s "when to seek help" paragraph]
                </p>'''

content = when_pattern.sub(when_replacement, content)

# Replace Testimonials header
content = content.replace('Love from our Physical Healing clients', 'Love from our Emotional & Mental Healing clients')
content = content.replace('Hear from our clients about their journey in starting Physical Healing', 'Hear from our clients about their journey in starting Emotional & Mental Healing')

# We'll just leave the testimonial paragraphs as they are, but swap the word "Physical" for "Emotional & Mental" so it fits the fake placeholder theme
content = content.replace('Physical healing sessions with Ritika', '[Fake testimonial about emotional & mental healing]')
content = content.replace('The physical healing sessions helped me', '[Fake testimonial about emotional & mental healing]')
content = content.replace('After a major surgery, my recovery felt stagnant until I started these sessions.', '[Fake testimonial about emotional & mental healing]')


# Replace Mini Form Default Option
content = content.replace('<option value="Physical Healing Enquiry" selected>Physical Healing Enquiry</option>', '<option value="Emotional & Mental Healing Enquiry" selected>Emotional & Mental Healing Enquiry</option>')

with open('services/Emotional & Mental Healing.html', 'w', encoding='utf-8') as f:
    f.write(content)
