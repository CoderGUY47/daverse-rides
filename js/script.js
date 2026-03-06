// products is loaded as a global via products.js plain script
const products = window.products || [];

/**
 * CONFIGURATION
 * Provide your API Key from https://api-ninjas.com/api/motorcycles
 */
const API_CONFIG = {
  KEY: "ew6fsMrJQ3BeGOUCTNXwJq5nm81gI994I613mlq9", // USER PROVIDED KEY
  URL: "https://api.api-ninjas.com/v1/motorcycles",
};

document.addEventListener("DOMContentLoaded", () => {
  // Initialize Lucide Icons
  if (typeof lucide !== "undefined") lucide.createIcons();

  // -- Pagination Configuration --
  let currentPage = 1;
  const itemsPerPage = 9;

  // -- State --
  let cart = JSON.parse(localStorage.getItem("daverse-cart")) || [];
  let filteredProducts = [...products];

  // -- Selectors --
  const productGrid = document.getElementById("product-grid");
  const paginationContainer = document.getElementById("pagination-container");
  const searchInput = document.getElementById("search-input");
  const budgetInput = document.getElementById("budget-input");
  const yearFilter = document.getElementById("year-filter");
  const searchBtn = document.getElementById("search-btn");
  const cartCount = document.getElementById("cart-count");
  const cartDrawer = document.getElementById("cart-drawer");
  const cartOverlay = document.getElementById("cart-overlay");
  const cartContent = document.getElementById("cart-content");
  const cartItemsContainer = document.getElementById("cart-items");
  const cartTotal = document.getElementById("cart-total");
  const header = document.getElementById("main-header");

  // -- API Selectors --
  const apiSearchInput = document.getElementById("api-search-input");
  const apiSearchBtn = document.getElementById("api-search-btn");
  const apiResultsContainer = document.getElementById("api-results-container");

  // -- Contact Form --
  const contactForm = document.getElementById("contact-form");

  // -- Initialization --
  renderProducts();
  renderPagination();
  updateCartUI();

  // -- Swiper Initialization (for Tesery Hero) --
  if (typeof Swiper !== "undefined" && document.querySelector(".hero-swiper")) {
    new Swiper(".hero-swiper", {
      loop: true,
      autoplay: { delay: 6000, disableOnInteraction: false },
      pagination: { el: ".swiper-pagination", clickable: true },
      effect: "fade",
      fadeEffect: { crossFade: true },
    });
  }

  // -- Tesery Sticky Header Effect --
  if (header) {
    window.addEventListener("scroll", () => {
      if (window.scrollY > 20) {
        header.classList.add(
          "scrolled",
          "bg-white",
          "shadow-sm",
          "border-b",
          "border-zinc-100",
          "!-top-0",
        );
        header.classList.remove("top-8");
      } else {
        header.classList.remove(
          "scrolled",
          "bg-white",
          "shadow-sm",
          "border-b",
          "border-zinc-100",
          "!-top-0",
        );
        header.classList.add("top-8");
      }
    });
  }

  // -- Tesery Performance Toggles (Category Filtering) --
  const categoryButtons = document.querySelectorAll(
    ".category-btn, .main-container button",
  );
  categoryButtons.forEach((btn) => {
    btn.addEventListener("click", () => {
      const category = btn.textContent.toLowerCase();

      // Visual feedback
      categoryButtons.forEach((b) =>
        b.classList.remove("text-black", "underline"),
      );
      btn.classList.add("text-black", "underline");

      if (category.includes("all")) {
        filteredProducts = [...products];
      } else if (category.includes("sport")) {
        filteredProducts = products.filter(
          (p) =>
            p.type.toLowerCase().includes("sport") ||
            p.type.toLowerCase().includes("race"),
        );
      } else if (category.includes("electric")) {
        filteredProducts = products.filter(
          (p) =>
            p.type.toLowerCase().includes("electric") ||
            p.brand.toLowerCase().includes("tesla") ||
            p.brand.toLowerCase().includes("zero") ||
            p.brand.toLowerCase().includes("davinci") ||
            p.efficiency.toLowerCase().includes("wh/km"),
        );
      } else if (category.includes("cruiser")) {
        filteredProducts = products.filter(
          (p) =>
            p.type.toLowerCase().includes("cruiser") ||
            p.type.toLowerCase().includes("retro") ||
            p.brand.toLowerCase().includes("royal enfield") ||
            p.brand.toLowerCase().includes("harley") ||
            p.brand.toLowerCase().includes("indian"),
        );
      }

      currentPage = 1;
      renderProducts();
      renderPagination();
    });
  });

  // -- Search Functionality --
  function applyFilters() {
    const query = (searchInput ? searchInput.value || "" : "")
      .trim()
      .toLowerCase();
    const maxBudget =
      (budgetInput ? parseFloat(budgetInput.value) : Infinity) || Infinity;
    const selectedYear = yearFilter ? yearFilter.value : "";

    filteredProducts = products.filter((p) => {
      const matchesQuery =
        p.name.toLowerCase().includes(query) ||
        (p.brand && p.brand.toLowerCase().includes(query)) ||
        p.type.toLowerCase().includes(query);
      const matchesBudget = p.price <= maxBudget;
      const matchesYear =
        selectedYear === "" || p.year.toString() === selectedYear;
      return matchesQuery && matchesBudget && matchesYear;
    });

    currentPage = 1;
    renderProducts();
    renderPagination();

    const exploreEl =
      document.getElementById("explore") || document.querySelector("main");
    if (exploreEl) exploreEl.scrollIntoView({ behavior: "smooth" });
  }

  if (searchBtn) searchBtn.addEventListener("click", applyFilters);
  if (searchInput)
    searchInput.addEventListener("keypress", (e) => {
      if (e.key === "Enter") applyFilters();
    });

  // -- Product Rendering (Tesery Minimalist Style) --
  function renderProducts() {
    if (!productGrid) return;

    const startIndex = (currentPage - 1) * itemsPerPage;
    const currentItems = filteredProducts.slice(
      startIndex,
      startIndex + itemsPerPage,
    );

    if (currentItems.length === 0) {
      productGrid.innerHTML = `
        <div class="col-span-full py-32 text-center text-zinc-400 font-bold uppercase tracking-widest text-xs">
          No matches found for your criteria.
        </div>`;
      return;
    }

    productGrid.innerHTML = currentItems
      .map(
        (p) => `
      <div class="product-card group relative flex flex-col cursor-pointer border border-transparent hover:border-gray-200 p-3 rounded-sm">
        <div class="relative aspect-[4/3] mb-4 overflow-hidden bg-[#f4f4f4] flex items-center justify-center">
          <img src="${p.image}" class="w-[85%] h-[85%] object-cover mix-blend-multiply group-hover:scale-110 transition-transform duration-700" alt="${p.name}">
          
          <!-- Tesery Quick Add Badge -->
          <div class="absolute bottom-2 left-1/2 -translate-x-1/2 w-[90%] opacity-0 translate-y-4 group-hover:opacity-100 group-hover:translate-y-0 transition-all duration-300">
             <button class="add-to-cart-btn w-full bg-black text-white py-2.5 text-[11px] font-bold uppercase tracking-widest hover:bg-teseryBlue transition-colors" data-id="${p.id}">
                Add To Bag
             </button>
          </div>

          <span class="absolute top-2 right-2 bg-teseryBlue text-white text-[9px] font-bold px-2 py-0.5 uppercase tracking-wide rounded-sm">${p.year} Collection</span>
        </div>
        
        <div class="flex flex-col gap-1 px-1">
          <p class="text-[10px] font-medium text-textLight uppercase tracking-wider mb-1">${p.brand} • ${p.type}</p>
          <h3 class="text-sm font-bold text-textMain leading-snug group-hover:text-teseryBlue transition-colors">${p.name}</h3>
          
          <!-- Rating Simulation -->
          <div class="flex gap-0.5 text-yellow-500 my-1">
            <i data-lucide="star" class="w-3 h-3 fill-current"></i>
            <i data-lucide="star" class="w-3 h-3 fill-current"></i>
            <i data-lucide="star" class="w-3 h-3 fill-current"></i>
            <i data-lucide="star" class="w-3 h-3 fill-current"></i>
            <i data-lucide="star" class="w-3 h-3 fill-current"></i>
          </div>

          <div class="flex items-center gap-3 mt-2">
             <span class="text-sm font-bold text-teseryOrange">$${p.price}.00</span>
             <span class="text-xs text-textLight line-through">$${Math.floor(p.price * 1.3)}.00</span>
          </div>
        </div>
      </div>`,
      )
      .join("");

    if (typeof lucide !== "undefined") lucide.createIcons();
  }

  // -- Pagination (Tesery Minimalist) --
  function renderPagination() {
    if (!paginationContainer) return;
    const totalPages = Math.ceil(filteredProducts.length / itemsPerPage);
    if (totalPages <= 1) {
      paginationContainer.innerHTML = "";
      return;
    }

    let html = "";
    for (let i = 1; i <= totalPages; i++) {
      html += `
        <button class="w-10 h-10 flex items-center justify-center text-sm font-bold border ${i === currentPage ? "bg-black text-white border-black" : "bg-white text-textLight border-gray-200 hover:border-black hover:text-black"} transition-all" data-page="${i}">
            ${i}
        </button>`;
    }
    paginationContainer.innerHTML = html;

    document.querySelectorAll("#pagination-container button").forEach((btn) => {
      btn.addEventListener("click", () => {
        currentPage = parseInt(btn.getAttribute("data-page"));
        renderProducts();
        renderPagination();
        const exploreEl =
          document.getElementById("explore") || document.querySelector("main");
        if (exploreEl) exploreEl.scrollIntoView({ behavior: "smooth" });
      });
    });
  }

  // -- Live API Specs Search (API-Ninjas) --
  async function fetchMotorcycleSpecs(query) {
    if (!apiResultsContainer) return;
    if (!API_CONFIG.KEY || API_CONFIG.KEY === "YOUR_API_KEY_HERE") {
      apiResultsContainer.innerHTML = `<div class="text-amber-500">Missing API Key.</div>`;
      return;
    }

    apiResultsContainer.innerHTML = `<div class="animate-pulse text-black text-[10px] font-black uppercase tracking-widest">Inquiring Database...</div>`;

    const tryFetch = async (params) => {
      const url = `${API_CONFIG.URL}?${new URLSearchParams(params).toString()}`;
      const response = await fetch(url, {
        headers: { "X-Api-Key": API_CONFIG.KEY },
      });
      return await response.json();
    };

    try {
      const parts = query.trim().split(/\s+/);
      let data = [];
      if (parts.length > 1) {
        data = await tryFetch({
          make: parts[0],
          model: parts.slice(1).join(" "),
        });
      }
      if (data.length === 0) {
        data = await tryFetch({ model: query.trim() });
      }

      if (data && data.length > 0) {
        const bike = data[0];
        apiResultsContainer.innerHTML = `
          <div class="text-left space-y-8 animate-slide-up w-full">
              <div class="border-b border-zinc-100 pb-6">
                  <p class="text-teseryBlue font-bold uppercase tracking-[0.2em] text-[10px] mb-2">${bike.type || "Performance"}</p>
                  <h4 class="text-3xl font-black font-heading text-black uppercase tracking-tight">${bike.make} ${bike.model}</h4>
              </div>
              <div class="grid grid-cols-2 gap-y-8 gap-x-12">
                  <div class="space-y-1"><p class="text-textLight uppercase text-[10px] font-bold tracking-widest">Engine</p><p class="text-black text-xs font-bold uppercase">${bike.engine || "N/A"}</p></div>
                  <div class="space-y-1"><p class="text-textLight uppercase text-[10px] font-bold tracking-widest">Power Output</p><p class="text-black text-xs font-bold uppercase">${bike.power || "N/A"}</p></div>
                  <div class="space-y-1"><p class="text-textLight uppercase text-[10px] font-bold tracking-widest">Displacement</p><p class="text-black text-xs font-bold uppercase">${bike.displacement || "N/A"}</p></div>
                  <div class="space-y-1"><p class="text-textLight uppercase text-[10px] font-bold tracking-widest">Fuel System</p><p class="text-black text-xs font-bold uppercase">${bike.fuel_system || "N/A"}</p></div>
              </div>
          </div>`;
      } else {
        apiResultsContainer.innerHTML = `<p class="text-textLight uppercase font-bold tracking-widest text-xs">No exact match found.</p>`;
      }
    } catch (error) {
      apiResultsContainer.innerHTML = `<p class="text-red-500 font-bold italic text-xs">Uplink Failed.</p>`;
    }
    if (typeof lucide !== "undefined") lucide.createIcons();
  }

  if (apiSearchBtn) {
    apiSearchBtn.addEventListener("click", () => {
      const val = apiSearchInput.value;
      if (val) fetchMotorcycleSpecs(val);
    });
  }

  // -- Cart Management (Tesery Style) --
  function addToCart(id) {
    const item = products.find((p) => p.id === id);
    if (!item) return;
    const existing = cart.find((c) => c.id === id);
    if (existing) {
      existing.quantity += 1;
    } else {
      cart.push({ ...item, quantity: 1 });
    }
    updateCartState();
    openCart();
  }

  function removeFromCart(id) {
    cart = cart.filter((c) => c.id !== id);
    updateCartState();
  }

  function updateCartState() {
    localStorage.setItem("daverse-cart", JSON.stringify(cart));
    updateCartUI();
  }

  function updateCartUI() {
    if (!cartCount || !cartItemsContainer || !cartTotal) return;
    const totalItems = cart.reduce((acc, curr) => acc + curr.quantity, 0);
    cartCount.textContent = totalItems;

    if (cart.length === 0) {
      cartItemsContainer.innerHTML = `
        <div class="text-center py-20 text-textLight flex flex-col items-center gap-4">
            <i data-lucide="shopping-bag" class="w-10 h-10 opacity-30"></i>
            <p class="uppercase text-xs font-bold tracking-widest">Your bag is empty.</p>
        </div>`;
    } else {
      cartItemsContainer.innerHTML = cart
        .map(
          (item) => `
        <div class="flex items-center gap-6 group pb-6 border-b border-gray-100">
            <div class="w-20 h-20 bg-teseryGray flex items-center justify-center overflow-hidden flex-shrink-0 border border-gray-200">
                <img src="${item.image}" class="w-[90%] h-[90%] object-cover mix-blend-multiply" alt="${item.name}">
            </div>
            <div class="flex-1 space-y-2">
                <h4 class="font-bold text-black text-sm leading-tight">${item.name}</h4>
                <div class="flex justify-between items-center text-xs font-bold text-textLight">
                    <p class="text-teseryOrange">$${item.price}.00 <span class="text-gray-400 font-normal ml-1">x ${item.quantity}</span></p>
                    <button class="remove-item hover:text-black hover:underline transition-colors" data-id="${item.id}">
                        Remove
                    </button>
                </div>
            </div>
        </div>`,
        )
        .join("");
    }

    const total = cart.reduce(
      (acc, curr) => acc + curr.price * curr.quantity,
      0,
    );
    cartTotal.textContent = `$${total}.00`;
    if (typeof lucide !== "undefined") lucide.createIcons();

    document.querySelectorAll(".remove-item").forEach((btn) => {
      btn.addEventListener("click", () =>
        removeFromCart(parseInt(btn.getAttribute("data-id"))),
      );
    });
  }

  // -- Drawer Animations --
  function openCart() {
    if (!cartDrawer) return;
    cartDrawer.classList.remove("invisible");
    cartDrawer.classList.add("pointer-events-auto");
    cartOverlay.classList.replace("opacity-0", "opacity-100");
    cartContent.classList.replace("translate-x-full", "translate-x-0");
  }

  function closeCart() {
    if (!cartDrawer) return;
    cartOverlay.classList.replace("opacity-100", "opacity-0");
    cartContent.classList.replace("translate-x-0", "translate-x-full");
    setTimeout(() => {
      cartDrawer.classList.add("invisible");
      cartDrawer.classList.remove("pointer-events-auto");
    }, 500);
  }

  const cartBtn = document.getElementById("cart-btn");
  const closeCartBtn = document.getElementById("close-cart");

  if (cartBtn) cartBtn.addEventListener("click", openCart);
  if (closeCartBtn) closeCartBtn.addEventListener("click", closeCart);
  if (cartOverlay) cartOverlay.addEventListener("click", closeCart);

  // -- Mobile Nav Extension --
  const menuBtn = document.getElementById("menu-btn");
  const closeMenu =
    document.getElementById("close-menu") ||
    document.querySelector("#mobile-menu button");
  const mobileMenu = document.getElementById("mobile-menu");

  if (menuBtn && mobileMenu) {
    menuBtn.addEventListener("click", () => {
      mobileMenu.classList.replace("translate-x-full", "translate-x-0");
      mobileMenu.classList.remove("invisible");
    });
  }
  const hideMenu = () => {
    if (mobileMenu) {
      mobileMenu.classList.replace("translate-x-0", "translate-x-full");
      setTimeout(() => mobileMenu.classList.add("invisible"), 500);
    }
  };
  if (closeMenu) closeMenu.addEventListener("click", hideMenu);

  // Global Cart Event Delegation
  document.addEventListener("click", (e) => {
    const btn = e.target.closest(".add-to-cart-btn");
    if (btn) {
      e.preventDefault();
      e.stopPropagation();
      const id = btn.getAttribute("data-id");
      if (id) {
        addToCart(parseInt(id));
      }
    }
  });

  // -- Mega Menu Content Switching (Ref: Screen 1 & 4) --
  const sidebarLinks = document.querySelectorAll("[data-nav-item]");
  const navPanes = document.querySelectorAll("[data-nav-content]");

  sidebarLinks.forEach((link) => {
    link.addEventListener("mouseenter", () => {
      const targetId = `pane-${link.getAttribute("data-nav-item")}`;

      // Update Sidebar Links Style
      sidebarLinks.forEach((l) => {
        l.classList.remove("bg-gray-50", "text-teseryBlue");
        l.classList.add("hover:bg-gray-50", "text-gray-600");
        l.querySelector('i[data-lucide="chevron-right"]')?.classList.add(
          "opacity-0",
        );
      });
      link.classList.add("bg-gray-50", "text-teseryBlue");
      link.classList.remove("hover:bg-gray-50", "text-gray-600");
      link
        .querySelector('i[data-lucide="chevron-right"]')
        ?.classList.remove("opacity-0");

      // Switch Content Panes
      navPanes.forEach((pane) => {
        if (pane.id === targetId) {
          pane.classList.remove("hidden");
        } else {
          pane.classList.add("hidden");
        }
      });
    });
  });

  document
    .querySelectorAll(".mobile-nav-link")
    .forEach((link) => link.addEventListener("click", hideMenu));
});
