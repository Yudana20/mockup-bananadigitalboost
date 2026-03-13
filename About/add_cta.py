path_about = r'c:\Users\FOODSTOCKS\OneDrive\Dokumen\Foodstocks\UI\about.html'
about_code = open(path_about, 'r', encoding='utf-8').read()

cta_html = '''
        <!-- CTA Section -->
        <section class="py-24 px-6 relative overflow-hidden">
            <div class="absolute inset-0 bg-gradient-to-br from-[#eeb902]/80 via-[#eeb902]/30 to-slate-50 z-0"></div>
            
            <div class="max-w-4xl mx-auto text-center relative z-10">
                <h2 class="text-4xl md:text-5xl font-bold text-[#0f172a] mb-6 font-display leading-tight">
                    Unlock Your Brand's Potential with<br>Banana Digital Boost
                </h2>
                <p class="text-lg text-slate-700 mb-10 max-w-2xl mx-auto font-light">
                    Stop guessing. Start growing. Request your complimentary growth audit today.
                </p>
                <a href="https://api.whatsapp.com/send?phone=6285716770108&text=Halo%20Banana!%20Saya%20tertarik%20ingin%20Konsultasi%20Digital%20Marketing.%20Apakah%20bisa%20dibantu?" class="inline-flex items-center justify-center bg-[#3530A0] text-white px-8 py-4 rounded-md font-bold text-sm uppercase tracking-wider hover:bg-[#3530A0]/90 transition-colors shadow-lg">
                    START YOUR GROWTH
                </a>
            </div>
        </section>
'''

trusted_start = about_code.find('Trusted')
if trusted_start != -1:
    end_trusted = about_code.find('</section>', trusted_start) + 10

    if end_trusted != -1 + 10:
        new_about = about_code[:end_trusted] + '\n' + cta_html + about_code[end_trusted:]
        with open(path_about, 'w', encoding='utf-8') as f:
            f.write(new_about)
        print('CTA inserted')
    else:
        print('Failed to find where to insert CTA')
else:
    print('Failed to find Trusted at all')
