import base64
import os
import glob

artifact_dir = r"C:\Users\FOODSTOCKS\.gemini\antigravity\brain\4434d2a9-8f5c-4d34-bd8f-0467ecbb033f"

def get_latest_image(prefix):
    files = glob.glob(os.path.join(artifact_dir, f"{prefix}_*.png"))
    if not files: return ""
    files.sort(key=os.path.getmtime, reverse=True)
    with open(files[0], "rb") as f:
        return "data:image/png;base64," + base64.b64encode(f.read()).decode("utf-8")

img_digital_ads = get_latest_image("digital_ads_graphic")
img_social_media = get_latest_image("social_media_graphic")
img_kol = get_latest_image("kol_management_graphic")
img_seo = get_latest_image("seo_graphic")
img_website = get_latest_image("website_service_graphic")
img_ecommerce = get_latest_image("ecommerce_graphic")

html_content = f"""
        <!-- Our Services Section -->
        <section id="services" class="py-24 px-6 bg-slate-50 relative">
            <div class="max-w-7xl mx-auto">
                <div class="text-center mb-16 max-w-3xl mx-auto" data-aos="fade-up">
                    <span class="text-accent font-bold tracking-wider uppercase text-sm mb-4 block">Comprehensive Solutions</span>
                    <h2 class="text-3xl md:text-5xl font-bold font-display text-primary-black mb-6">Our Services: From Organic to Targeted Ads</h2>
                    <p class="text-slate-600 text-lg font-body">Complete digital activation services tailored to elevate your brand presence and drive measurable growth across all channels.</p>
                </div>

                <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
                
                    <!-- Digital Ads -->
                    <div class="group bg-white rounded-refined shadow-sm hover:shadow-[0_0_20px_rgba(230,195,19,0.2)] transition-all duration-300 border border-slate-100 overflow-hidden" data-aos="fade-up" data-aos-delay="100">
                        <div class="h-48 bg-primary-black/5 relative overflow-hidden flex items-center justify-center p-4">
                            <img src="{img_digital_ads}" alt="Digital Ads" class="h-full object-contain group-hover:scale-105 transition-transform duration-500">
                        </div>
                        <div class="p-8">
                            <h3 class="text-2xl font-bold font-display text-primary-black mb-4 group-hover:text-primary-action transition-colors">Digital Ads</h3>
                            <p class="text-slate-600 font-body mb-6">Strategic paid campaigns across Google, Meta, and specialized platforms to capture high-intent audiences and maximize ROI.</p>
                        </div>
                    </div>

                    <!-- Social Media Management -->
                    <div class="group bg-white rounded-refined shadow-sm hover:shadow-[0_0_20px_rgba(230,195,19,0.2)] transition-all duration-300 border border-slate-100 overflow-hidden" data-aos="fade-up" data-aos-delay="200">
                        <div class="h-48 bg-primary-black/5 relative overflow-hidden flex items-center justify-center p-4">
                            <img src="{img_social_media}" alt="Social Media Management" class="h-full object-contain group-hover:scale-105 transition-transform duration-500">
                        </div>
                        <div class="p-8">
                            <h3 class="text-2xl font-bold font-display text-primary-black mb-4 group-hover:text-primary-action transition-colors">Social Media Management</h3>
                            <p class="text-slate-600 font-body mb-6">End-to-end management of your social profiles, engaging your audience with compelling content and community building.</p>
                        </div>
                    </div>

                    <!-- KOL Management -->
                    <div class="group bg-white rounded-refined shadow-sm hover:shadow-[0_0_20px_rgba(230,195,19,0.2)] transition-all duration-300 border border-slate-100 overflow-hidden" data-aos="fade-up" data-aos-delay="300">
                        <div class="h-48 bg-primary-black/5 relative overflow-hidden flex items-center justify-center p-4">
                            <img src="{img_kol}" alt="KOL Management" class="h-full object-contain group-hover:scale-105 transition-transform duration-500">
                        </div>
                        <div class="p-8">
                            <h3 class="text-2xl font-bold font-display text-primary-black mb-4 group-hover:text-primary-action transition-colors">KOL Management</h3>
                            <p class="text-slate-600 font-body mb-6">Connecting your brand with the right influencers and Key Opinion Leaders to drive authentic engagement and trust.</p>
                        </div>
                    </div>

                    <!-- SEO -->
                    <div class="group bg-white rounded-refined shadow-sm hover:shadow-[0_0_20px_rgba(230,195,19,0.2)] transition-all duration-300 border border-slate-100 overflow-hidden" data-aos="fade-up" data-aos-delay="400">
                        <div class="h-48 bg-primary-black/5 relative overflow-hidden flex items-center justify-center p-4">
                            <img src="{img_seo}" alt="SEO" class="h-full object-contain group-hover:scale-105 transition-transform duration-500">
                        </div>
                        <div class="p-8">
                            <h3 class="text-2xl font-bold font-display text-primary-black mb-4 group-hover:text-primary-action transition-colors">Search Engine Optimization</h3>
                            <p class="text-slate-600 font-body mb-6">Comprehensive strategies to improve your organic search rankings, driving high-quality traffic to your website sustainably.</p>
                        </div>
                    </div>

                    <!-- Website Service -->
                    <div class="group bg-white rounded-refined shadow-sm hover:shadow-[0_0_20px_rgba(230,195,19,0.2)] transition-all duration-300 border border-slate-100 overflow-hidden" data-aos="fade-up" data-aos-delay="500">
                        <div class="h-48 bg-primary-black/5 relative overflow-hidden flex items-center justify-center p-4">
                            <img src="{img_website}" alt="Website Service" class="h-full object-contain group-hover:scale-105 transition-transform duration-500">
                        </div>
                        <div class="p-8">
                            <h3 class="text-2xl font-bold font-display text-primary-black mb-4 group-hover:text-primary-action transition-colors">Website Service</h3>
                            <p class="text-slate-600 font-body mb-6">Designing and developing high-performance, conversion-optimized websites that serve as the foundation of your digital activation.</p>
                        </div>
                    </div>

                    <!-- E-Commerce Management -->
                    <div class="group bg-white rounded-refined shadow-sm hover:shadow-[0_0_20px_rgba(230,195,19,0.2)] transition-all duration-300 border border-slate-100 overflow-hidden" data-aos="fade-up" data-aos-delay="600">
                        <div class="h-48 bg-primary-black/5 relative overflow-hidden flex items-center justify-center p-4">
                            <img src="{img_ecommerce}" alt="E-Commerce Management" class="h-full object-contain group-hover:scale-105 transition-transform duration-500">
                        </div>
                        <div class="p-8">
                            <h3 class="text-2xl font-bold font-display text-primary-black mb-4 group-hover:text-primary-action transition-colors">E-Commerce Management</h3>
                            <p class="text-slate-600 font-body mb-6">Optimizing your marketplace presence, product listings, and digital storefronts to maximize sales and customer retention.</p>
                        </div>
                    </div>

                </div>
            </div>
        </section>
"""

with open(r"c:\Users\FOODSTOCKS\OneDrive\Dokumen\Foodstocks\UI\brand-activation.html", "r", encoding="utf-8") as f:
    text = f.read()

insert_pos = text.find("</section>", text.find("Activation That Delivers Results")) + 10
if insert_pos > 10:
    new_text = text[:insert_pos] + "\n" + html_content + text[insert_pos:]
    with open(r"c:\Users\FOODSTOCKS\OneDrive\Dokumen\Foodstocks\UI\brand-activation.html", "w", encoding="utf-8") as f:
        f.write(new_text)
    print("SUCCESS! Inserted Services HTML with encoded Base64 images.")
else:
    print("FAIL")
