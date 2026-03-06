import os
import re

def resurrect_partners():
    # 1. Grab parts from index.html
    directory = r'd:\DIU\ALL SEMESTER\SPRING_24\soft_pro3\daverse-rides'
    with open(os.path.join(directory, 'index.html'), 'r', encoding='utf-8') as f:
        idx_content = f.read()
    
    # Extract pieces using the logic from fix_headers.py
    master_head = re.search(r'<!-- Fonts:.*?</head>', idx_content, re.DOTALL).group(0).replace('</head>', '').strip()
    master_header = re.search(r'<!-- Top Announcement Bar.*?<!-- Header -->.*?<header.*?>.*?</header>', idx_content, re.DOTALL).group(0)
    master_globals_raw = re.search(r'<!-- Sticky Chat Assistant.*?<script type="module" src="./js/script.js"></script>', idx_content, re.DOTALL).group(0)
    master_globals = master_globals_raw.split('<script type="module" src="./js/script.js"></script>')[0].strip()

    master_scripts_footer = """
    <script type="module" src="./js/script.js"></script>
    <script>
        document.addEventListener('DOMContentLoaded', function() {
            if (document.querySelector('.announcement-slider')) {
                new Swiper('.announcement-slider', {
                    loop: true, speed: 800, autoplay: { delay: 4000, disableOnInteraction: false },
                    navigation: { nextEl: '.ann-next', prevEl: '.ann-prev' },
                });
            }
            if (typeof lucide !== 'undefined') lucide.createIcons();
        });
    </script>
    """
    
    # We also need the footer! The script fix_headers didn't replicate the footer, only the globals.
    # Where is the footer in index.html?
    master_footer = re.search(r'<!-- Footer -->.*?</footer>', idx_content, re.DOTALL).group(0)

    # 2. Main content of partners.html
    partners_main = """
    <main>
        <!-- Cinematic Hero Section -->
        <section class="relative h-[80vh] w-full bg-black overflow-hidden flex items-center justify-center">
            <img src="C:/Users/Hridoy/.gemini/antigravity/brain/0a50624a-0d90-460e-8d16-bb7b3d4a13ea/partners_hero_cinematic_1772791372276.png" class="absolute inset-0 w-full h-full object-cover opacity-60 ken-burns" alt="Global Partnerships Cinematic Hero">
            <div class="absolute inset-0 bg-gradient-to-t from-black via-transparent to-transparent"></div>
            
            <div class="relative z-10 text-center space-y-8 px-6 max-w-4xl mx-auto">
                <span class="inline-block px-4 py-1.5 bg-teseryBlue text-white text-[10px] font-black uppercase tracking-widest rounded shadow-2xl">Elite Fleet Program</span>
                <h1 class="text-5xl md:text-7xl font-black text-white uppercase tracking-tighter leading-tight font-heading">
                    Master The <br><span class="text-teseryBlue">Global Market.</span>
                </h1>
                <p class="text-lg md:text-xl text-gray-300 font-medium max-w-2xl mx-auto">Join the Daverse Rides global network. Distribute premium performance parts, build certified hubs, and access elite media resources.</p>
                <div class="pt-4 flex flex-col sm:flex-row items-center justify-center gap-4">
                    <a href="#apply" class="tesery-btn w-full sm:w-auto text-center hover:bg-teseryBlue">Apply Now</a>
                    <a href="#paths" class="bg-white/10 backdrop-blur-sm text-white text-[13px] font-bold uppercase px-8 py-3 tracking-wider hover:bg-white/20 w-full sm:w-auto text-center border border-white/20 transition-colors">Explore Paths</a>
                </div>
            </div>
        </section>

        <!-- Partnership Paths -->
        <section id="paths" class="py-24 bg-white relative">
            <div class="grid-container space-y-16">
                <div class="max-w-2xl">
                    <h2 class="text-4xl font-black uppercase font-heading tracking-tighter mb-4">Partnership <span class="text-teseryBlue">Tiers</span></h2>
                    <p class="text-textLight text-lg">Choose the perfect tier that aligns with your business goals and join our rapidly growing elite fleet.</p>
                </div>

                <div class="grid grid-cols-1 md:grid-cols-3 gap-8">
                    <!-- Master Distribution -->
                    <div class="group bg-teseryBg p-10 rounded-2xl hover:bg-black transition-all duration-500 border border-gray-100 hover:border-black shadow-sm hover:shadow-2xl">
                        <div class="w-14 h-14 bg-white text-black rounded-full flex items-center justify-center mb-8 shadow-sm">
                            <i data-lucide="globe" class="w-6 h-6"></i>
                        </div>
                        <h3 class="text-xl font-black uppercase font-heading tracking-tight mb-4 group-hover:text-white">Master Distribution</h3>
                        <p class="text-sm font-medium opacity-70 mb-8 group-hover:text-white">For major wholesalers with established networks. Secure regional exclusivity and premium volume pricing.</p>
                        <ul class="space-y-3 text-[12px] font-bold uppercase tracking-widest text-[#666] group-hover:text-white/60">
                            <li class="flex items-center gap-2"><i data-lucide="check" class="w-4 h-4 text-teseryBlue"></i> Regional Exclusivity</li>
                            <li class="flex items-center gap-2"><i data-lucide="check" class="w-4 h-4 text-teseryBlue"></i> Bulk Pricing Tiers</li>
                            <li class="flex items-center gap-2"><i data-lucide="check" class="w-4 h-4 text-teseryBlue"></i> Priority Support</li>
                        </ul>
                    </div>

                    <!-- Certified Hubs -->
                    <div class="group bg-teseryBg p-10 rounded-2xl hover:bg-black transition-all duration-500 border border-gray-100 hover:border-black shadow-sm hover:shadow-2xl">
                        <div class="w-14 h-14 bg-white text-black rounded-full flex items-center justify-center mb-8 shadow-sm">
                            <i data-lucide="wrench" class="w-6 h-6"></i>
                        </div>
                        <h3 class="text-xl font-black uppercase font-heading tracking-tight mb-4 group-hover:text-white">Certified Hubs</h3>
                        <p class="text-sm font-medium opacity-70 mb-8 group-hover:text-white">For professional installation centers and premium garages. Become an official Daverse deployment point.</p>
                        <ul class="space-y-3 text-[12px] font-bold uppercase tracking-widest text-[#666] group-hover:text-white/60">
                            <li class="flex items-center gap-2"><i data-lucide="check" class="w-4 h-4 text-teseryBlue"></i> Official Certification</li>
                            <li class="flex items-center gap-2"><i data-lucide="check" class="w-4 h-4 text-teseryBlue"></i> Technical Training</li>
                            <li class="flex items-center gap-2"><i data-lucide="check" class="w-4 h-4 text-teseryBlue"></i> Local Referrals</li>
                        </ul>
                    </div>

                    <!-- Media Fleet -->
                    <div class="group bg-teseryBg p-10 rounded-2xl hover:bg-black transition-all duration-500 border border-gray-100 hover:border-black shadow-sm hover:shadow-2xl">
                        <div class="w-14 h-14 bg-white text-black rounded-full flex items-center justify-center mb-8 shadow-sm">
                            <i data-lucide="camera" class="w-6 h-6"></i>
                        </div>
                        <h3 class="text-xl font-black uppercase font-heading tracking-tight mb-4 group-hover:text-white">Media Fleet</h3>
                        <p class="text-sm font-medium opacity-70 mb-8 group-hover:text-white">For influencers, reviewers, and content creators. Test new prototypes and drive brand resonance.</p>
                        <ul class="space-y-3 text-[12px] font-bold uppercase tracking-widest text-[#666] group-hover:text-white/60">
                            <li class="flex items-center gap-2"><i data-lucide="check" class="w-4 h-4 text-teseryBlue"></i> Content Hardware</li>
                            <li class="flex items-center gap-2"><i data-lucide="check" class="w-4 h-4 text-teseryBlue"></i> Elite Commission</li>
                        </ul>
                    </div>
                </div>
            </div>
        </section>

        <!-- Benefits Stats -->
        <section class="py-24 bg-black text-white">
            <div class="grid-container">
                <div class="grid grid-cols-2 md:grid-cols-4 gap-12 text-center">
                    <div class="space-y-2">
                        <p class="text-5xl font-black font-heading text-teseryBlue">120+</p>
                        <p class="text-[10px] font-black uppercase tracking-widest opacity-50">Global Partners</p>
                    </div>
                    <div class="space-y-2">
                        <p class="text-5xl font-black font-heading text-teseryBlue">15%</p>
                        <p class="text-[10px] font-black uppercase tracking-widest opacity-50">Avg. Commission</p>
                    </div>
                    <div class="space-y-2">
                        <p class="text-5xl font-black font-heading text-teseryBlue">24/7</p>
                        <p class="text-[10px] font-black uppercase tracking-widest opacity-50">Strategy Support</p>
                    </div>
                    <div class="space-y-2">
                        <p class="text-5xl font-black font-heading text-teseryBlue">Top</p>
                        <p class="text-[10px] font-black uppercase tracking-widest opacity-50">Market Tier</p>
                    </div>
                </div>
            </div>
        </section>

        <!-- Application Form -->
        <section id="apply" class="py-32 bg-teseryBg">
            <div class="grid-container">
                <div class="flex flex-col lg:flex-row gap-20 items-center">
                    <div class="lg:w-1/2 space-y-8">
                        <h2 class="text-4xl md:text-6xl font-black font-heading uppercase tracking-tighter leading-tight">Apply to the <br><span class="text-teseryBlue">Elite Fleet.</span></h2>
                        <p class="text-textLight text-lg">We are selective about our partners. We look for technical expertise, brand alignment, and a passion for the ride.</p>
                        
                        <div class="space-y-8 pt-6">
                            <div class="flex items-center gap-4">
                                <div class="w-12 h-12 bg-white flex items-center justify-center rounded-xl shadow-sm text-teseryBlue flex-shrink-0">
                                    <i data-lucide="shield-check" class="w-6 h-6"></i>
                                </div>
                                <div>
                                    <h5 class="text-sm font-black uppercase tracking-widest mb-1">Authenticity Insured</h5>
                                    <p class="text-[13px] text-textLight">Your brand linked with the pinnacle of performance.</p>
                                </div>
                            </div>
                            <div class="flex items-center gap-4">
                                <div class="w-12 h-12 bg-white flex items-center justify-center rounded-xl shadow-sm text-teseryBlue flex-shrink-0">
                                    <i data-lucide="zap" class="w-6 h-6"></i>
                                </div>
                                <div>
                                    <h5 class="text-sm font-black uppercase tracking-widest mb-1">Rapid Onboarding</h5>
                                    <p class="text-[13px] text-textLight">Deployment of resources within 7 business days.</p>
                                </div>
                            </div>
                        </div>
                    </div>

                    <div class="lg:w-1/2 w-full">
                        <div class="bg-white p-10 lg:p-12 shadow-2xl rounded-2xl border border-gray-100">
                            <form class="space-y-6">
                                <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
                                    <div class="space-y-2">
                                        <label class="text-[10px] font-black uppercase tracking-widest text-gray-400">Full Name</label>
                                        <input type="text" placeholder="John Wick" class="w-full bg-teseryBg border-none px-6 py-4 text-xs font-bold outline-none focus:ring-2 focus:ring-teseryBlue/20 rounded-xl">
                                    </div>
                                    <div class="space-y-2">
                                        <label class="text-[10px] font-black uppercase tracking-widest text-gray-400">Email Address</label>
                                        <input type="email" placeholder="john@fleet.com" class="w-full bg-teseryBg border-none px-6 py-4 text-xs font-bold outline-none focus:ring-2 focus:ring-teseryBlue/20 rounded-xl">
                                    </div>
                                </div>
                                <div class="space-y-2">
                                    <label class="text-[10px] font-black uppercase tracking-widest text-gray-400">Company / Store Name</label>
                                    <input type="text" placeholder="Wick's Moto Garage" class="w-full bg-teseryBg border-none px-6 py-4 text-xs font-bold outline-none focus:ring-2 focus:ring-teseryBlue/20 rounded-xl">
                                </div>
                                <div class="space-y-2">
                                    <label class="text-[10px] font-black uppercase tracking-widest text-gray-400">Partnership Type</label>
                                    <select class="w-full bg-teseryBg border-none px-6 py-4 text-xs font-bold outline-none focus:ring-2 focus:ring-teseryBlue/20 rounded-xl appearance-none">
                                        <option>Master Distribution</option>
                                        <option>Installation Center</option>
                                        <option>Media & Influence</option>
                                        <option>Hardware Supplier</option>
                                    </select>
                                </div>
                                <div class="space-y-2">
                                    <label class="text-[10px] font-black uppercase tracking-widest text-gray-400">Proposal Summary</label>
                                    <textarea rows="4" placeholder="Tell us how you'll grow the Daverse mission..." class="w-full bg-teseryBg border-none px-6 py-4 text-xs font-bold outline-none focus:ring-2 focus:ring-teseryBlue/20 rounded-xl resize-none"></textarea>
                                </div>
                                <button type="submit" class="w-full bg-black text-white py-5 px-8 font-black uppercase tracking-[0.2em] text-[12px] hover:bg-teseryBlue transition-all rounded-xl shadow-xl">Submit Portfolio</button>
                            </form>
                        </div>
                    </div>
                </div>
            </div>
        </section>
    </main>
    """

    final_html = f"""<!DOCTYPE html>
<html lang="en" class="scroll-smooth">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Global Partnerships | Daverse Rides</title>
    <link rel="shortcut icon" href="./favicon.svg" type="image/svg+xml">
    {master_head}
</head>
<body class="bg-white text-textMain font-sans overflow-x-hidden">
{master_header}
{partners_main}
{master_footer}
{master_globals}
{master_scripts_footer}
</body>
</html>
"""

    with open(os.path.join(directory, 'partners.html'), 'w', encoding='utf-8') as f:
        f.write(final_html)
    print("partners.html resurrected fully!")

if __name__ == "__main__":
    resurrect_partners()
