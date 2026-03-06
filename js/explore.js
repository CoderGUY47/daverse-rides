// products is loaded as a global via products.js plain script (loaded before this file in HTML)


document.addEventListener("DOMContentLoaded", () => {
    // ---- Selectors (all id-based now for reliability) ----
    const grid              = document.getElementById("explore-product-grid");
    const pagination        = document.getElementById("explore-pagination-container");
    const sortSelect        = document.getElementById("sort-select");
    const clearBtn          = document.getElementById("filter-clear-btn");
    const resultsCount      = document.getElementById("results-count");
    const priceRangeInput   = document.getElementById("price-range-input");
    const priceRangeLabel   = document.getElementById("price-range-label");
    const brandLabels       = document.querySelectorAll(".filter-brand-label");
    const catLabels         = document.querySelectorAll(".filter-cat-label");

    if (!grid) return; // only run on explore.html

    // ---- State ----
    const products = window.products || [];
    let activeBrands   = new Set();
    let activeCategories = new Set();
    let maxPrice       = 1000;
    let sortBy         = "best";
    let currentPage    = 1;
    const PER_PAGE     = 6;

    // ---- Helper: toggle a filter checkbox visually ----
    function setCheckbox(label, active) {
        const box  = label.querySelector(".filter-checkbox");
        const icon = box.querySelector("i");
        if (active) {
            box.classList.add("border-teseryBlue", "bg-teseryBlue");
            box.classList.remove("border-gray-200");
            icon.classList.add("text-white");
            icon.classList.remove("text-teseryBlue", "opacity-0");
        } else {
            box.classList.remove("border-teseryBlue", "bg-teseryBlue");
            box.classList.add("border-gray-200");
            icon.classList.remove("text-white");
            icon.classList.add("text-teseryBlue", "opacity-0");
        }
    }

    // ---- Brand filter bindings ----
    brandLabels.forEach(label => {
        setCheckbox(label, false);
        label.addEventListener("click", e => {
            e.preventDefault();
            const brand = label.getAttribute("data-brand");
            if (activeBrands.has(brand)) {
                activeBrands.delete(brand);
                setCheckbox(label, false);
            } else {
                activeBrands.add(brand);
                setCheckbox(label, true);
            }
            applyFilters();
        });
    });

    // ---- Category filter bindings ----
    catLabels.forEach(label => {
        setCheckbox(label, false);
        label.addEventListener("click", e => {
            e.preventDefault();
            const cat = label.getAttribute("data-cat");
            if (activeCategories.has(cat)) {
                activeCategories.delete(cat);
                setCheckbox(label, false);
            } else {
                activeCategories.add(cat);
                setCheckbox(label, true);
            }
            applyFilters();
        });
    });

    // ---- Price range ----
    if (priceRangeInput) {
        priceRangeInput.addEventListener("input", () => {
            maxPrice = parseInt(priceRangeInput.value);
            priceRangeLabel.textContent = maxPrice >= 1000 ? "$1000+" : `$${maxPrice}`;
            applyFilters();
        });
    }

    // ---- Sort ----
    if (sortSelect) {
        sortSelect.addEventListener("change", () => {
            sortBy = sortSelect.value;
            applyFilters();
        });
    }

    // ---- Clear All ----
    if (clearBtn) {
        clearBtn.addEventListener("click", () => {
            activeBrands.clear();
            activeCategories.clear();
            maxPrice = 1000;
            sortBy   = "best";
            if (sortSelect)      sortSelect.value = "best";
            if (priceRangeInput) { priceRangeInput.value = 1000; }
            if (priceRangeLabel) { priceRangeLabel.textContent = "$1000+"; }
            brandLabels.forEach(l => setCheckbox(l, false));
            catLabels.forEach(l   => setCheckbox(l, false));
            applyFilters();
        });
    }

    // ---- Core Filter + Sort Logic ----
    function applyFilters() {
        let items = products.filter(p => {
            // Brand
            if (activeBrands.size > 0) {
                const match = [...activeBrands].some(b => p.brand.toLowerCase().includes(b));
                if (!match) return false;
            }
            // Category mapping
            if (activeCategories.size > 0) {
                const type = p.type.toLowerCase();
                let catMatch = false;
                for (const cat of activeCategories) {
                    if (cat === "performance" && ["sport","race","naked","supersport"].includes(type)) catMatch = true;
                    if (cat === "aesthetics"  && ["retro","cruiser","adventure","scrambler","touring"].includes(type)) catMatch = true;
                    if (cat === "electronics" && ["electric","hybrid"].includes(type)) catMatch = true;
                }
                if (!catMatch) return false;
            }
            // Price
            if (p.price > maxPrice) return false;
            return true;
        });

        // Sort
        if (sortBy === "low")  items.sort((a, b) => a.price - b.price);
        else if (sortBy === "high") items.sort((a, b) => b.price - a.price);
        else if (sortBy === "new")  items.sort((a, b) => b.year - a.year);
        else items.sort((a, b) => a.id - b.id);

        currentPage = 1;
        renderProducts(items);
        renderPagination(items);
    }

    // ---- Render product cards ----
    function renderProducts(items) {
        const start = (currentPage - 1) * PER_PAGE;
        const page  = items.slice(start, start + PER_PAGE);

        // Update count text
        if (resultsCount) {
            if (items.length === 0) {
                resultsCount.textContent = "No Results Found";
            } else {
                const end = Math.min(start + PER_PAGE, items.length);
                resultsCount.textContent = `Showing ${start + 1}–${end} of ${items.length} Results`;
            }
        }

        if (page.length === 0) {
            grid.innerHTML = `
                <div class="col-span-full py-24 text-center">
                    <div class="text-4xl mb-4">🔍</div>
                    <p class="text-gray-400 font-bold uppercase tracking-widest text-xs">No parts match your filters.</p>
                    <p class="text-gray-300 text-xs mt-2">Try adjusting or clearing your filters.</p>
                </div>`;
            return;
        }

        grid.innerHTML = page.map(p => {
            const isHot = p.price < 150;
            const isNew = p.year >= 2024 && !isHot;
            const badge = isHot
                ? `<span class="absolute top-3 left-3 bg-red-600 text-white text-[9px] font-black uppercase px-2 py-0.5 rounded-sm z-10">HOT</span>`
                : isNew
                ? `<span class="absolute top-3 left-3 bg-teseryBlue text-white text-[9px] font-black uppercase px-2 py-0.5 rounded-sm z-10">NEW</span>`
                : "";

            const originalPrice = Math.floor(p.price * 1.25);

            return `
            <div class="group flex flex-col bg-white rounded-2xl shadow-sm border border-gray-100 hover:shadow-xl hover:border-teseryBlue/40 transition-all duration-300 overflow-hidden">
                <div class="relative aspect-[4/3] bg-gray-50 overflow-hidden flex items-center justify-center cursor-pointer">
                    ${badge}
                    <button class="absolute top-3 right-3 w-8 h-8 bg-white/80 backdrop-blur rounded-full flex items-center justify-center shadow hover:bg-red-100 hover:text-red-500 transition-colors z-10">
                        <i data-lucide="heart" class="w-4 h-4 pointer-events-none"></i>
                    </button>
                    <img src="${p.image}" alt="${p.name}"
                         class="w-[80%] h-[80%] object-contain group-hover:scale-110 transition-transform duration-700"
                         onerror="this.style.opacity='0.3'">
                </div>
                <div class="p-5 space-y-2">
                    <p class="text-[10px] font-black uppercase tracking-widest text-teseryBlue">${p.brand} · ${p.type}</p>
                    <h5 class="text-[13px] font-black uppercase leading-snug tracking-tight text-black line-clamp-2 cursor-pointer hover:text-teseryBlue transition-colors">${p.name}</h5>
                    <p class="text-[10px] text-gray-400 font-medium">${p.year} · ${p.capacity} · ${p.transmission}</p>
                    <div class="flex items-center justify-between pt-2">
                        <div class="flex items-baseline gap-2">
                            <span class="text-[17px] font-black text-black">$${p.price}</span>
                            ${(isHot || isNew) ? `<span class="text-[11px] font-bold text-gray-300 line-through">$${originalPrice}</span>` : ""}
                        </div>
                        <button class="add-to-cart-btn w-10 h-10 bg-black text-white hover:bg-teseryBlue rounded-xl flex items-center justify-center transition-all shadow hover:shadow-md"
                                data-id="${p.id}" title="Add to cart">
                            <i data-lucide="plus" class="w-5 h-5 pointer-events-none"></i>
                        </button>
                    </div>
                </div>
            </div>`;
        }).join("");

        if (typeof lucide !== "undefined") lucide.createIcons();
    }

    // ---- Render pagination ----
    function renderPagination(items) {
        if (!pagination) return;
        const totalPages = Math.ceil(items.length / PER_PAGE);

        if (totalPages <= 1) { pagination.innerHTML = ""; return; }

        let html = `
            <button class="nav-prev w-10 h-10 border border-gray-200 rounded-xl flex items-center justify-center hover:border-black hover:text-black transition-all ${currentPage === 1 ? "opacity-40 pointer-events-none" : ""}">
                <i data-lucide="chevron-left" class="w-4 h-4"></i>
            </button>`;

        for (let i = 1; i <= totalPages; i++) {
            const show = i === 1 || i === totalPages || (i >= currentPage - 1 && i <= currentPage + 1);
            const ellipsis = i === currentPage - 2 || i === currentPage + 2;
            if (show) {
                html += `<button class="page-btn w-10 h-10 border rounded-xl flex items-center justify-center font-bold transition-all ${i === currentPage ? "border-black bg-black text-white" : "border-gray-200 text-black hover:border-black"}" data-page="${i}">${i}</button>`;
            } else if (ellipsis) {
                html += `<span class="px-1 font-black text-gray-300">…</span>`;
            }
        }

        html += `
            <button class="nav-next w-10 h-10 border border-gray-200 rounded-xl flex items-center justify-center hover:border-black hover:text-black transition-all ${currentPage === totalPages ? "opacity-40 pointer-events-none" : ""}">
                <i data-lucide="chevron-right" class="w-4 h-4"></i>
            </button>`;

        pagination.innerHTML = html;
        if (typeof lucide !== "undefined") lucide.createIcons();

        // Bind page buttons
        pagination.querySelectorAll(".page-btn").forEach(btn => {
            btn.addEventListener("click", () => {
                currentPage = parseInt(btn.dataset.page);
                renderProducts(items);
                renderPagination(items);
                grid.scrollIntoView({ behavior: "smooth", block: "start" });
            });
        });

        const prevBtn = pagination.querySelector(".nav-prev");
        if (prevBtn && currentPage > 1) {
            prevBtn.addEventListener("click", () => {
                currentPage--;
                renderProducts(items);
                renderPagination(items);
                grid.scrollIntoView({ behavior: "smooth", block: "start" });
            });
        }

        const nextBtn = pagination.querySelector(".nav-next");
        if (nextBtn && currentPage < totalPages) {
            nextBtn.addEventListener("click", () => {
                currentPage++;
                renderProducts(items);
                renderPagination(items);
                grid.scrollIntoView({ behavior: "smooth", block: "start" });
            });
        }
    }

    // ---- Initial render: show ALL products ----
    applyFilters();
});
