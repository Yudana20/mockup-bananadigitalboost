
import os

with open(r"c:\Users\FOODSTOCKS\Downloads\stitch_banana_consulting_homepage\code.html", "r", encoding="utf-8") as f:
    code_text = f.read()

# Extract the Our Approach section (lines ~428 to 510)
start_our_approach = code_text.find('<section class="py-24 px-6 bg-vibrant-navy-gradient text-white')
end_our_approach = code_text.find("</section>", start_our_approach) + 10
our_approach_html = code_text[start_our_approach:end_our_approach]

# Now modify the Our Approach HTML to fit Brand Activation
our_approach_html = our_approach_html.replace("Why Choose Us", "Our Approach")
our_approach_html = our_approach_html.replace("Data-driven, <br>\n                        Tailored Marketing and Proven <br> Results that Drive Lasting Growth.", "A Strategic and<br>Results-Oriented Approach<br>to Brand Activation.")
our_approach_html = our_approach_html.replace("Data-Driven Approach", "Research & Insight Gathering")
our_approach_html = our_approach_html.replace("Banana Digital Boost leverages market insights\n                            and data analytics to design targeted marketing strategies that maximize\n                            budget efficiency and deliver optimal ROI.", "We begin by analyzing your target market, competitors, and current brand positioning to extract actionable insights.")
our_approach_html = our_approach_html.replace("Experienced Professional Team", "Strategic Planning")
our_approach_html = our_approach_html.replace("Our team consists of skilled digital marketing experts with extensive experience across\n                            various industries,\n                            capable of managing campaigns from planning to execution and optimization with\n                            measurable\n                            results.", "Based on our findings, we formulate a comprehensive activation plan that aligns with your specific objectives.")
our_approach_html = our_approach_html.replace("Customized Solutions for Your Business", "Execution & Activation")
our_approach_html = our_approach_html.replace("We\n                            understand that every business is unique.\n                            Therefore, we provide tailored marketing strategies aligned with your specific business\n                            goals and target audience characteristics.", "We deploy the strategy across selected channels, ensuring brand consistency and maximizing audience engagement.")
our_approach_html = our_approach_html.replace("Control", "Evaluation & Reporting")
our_approach_html = our_approach_html.replace("Weekly optimization loops and governance dashboards to ensure KPIs remain on target.", "We continuously monitor campaign performance, adjusting tactics as necessary to optimize outcomes and provide detailed reports.")

# Now create the "Activation That Delivers Results" section
metrics_html = """
        <!-- Activation That Delivers Results Section -->
        <section class="py-20 md:py-32 relative overflow-hidden bg-gradient-to-br from-[#EEB902]/10 to-[#BCE4D0]/40">
            <div class="absolute -top-40 -right-40 w-96 h-96 bg-[#EEB902]/20 rounded-full blur-[100px] pointer-events-none"></div>
            <div class="absolute -bottom-40 -left-40 w-96 h-96 bg-[#BCE4D0]/30 rounded-full blur-[100px] pointer-events-none"></div>
            <div class="max-w-7xl mx-auto px-6 relative z-10">
                <div class="grid grid-cols-1 lg:grid-cols-2 gap-16 items-center">
                    <div data-aos="fade-right">
                        <span class="text-accent-dark font-bold tracking-wider uppercase text-sm mb-4 block">Proven Metrics</span>
                        <h2 class="text-3xl md:text-5xl font-bold font-display text-primary-black mb-6">Activation That Delivers Results</h2>
                        <p class="text-slate-600 text-lg font-body mb-8 leading-relaxed">Our brand activation strategies are designed to move the needle where it matters most. We focus on key performance indicators that translate directly to your bottom line.</p>
                    </div>
                    <div class="grid grid-cols-2 gap-6" data-aos="fade-left">
                        <div class="bg-white/80 backdrop-blur-sm p-6 rounded-2xl border border-white/50 shadow-sm hover:shadow-md transition-shadow">
                            <div class="w-12 h-12 rounded-xl bg-primary-black flex items-center justify-center text-accent mb-4">
                                <span class="material-symbols-outlined">visibility</span>
                            </div>
                            <h4 class="text-4xl font-bold font-display text-primary-black mb-2">35%</h4>
                            <p class="text-sm text-slate-500 font-bold uppercase tracking-wide">Brand Awareness</p>
                        </div>
                        <div class="bg-white/80 backdrop-blur-sm p-6 rounded-2xl border border-white/50 shadow-sm hover:shadow-md transition-shadow mt-8">
                            <div class="w-12 h-12 rounded-xl bg-primary-black flex items-center justify-center text-accent mb-4">
                                <span class="material-symbols-outlined">favorite</span>
                            </div>
                            <h4 class="text-4xl font-bold font-display text-primary-black mb-2">2.5x</h4>
                            <p class="text-sm text-slate-500 font-bold uppercase tracking-wide">Engagement Rate</p>
                        </div>
                        <div class="bg-white/80 backdrop-blur-sm p-6 rounded-2xl border border-white/50 shadow-sm hover:shadow-md transition-shadow">
                            <div class="w-12 h-12 rounded-xl bg-primary-black flex items-center justify-center text-accent mb-4">
                                <span class="material-symbols-outlined">shopping_cart</span>
                            </div>
                            <h4 class="text-4xl font-bold font-display text-primary-black mb-2">40%</h4>
                            <p class="text-sm text-slate-500 font-bold uppercase tracking-wide">Conversion Rate</p>
                        </div>
                        <div class="bg-white/80 backdrop-blur-sm p-6 rounded-2xl border border-white/50 shadow-sm hover:shadow-md transition-shadow mt-8">
                            <div class="w-12 h-12 rounded-xl bg-primary-black flex items-center justify-center text-accent mb-4">
                                <span class="material-symbols-outlined">thumb_up</span>
                            </div>
                            <h4 class="text-4xl font-bold font-display text-primary-black mb-2">90%</h4>
                            <p class="text-sm text-slate-500 font-bold uppercase tracking-wide">Sentiment Analysis</p>
                        </div>
                    </div>
                </div>
            </div>
        </section>
"""

with open(r"c:\Users\FOODSTOCKS\OneDrive\Dokumen\Foodstocks\UI\brand-activation.html", "r", encoding="utf-8") as f:
    text = f.read()

# Use regex to find the existing un-modified section in brand-activation.html
import re
pattern = re.compile(r'<section[^>]*class="py-24 px-6 bg-vibrant-navy-gradient text-white[^>]*>.*?</section>', re.DOTALL)
match = pattern.search(text)

if match:
    new_text = text[:match.start()] + our_approach_html + "\n\n" + metrics_html + "\n\n" + text[match.end():]
    with open(r"c:\Users\FOODSTOCKS\OneDrive\Dokumen\Foodstocks\UI\brand-activation.html", "w", encoding="utf-8") as f:
        f.write(new_text)
    print("SUCCESS! Recovered and inserted sections.")
else:
    print("FAIL: Could not find the old Our Approach section to replace")
