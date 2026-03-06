import os
import re

def reconstruct_html():
    directory = r'd:\DIU\ALL SEMESTER\SPRING_24\soft_pro3\daverse-rides'
    with open(os.path.join(directory, 'index.html'), 'r', encoding='utf-8') as f:
        idx_content = f.read()

    # Extract master parts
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
    master_footer = re.search(r'<!-- Footer -->.*?</footer>', idx_content, re.DOTALL).group(0)

    html_files = [f for f in os.listdir(directory) if f.endswith('.html') and f not in ['index.html', 'partners.html']]

    for filename in html_files:
        # Generate Titles
        page_title = filename.replace('.html', '').replace('-', ' ').title()

        # Generate Main contents
        main_content = f"""
    <main class="min-h-[60vh] py-24 bg-teseryBg">
        <div class="grid-container flex items-center justify-center flex-col text-center space-y-6">
            <h1 class="text-4xl md:text-6xl font-black uppercase font-heading tracking-tighter text-black">{page_title}</h1>
            <p class="text-textLight text-lg max-w-2xl">This page is currently being updated for the 2026 fleet. Check back soon for the ultimate {page_title.lower()} experience.</p>
            <a href="index.html" class="tesery-btn mt-8 inline-block">Return to Home</a>
        </div>
    </main>
"""
        
        if filename == 'explore.html':
            main_content = """
    <main class="bg-teseryBg text-textMain pb-24">
        <!-- Page Header -->
        <div class="bg-black text-white pt-16 pb-20 px-6">
            <div class="max-w-[1440px] mx-auto text-center space-y-6">
                <h1 class="text-4xl md:text-6xl font-black uppercase font-heading tracking-tighter">Explore <span class="text-teseryBlue">The Fleet</span></h1>
                <p class="text-gray-400 text-lg max-w-2xl mx-auto">Discover the pinnacle of performance. Filter through our massive catalog of premium parts, full models, and exclusive garage apparel.</p>
            </div>
        </div>

        <!-- Catalog Container -->
        <div class="max-w-[1440px] mx-auto px-6 lg:px-12 -mt-10">
            <div class="flex flex-col lg:flex-row gap-12 items-start relative">
                
                <!-- Sidebar Filters -->
                <aside class="w-full lg:w-1/4 bg-white p-8 rounded-2xl shadow-xl border border-gray-100 flex-shrink-0 sticky top-32 z-30">
                    <div class="flex items-center justify-between mb-8 pb-6 border-b border-gray-100">
                        <h3 class="text-sm font-black uppercase tracking-widest flex items-center gap-2">
                            <i data-lucide="sliders-horizontal" class="w-4 h-4 text-teseryBlue"></i> Filters
                        </h3>
                        <button class="text-[10px] font-bold uppercase text-gray-400 hover:text-teseryBlue transition-colors">Clear All</button>
                    </div>

                    <!-- Filter Group (Brand) -->
                    <div class="mb-8">
                        <h4 class="text-xs font-black uppercase tracking-widest text-[#666] mb-4">Brands</h4>
                        <div class="space-y-3">
                            <label class="flex items-center gap-3 cursor-pointer group">
                                <div class="w-5 h-5 border-2 border-gray-200 rounded flex items-center justify-center group-hover:border-teseryBlue transition-colors">
                                    <i data-lucide="check" class="w-3 h-3 text-teseryBlue opacity-0"></i>
                                </div>
                                <span class="text-sm font-bold text-black uppercase tracking-wider">Yamaha Racing</span>
                                <span class="ml-auto text-[10px] font-bold text-gray-300">42</span>
                            </label>
                            <label class="flex items-center gap-3 cursor-pointer group">
                                <div class="w-5 h-5 border-2 border-gray-200 rounded flex items-center justify-center group-hover:border-teseryBlue transition-colors">
                                    <i data-lucide="check" class="w-3 h-3 text-teseryBlue opacity-0"></i>
                                </div>
                                <span class="text-sm font-bold text-black uppercase tracking-wider">Honda Genuine</span>
                                <span class="ml-auto text-[10px] font-bold text-gray-300">38</span>
                            </label>
                            <label class="flex items-center gap-3 cursor-pointer group">
                                <div class="w-5 h-5 border-2 border-gray-200 rounded flex items-center justify-center group-hover:border-teseryBlue transition-colors">
                                    <i data-lucide="check" class="w-3 h-3 text-teseryBlue opacity-0"></i>
                                </div>
                                <span class="text-sm font-bold text-black uppercase tracking-wider">Kawasaki Mods</span>
                                <span class="ml-auto text-[10px] font-bold text-gray-300">19</span>
                            </label>
                        </div>
                    </div>

                    <!-- Filter Group (Category) -->
                    <div class="mb-8">
                        <h4 class="text-xs font-black uppercase tracking-widest text-[#666] mb-4">Categories</h4>
                        <div class="space-y-3">
                            <label class="flex items-center gap-3 cursor-pointer group">
                                <div class="w-5 h-5 border-2 border-teseryBlue bg-teseryBlue rounded flex items-center justify-center transition-colors">
                                    <i data-lucide="check" class="w-3 h-3 text-white"></i>
                                </div>
                                <span class="text-sm font-bold text-black uppercase tracking-wider">Performance</span>
                            </label>
                            <label class="flex items-center gap-3 cursor-pointer group">
                                <div class="w-5 h-5 border-2 border-gray-200 rounded flex items-center justify-center group-hover:border-teseryBlue transition-colors">
                                    <i data-lucide="check" class="w-3 h-3 text-teseryBlue opacity-0"></i>
                                </div>
                                <span class="text-sm font-bold text-black uppercase tracking-wider">Aesthetics</span>
                            </label>
                            <label class="flex items-center gap-3 cursor-pointer group">
                                <div class="w-5 h-5 border-2 border-gray-200 rounded flex items-center justify-center group-hover:border-teseryBlue transition-colors">
                                    <i data-lucide="check" class="w-3 h-3 text-teseryBlue opacity-0"></i>
                                </div>
                                <span class="text-sm font-bold text-black uppercase tracking-wider">Electronics</span>
                            </label>
                        </div>
                    </div>

                    <!-- Price Range -->
                    <div>
                        <h4 class="text-xs font-black uppercase tracking-widest text-[#666] mb-6">Price Range</h4>
                        <div class="h-1 bg-gray-200 w-full mb-6 relative">
                            <div class="absolute left-1/4 right-0 top-0 h-full bg-teseryBlue"></div>
                            <div class="w-4 h-4 bg-white border-2 border-teseryBlue rounded-full absolute -top-1.5 left-1/4 -translate-x-1/2 cursor-pointer shadow"></div>
                            <div class="w-4 h-4 bg-white border-2 border-teseryBlue rounded-full absolute -top-1.5 right-0 translate-x-1/2 cursor-pointer shadow"></div>
                        </div>
                        <div class="flex items-center justify-between text-[11px] font-bold uppercase text-black">
                            <span>$250</span>
                            <span>$1,000+</span>
                        </div>
                    </div>
                </aside>

                <!-- Product Grid -->
                <div class="flex-1 w-full pt-10">
                    <div class="flex items-center justify-between mb-8">
                        <p class="text-[12px] font-black uppercase tracking-widest text-[#666]">Showing 1-12 of 124 Results</p>
                        <select class="bg-white border text-[11px] font-bold uppercase tracking-widest px-4 py-2 border-gray-200 focus:outline-none focus:border-teseryBlue rounded-lg cursor-pointer">
                            <option>Sort By: Best Selling</option>
                            <option>Sort By: Price, Low to High</option>
                            <option>Sort By: Price, High to Low</option>
                            <option>Sort By: Newest Arrivals</option>
                        </select>
                    </div>

                    <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-8">
                        <!-- Product 1 -->
                        <div class="group flex flex-col space-y-4 bg-white p-6 rounded-2xl shadow-sm border border-gray-100 hover:shadow-2xl hover:border-teseryBlue/50 transition-all duration-300">
                            <div class="relative aspect-[4/3] bg-gray-50 rounded-xl overflow-hidden flex items-center justify-center cursor-pointer">
                                <span class="absolute top-3 left-3 bg-red-600 text-white text-[9px] font-black uppercase px-2 py-0.5 rounded z-10">HOT</span>
                                <div class="absolute top-3 right-3 w-8 h-8 bg-white/80 backdrop-blur rounded-full flex items-center justify-center shadow hover:bg-black hover:text-white transition-colors cursor-pointer z-10"><i data-lucide="heart" class="w-4 h-4"></i></div>
                                <img src="https://images.unsplash.com/photo-1599819811279-d5ad9cccf838?auto=format&fit=crop&w=400" class="w-full h-full object-contain p-4 group-hover:scale-110 transition-transform duration-700">
                            </div>
                            <div class="space-y-2 mt-2">
                                <p class="text-[10px] font-black uppercase tracking-widest text-teseryBlue">Yamaha Racing</p>
                                <h5 class="text-[14px] font-black uppercase leading-snug tracking-tight text-black line-clamp-2 cursor-pointer hover:text-teseryBlue transition-colors">MT-Series Quick Shifter Pro</h5>
                                <div class="flex items-center justify-between pt-2">
                                    <div class="flex items-center gap-2">
                                        <span class="text-[16px] font-black text-black block">$349.00</span>
                                        <span class="text-[11px] font-bold text-gray-300 line-through">$429.00</span>
                                    </div>
                                    <button class="w-10 h-10 bg-black text-white hover:bg-teseryBlue rounded-xl flex items-center justify-center transition-all">
                                        <i data-lucide="plus" class="w-5 h-5"></i>
                                    </button>
                                </div>
                            </div>
                        </div>

                        <!-- Product 2 -->
                        <div class="group flex flex-col space-y-4 bg-white p-6 rounded-2xl shadow-sm border border-gray-100 hover:shadow-2xl hover:border-teseryBlue/50 transition-all duration-300">
                            <div class="relative aspect-[4/3] bg-gray-50 rounded-xl overflow-hidden flex items-center justify-center cursor-pointer">
                                <span class="absolute top-3 left-3 bg-teseryBlue text-white text-[9px] font-black uppercase px-2 py-0.5 rounded z-10">NEW</span>
                                <div class="absolute top-3 right-3 w-8 h-8 bg-white/80 backdrop-blur rounded-full flex items-center justify-center shadow hover:bg-black hover:text-white transition-colors cursor-pointer z-10"><i data-lucide="heart" class="w-4 h-4"></i></div>
                                <img src="https://images.unsplash.com/photo-1558981403-c5f91cbcf523?auto=format&fit=crop&w=400" class="w-full h-full object-contain p-4 group-hover:scale-110 transition-transform duration-700">
                            </div>
                            <div class="space-y-2 mt-2">
                                <p class="text-[10px] font-black uppercase tracking-widest text-teseryBlue">Honda Genuine</p>
                                <h5 class="text-[14px] font-black uppercase leading-snug tracking-tight text-black line-clamp-2 cursor-pointer hover:text-teseryBlue transition-colors">CBR Carbon Fiber Winglets</h5>
                                <div class="flex items-center justify-between pt-2">
                                    <div class="flex items-center gap-2">
                                        <span class="text-[16px] font-black text-black block">$289.00</span>
                                    </div>
                                    <button class="w-10 h-10 bg-black text-white hover:bg-teseryBlue rounded-xl flex items-center justify-center transition-all">
                                        <i data-lucide="plus" class="w-5 h-5"></i>
                                    </button>
                                </div>
                            </div>
                        </div>

                        <!-- Product 3 -->
                        <div class="group flex flex-col space-y-4 bg-white p-6 rounded-2xl shadow-sm border border-gray-100 hover:shadow-2xl hover:border-teseryBlue/50 transition-all duration-300">
                            <div class="relative aspect-[4/3] bg-gray-50 rounded-xl overflow-hidden flex items-center justify-center cursor-pointer">
                                <div class="absolute top-3 right-3 w-8 h-8 bg-white/80 backdrop-blur rounded-full flex items-center justify-center shadow hover:bg-black hover:text-white transition-colors cursor-pointer z-10"><i data-lucide="heart" class="w-4 h-4 text-red-500 fill-red-500"></i></div>
                                <img src="https://images.unsplash.com/photo-1510003051410-b960d7042a92?auto=format&fit=crop&w=400" class="w-full h-full object-contain p-4 group-hover:scale-110 transition-transform duration-700">
                            </div>
                            <div class="space-y-2 mt-2">
                                <p class="text-[10px] font-black uppercase tracking-widest text-teseryBlue">Kawasaki Mods</p>
                                <h5 class="text-[14px] font-black uppercase leading-snug tracking-tight text-black line-clamp-2 cursor-pointer hover:text-teseryBlue transition-colors">Ninja Full Titanium Exhaust System</h5>
                                <div class="flex items-center justify-between pt-2">
                                    <div class="flex items-center gap-2">
                                        <span class="text-[16px] font-black text-black block">$1,299.00</span>
                                        <span class="text-[11px] font-bold text-gray-300 line-through">$1,499.00</span>
                                    </div>
                                    <button class="w-10 h-10 bg-black text-white hover:bg-teseryBlue rounded-xl flex items-center justify-center transition-all">
                                        <i data-lucide="plus" class="w-5 h-5"></i>
                                    </button>
                                </div>
                            </div>
                        </div>

                        <!-- Product 4 -->
                        <div class="group flex flex-col space-y-4 bg-white p-6 rounded-2xl shadow-sm border border-gray-100 hover:shadow-2xl hover:border-teseryBlue/50 transition-all duration-300">
                            <div class="relative aspect-[4/3] bg-gray-50 rounded-xl overflow-hidden flex items-center justify-center cursor-pointer">
                                <img src="https://images.unsplash.com/photo-1591637333184-19aa84b3e01f?auto=format&fit=crop&w=400" class="w-full h-full object-contain p-4 group-hover:scale-110 transition-transform duration-700">
                            </div>
                            <div class="space-y-2 mt-2">
                                <p class="text-[10px] font-black uppercase tracking-widest text-teseryBlue">BMW Motorrad</p>
                                <h5 class="text-[14px] font-black uppercase leading-snug tracking-tight text-black line-clamp-2 cursor-pointer hover:text-teseryBlue transition-colors">S1000RR Performance Screen</h5>
                                <div class="flex items-center justify-between pt-2">
                                    <div class="flex items-center gap-2">
                                        <span class="text-[16px] font-black text-black block">$189.00</span>
                                    </div>
                                    <button class="w-10 h-10 bg-black text-white hover:bg-teseryBlue rounded-xl flex items-center justify-center transition-all">
                                        <i data-lucide="plus" class="w-5 h-5"></i>
                                    </button>
                                </div>
                            </div>
                        </div>
                        
                        <!-- Product 5 -->
                        <div class="group flex flex-col space-y-4 bg-white p-6 rounded-2xl shadow-sm border border-gray-100 hover:shadow-2xl hover:border-teseryBlue/50 transition-all duration-300">
                            <div class="relative aspect-[4/3] bg-gray-50 rounded-xl overflow-hidden flex items-center justify-center cursor-pointer">
                                <span class="absolute top-3 left-3 bg-red-600 text-white text-[9px] font-black uppercase px-2 py-0.5 rounded z-10">HOT</span>
                                <img src="https://images.unsplash.com/photo-1525609004556-c46c7d6cf048?auto=format&fit=crop&w=400" class="w-full h-full object-contain p-4 group-hover:scale-110 transition-transform duration-700">
                            </div>
                            <div class="space-y-2 mt-2">
                                <p class="text-[10px] font-black uppercase tracking-widest text-teseryBlue">Suzuki Racing</p>
                                <h5 class="text-[14px] font-black uppercase leading-snug tracking-tight text-black line-clamp-2 cursor-pointer hover:text-teseryBlue transition-colors">GSX-R Frame Sliders V2</h5>
                                <div class="flex items-center justify-between pt-2">
                                    <div class="flex items-center gap-2">
                                        <span class="text-[16px] font-black text-black block">$129.00</span>
                                    </div>
                                    <button class="w-10 h-10 bg-black text-white hover:bg-teseryBlue rounded-xl flex items-center justify-center transition-all">
                                        <i data-lucide="plus" class="w-5 h-5"></i>
                                    </button>
                                </div>
                            </div>
                        </div>

                        <!-- Product 6 -->
                        <div class="group flex flex-col space-y-4 bg-white p-6 rounded-2xl shadow-sm border border-gray-100 hover:shadow-2xl hover:border-teseryBlue/50 transition-all duration-300">
                            <div class="relative aspect-[4/3] bg-gray-50 rounded-xl overflow-hidden flex items-center justify-center cursor-pointer">
                                <img src="https://images.unsplash.com/photo-1588943211342-08a917737f11?auto=format&fit=crop&w=400" class="w-full h-full object-contain p-4 group-hover:scale-110 transition-transform duration-700">
                            </div>
                            <div class="space-y-2 mt-2">
                                <p class="text-[10px] font-black uppercase tracking-widest text-teseryBlue">Yamaha Racing</p>
                                <h5 class="text-[14px] font-black uppercase leading-snug tracking-tight text-black line-clamp-2 cursor-pointer hover:text-teseryBlue transition-colors">R-Series LED Turn Signals</h5>
                                <div class="flex items-center justify-between pt-2">
                                    <div class="flex items-center gap-2">
                                        <span class="text-[16px] font-black text-black block">$89.00</span>
                                        <span class="text-[11px] font-bold text-gray-300 line-through">$109.00</span>
                                    </div>
                                    <button class="w-10 h-10 bg-black text-white hover:bg-teseryBlue rounded-xl flex items-center justify-center transition-all">
                                        <i data-lucide="plus" class="w-5 h-5"></i>
                                    </button>
                                </div>
                            </div>
                        </div>
                    </div>

                    <!-- Pagination -->
                    <div class="mt-16 flex items-center justify-center gap-2">
                        <button class="w-10 h-10 border border-gray-200 rounded-xl flex items-center justify-center text-gray-400 hover:border-black hover:text-black transition-all">
                            <i data-lucide="chevron-left" class="w-4 h-4"></i>
                        </button>
                        <button class="w-10 h-10 border border-black bg-black rounded-xl flex items-center justify-center text-white font-bold transition-all">1</button>
                        <button class="w-10 h-10 border border-gray-200 rounded-xl flex items-center justify-center text-black font-bold hover:border-black transition-all">2</button>
                        <button class="w-10 h-10 border border-gray-200 rounded-xl flex items-center justify-center text-black font-bold hover:border-black transition-all">3</button>
                        <span class="px-2 font-black text-gray-300">...</span>
                        <button class="w-10 h-10 border border-gray-200 rounded-xl flex items-center justify-center text-gray-400 hover:border-black hover:text-black transition-all">
                            <i data-lucide="chevron-right" class="w-4 h-4"></i>
                        </button>
                    </div>

                </div>
            </div>
        </div>
    </main>
"""
        elif filename == 'about-us.html':
            main_content = """
    <main class="bg-white text-textMain">
        <section class="relative h-[60vh] flex items-center justify-center bg-black overflow-hidden">
            <img src="./assets/images/pexels-green-20009044.jpg" class="absolute inset-0 w-full h-full object-cover opacity-60 ken-burns">
            <div class="absolute inset-0 bg-gradient-to-t from-black via-transparent to-transparent"></div>
            <div class="relative z-10 text-center px-6 space-y-6 max-w-4xl mx-auto">
                <span class="text-teseryBlue text-[10px] font-black uppercase tracking-widest bg-white/10 px-4 py-1.5 rounded backdrop-blur">Our Story</span>
                <h1 class="text-5xl md:text-7xl font-black text-white uppercase font-heading tracking-tighter">Beyond The <span class="text-teseryBlue">Ride</span></h1>
                <p class="text-lg text-gray-300 font-medium">We design, source, and engineer the ultimate premium add-ons for the modern motorcycle fleet. At Daverse, the pursuit of perfection never stops.</p>
            </div>
        </section>

        <section class="py-24 grid-container">
            <div class="flex flex-col lg:flex-row items-center gap-16">
                <div class="lg:w-1/2 space-y-8">
                    <h2 class="text-4xl font-black uppercase font-heading tracking-tighter leading-tight">Engineering <br><span class="text-teseryBlue">Excellence</span></h2>
                    <p class="text-textLight text-lg">Since 2018, Daverse Rides has been at the forefront of motorcycle styling and performance. We noticed a gap in the market for premium, precision-engineered parts that match the aesthetic of top-tier factory models.</p>
                    <p class="text-textLight text-lg">Today, our global fleet encompasses over 120+ partnered service hubs, providing elite riders with unparalleled hardware.</p>
                    
                    <div class="grid grid-cols-2 gap-8 pt-6">
                        <div class="space-y-2 border-l-2 border-teseryBlue pl-6">
                            <p class="text-4xl font-black text-black">15k+</p>
                            <p class="text-[10px] font-black uppercase tracking-widest text-[#666]">Happy Riders</p>
                        </div>
                        <div class="space-y-2 border-l-2 border-teseryBlue pl-6">
                            <p class="text-4xl font-black text-black">8+</p>
                            <p class="text-[10px] font-black uppercase tracking-widest text-[#666]">Years Experience</p>
                        </div>
                    </div>
                </div>
                <div class="lg:w-1/2 aspect-square relative group">
                    <div class="absolute inset-0 bg-teseryBlue translate-x-4 translate-y-4 rounded-3xl transition-transform group-hover:translate-x-6 group-hover:translate-y-6"></div>
                    <img src="./assets/images/giorgio-de-angelis.jpg" class="relative z-10 w-full h-full object-cover rounded-3xl grayscale hover:grayscale-0 transition-all duration-700">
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
    <title>{page_title} | Daverse Rides</title>
    <link rel="shortcut icon" href="./favicon.svg" type="image/svg+xml">
    {master_head}
</head>
<body class="bg-white text-textMain font-sans overflow-x-hidden">
{master_header}
{main_content}
{master_footer}
{master_globals}
{master_scripts_footer}
</body>
</html>
"""

        with open(os.path.join(directory, filename), 'w', encoding='utf-8') as f:
            f.write(final_html)
    print("Reconstructed all HTML files!")

if __name__ == "__main__":
    reconstruct_html()
