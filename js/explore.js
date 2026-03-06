import products from "./products.js";

document.addEventListener("DOMContentLoaded", () => {
    // -- Selectors --
    const grid = document.getElementById("explore-product-grid");
    const paginationContainer = document.getElementById("explore-pagination-container");
    const sortSelect = document.querySelector("select");
    const clearBtn = document.querySelector("aside button"); // "Clear All"
    
    // -- Filters Selectors --
    const brandLabels = document.querySelectorAll("aside .mb-8:nth-of-type(1) label");
    const categoryLabels = document.querySelectorAll("aside .mb-8:nth-of-type(2) label");

    if (!grid || !paginationContainer) return;

    // -- State --
    let activeBrands = [];
    let activeCategories = [];
    let maxPrice = 1000;
    let sortBy = "best"; // best, low, high, new
    let currentPage = 1;
    const itemsPerPage = 6;

    let filteredItems = [...products];

    // -- Helpers --
    function toggleFilter(label, type) {
        const text = label.querySelector("span").textContent.toLowerCase().trim();
        const checkbox = label.querySelector(".w-5");
        const icon = checkbox.querySelector("i");
        
        let targetArray = type === "brand" ? activeBrands : activeCategories;
        
        const index = targetArray.findIndex(x => text.includes(x));
        
        if (index > -1) {
            // Remove
            targetArray.splice(index, 1);
            checkbox.classList.remove("border-teseryBlue", "bg-teseryBlue");
            checkbox.classList.add("border-gray-200");
            icon.classList.remove("text-white");
            icon.classList.add("text-teseryBlue", "opacity-0");
        } else {
            // Add
            // Simplify brand/cat names for matching
            const keyword = text.split(' ')[0]; // E.g., "yamaha racing" -> "yamaha"
            targetArray.push(keyword);
            checkbox.classList.remove("border-gray-200");
            checkbox.classList.add("border-teseryBlue", "bg-teseryBlue");
            icon.classList.remove("text-teseryBlue", "opacity-0");
            icon.classList.add("text-white");
        }
        
        applyFilters();
    }

    // -- Bindings --
    brandLabels.forEach(label => {
        // Reset defaults
        const checkbox = label.querySelector(".w-5");
        const icon = checkbox.querySelector("i");
        checkbox.classList.remove("border-teseryBlue", "bg-teseryBlue");
        checkbox.classList.add("border-gray-200");
        icon.classList.remove("text-white");
        icon.classList.add("text-teseryBlue", "opacity-0");

        label.addEventListener("click", (e) => {
            e.preventDefault();
            toggleFilter(label, "brand");
        });
    });

    categoryLabels.forEach(label => {
        // Reset defaults (performance was checked by default in HTML)
        const checkbox = label.querySelector(".w-5");
        const icon = checkbox.querySelector("i");
        checkbox.classList.remove("border-teseryBlue", "bg-teseryBlue");
        checkbox.classList.add("border-gray-200");
        icon.classList.remove("text-white");
        icon.classList.add("text-teseryBlue", "opacity-0");

        label.addEventListener("click", (e) => {
            e.preventDefault();
            toggleFilter(label, "category");
        });
    });

    if (clearBtn) {
        clearBtn.addEventListener("click", () => {
            activeBrands = [];
            activeCategories = [];
            maxPrice = 1000;
            sortBy = "best";
            
            // Reset UI
            if (sortSelect) sortSelect.selectedIndex = 0;
            [...brandLabels, ...categoryLabels].forEach(label => {
                const checkbox = label.querySelector(".w-5");
                const icon = checkbox.querySelector("i");
                checkbox.classList.remove("border-teseryBlue", "bg-teseryBlue");
                checkbox.classList.add("border-gray-200");
                icon.classList.remove("text-white");
                icon.classList.add("text-teseryBlue", "opacity-0");
            });

            applyFilters();
        });
    }

    if (sortSelect) {
        sortSelect.addEventListener("change", (e) => {
            const val = e.target.value.toLowerCase();
            if (val.includes("low to high")) sortBy = "low";
            else if (val.includes("high to low")) sortBy = "high";
            else if (val.includes("newest")) sortBy = "new";
            else sortBy = "best";
            applyFilters();
        });
    }

    // Check URL parameters for initial brand/category filtering
    const urlParams = new URLSearchParams(window.location.search);
    const initialBrand = urlParams.get('brand');
    const filterType = urlParams.get('filter'); // "type" or "brand"
    
    if (initialBrand) {
        brandLabels.forEach(label => {
            if (label.textContent.toLowerCase().includes(initialBrand.toLowerCase())) {
                toggleFilter(label, "brand");
            }
        });
    } else {
        applyFilters(); 
    }

    // -- Logic --
    function applyFilters() {
        filteredItems = products.filter(p => {
            // Brand match
            const bMatch = activeBrands.length === 0 || activeBrands.some(b => p.brand.toLowerCase().includes(b));
            // Category match (Performance, Aesthetics, Electronics)
            // Use bike type for basic mimicking
            let catMatch = true;
            if (activeCategories.length > 0) {
                if (activeCategories.includes("performance") && !["sport", "race", "naked"].includes(p.type.toLowerCase())) catMatch = false;
                if (activeCategories.includes("aesthetics") && !["retro", "cruiser", "adventure"].includes(p.type.toLowerCase())) catMatch = false;
                if (activeCategories.includes("electronics") && !["electric", "touring"].includes(p.type.toLowerCase())) catMatch = false;
            }
            // Price match
            const pMatch = p.price <= maxPrice;

            return bMatch && catMatch && pMatch;
        });

        // Sort
        if (sortBy === "low") filteredItems.sort((a, b) => a.price - b.price);
        else if (sortBy === "high") filteredItems.sort((a, b) => b.price - a.price);
        else if (sortBy === "new") filteredItems.sort((a, b) => b.year - a.year);
        // Best selling stays default (id order)
        else filteredItems.sort((a, b) => a.id - b.id);

        currentPage = 1;
        renderProducts();
        renderPagination();
    }

    function renderProducts() {
        const start = (currentPage - 1) * itemsPerPage;
        const currentItems = filteredItems.slice(start, start + itemsPerPage);

        // Update result counts text (Assuming it's previous sibling of select)
        const countsEl = document.querySelector(".flex-1 p.text-\\[12px\\]");
        if (countsEl) {
            const end = Math.min(start + itemsPerPage, filteredItems.length);
            countsEl.textContent = `Showing ${filteredItems.length === 0 ? 0 : start + 1}-${end} of ${filteredItems.length} Results`;
        }

        if (currentItems.length === 0) {
            grid.innerHTML = `<div class="col-span-full py-20 text-center text-gray-400 font-bold uppercase tracking-widest text-xs">No parts match your filters.</div>`;
            return;
        }

        grid.innerHTML = currentItems.map((p, idx) => {
            const isHot = p.price < 150;
            const isNew = p.year >= 2024 && !isHot;
            const badge = isHot ? `<span class="absolute top-3 left-3 bg-red-600 text-white text-[9px] font-black uppercase px-2 py-0.5 rounded z-10">HOT</span>` 
                        : isNew ? `<span class="absolute top-3 left-3 bg-teseryBlue text-white text-[9px] font-black uppercase px-2 py-0.5 rounded z-10">NEW</span>`
                        : '';
            
            const originalPrice = Math.floor(p.price * 1.25);

            return `
            <div class="group flex flex-col space-y-4 bg-white p-6 rounded-2xl shadow-sm border border-gray-100 hover:shadow-2xl hover:border-teseryBlue/50 transition-all duration-300">
                <div class="relative aspect-[4/3] bg-gray-50 rounded-xl overflow-hidden flex items-center justify-center cursor-pointer">
                    ${badge}
                    <div class="absolute top-3 right-3 w-8 h-8 bg-white/80 backdrop-blur rounded-full flex items-center justify-center shadow hover:bg-black hover:text-white transition-colors cursor-pointer z-10"><i data-lucide="heart" class="w-4 h-4"></i></div>
                    <img src="${p.image}" alt="${p.name}" class="w-full h-full object-contain p-4 group-hover:scale-110 transition-transform duration-700">
                </div>
                <div class="space-y-2 mt-2">
                    <p class="text-[10px] font-black uppercase tracking-widest text-teseryBlue">${p.brand}</p>
                    <h5 class="text-[14px] font-black uppercase leading-snug tracking-tight text-black line-clamp-2 cursor-pointer hover:text-teseryBlue transition-colors">${p.name}</h5>
                    <div class="flex items-center justify-between pt-2">
                        <div class="flex items-center gap-2">
                            <span class="text-[16px] font-black text-black block">$${p.price}.00</span>
                            ${isHot || isNew ? `<span class="text-[11px] font-bold text-gray-300 line-through">$${originalPrice}.00</span>` : ''}
                        </div>
                        <button class="add-to-cart-btn w-10 h-10 bg-black text-white hover:bg-teseryBlue rounded-xl flex items-center justify-center transition-all shadow-md hover:shadow-lg" data-id="${p.id}">
                            <i data-lucide="plus" class="w-5 h-5 pointer-events-none"></i>
                        </button>
                    </div>
                </div>
            </div>`;
        }).join('');

        if (typeof lucide !== 'undefined') lucide.createIcons();
    }

    function renderPagination() {
        const totalPages = Math.ceil(filteredItems.length / itemsPerPage);
        if (totalPages <= 1) {
            paginationContainer.innerHTML = "";
            return;
        }

        let html = `
            <button class="nav-prev w-10 h-10 border border-gray-200 rounded-xl flex items-center justify-center text-gray-400 hover:border-black hover:text-black transition-all ${currentPage === 1 ? 'opacity-50 pointer-events-none' : ''}">
                <i data-lucide="chevron-left" class="w-4 h-4"></i>
            </button>`;

        for (let i = 1; i <= totalPages; i++) {
            if (i === 1 || i === totalPages || (i >= currentPage - 1 && i <= currentPage + 1)) {
                html += `<button class="page-btn w-10 h-10 border rounded-xl flex items-center justify-center font-bold transition-all ${i === currentPage ? 'border-black bg-black text-white' : 'border-gray-200 text-black hover:border-black'}" data-page="${i}">${i}</button>`;
            } else if (i === currentPage - 2 || i === currentPage + 2) {
                html += `<span class="px-2 font-black text-gray-300">...</span>`;
            }
        }

        html += `
            <button class="nav-next w-10 h-10 border border-gray-200 rounded-xl flex items-center justify-center text-gray-400 hover:border-black hover:text-black transition-all ${currentPage === totalPages ? 'opacity-50 pointer-events-none' : ''}">
                <i data-lucide="chevron-right" class="w-4 h-4"></i>
            </button>`;

        paginationContainer.innerHTML = html;
        if (typeof lucide !== 'undefined') lucide.createIcons();

        // Bind Pagination
        paginationContainer.querySelectorAll(".page-btn").forEach(btn => {
            btn.addEventListener("click", () => {
                currentPage = parseInt(btn.getAttribute("data-page"));
                renderProducts();
                renderPagination();
                document.querySelector("main .pt-10").scrollIntoView({behavior: "smooth"});
            });
        });

        const prevBtn = paginationContainer.querySelector(".nav-prev");
        if (prevBtn) {
            prevBtn.addEventListener("click", () => {
                if(currentPage > 1) {
                    currentPage--;
                    renderProducts();
                    renderPagination();
                    document.querySelector("main .pt-10").scrollIntoView({behavior: "smooth"});
                }
            });
        }
        const nextBtn = paginationContainer.querySelector(".nav-next");
        if (nextBtn) {
            nextBtn.addEventListener("click", () => {
                if(currentPage < totalPages) {
                    currentPage++;
                    renderProducts();
                    renderPagination();
                    document.querySelector("main .pt-10").scrollIntoView({behavior: "smooth"});
                }
            });
        }
    }
});
