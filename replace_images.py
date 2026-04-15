html_content = """<!DOCTYPE html>
<html lang="es">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta name="description" content="AA URBAN | Copias de alta calidad. Si no te gusta, compre en el mercado.">
    <title>AA URBAN 🇳 | Copias Premium</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap"
        rel="stylesheet">
    <style>
        :root {
            --bg: #000000;
            --surface: #0a0f0d;
            --surface-light: #1a2520;
            --text: #f5f5f5;
            --text-muted: #8b9a94;
            --accent: #00d4aa;
            --accent-hover: #00b894;
            --accent-secondary: #00a8cc;
            --border: #1e3a3a;
            --success: #00d4aa;
            --shadow: rgba(0, 212, 170, 0.2);
            --radius: 12px;
            --transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        }

        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
        }

        body {
            font-family: 'Inter', system-ui, sans-serif;
            background: var(--bg);
            color: var(--text);
            line-height: 1.6;
            overflow-x: hidden;
        }

        a {
            text-decoration: none;
            color: inherit;
            transition: var(--transition);
        }

        button {
            cursor: pointer;
            border: none;
            background: none;
            font-family: inherit;
        }

        img {
            max-width: 100%;
            display: block;
        }

        ::-webkit-scrollbar {
            width: 8px;
        }

        ::-webkit-scrollbar-track {
            background: var(--bg);
        }

        ::-webkit-scrollbar-thumb {
            background: var(--accent);
            border-radius: 4px;
        }

        header {
            position: sticky;
            top: 0;
            z-index: 1000;
            background: rgba(0, 0, 0, 0.95);
            backdrop-filter: blur(12px);
            border-bottom: 2px solid var(--accent);
            padding: 1rem 5%;
        }

        .nav-container {
            display: flex;
            justify-content: space-between;
            align-items: center;
            max-width: 1400px;
            margin: 0 auto;
        }

        .logo {
            font-weight: 800;
            font-size: 1.8rem;
            letter-spacing: -0.5px;
            color: var(--accent);
        }

        .logo span {
            color: var(--accent-secondary);
        }

        .nav-links {
            display: flex;
            gap: 2rem;
            list-style: none;
        }

        .nav-links a {
            font-weight: 500;
            font-size: 0.95rem;
            position: relative;
            color: var(--text);
        }

        .nav-links a::after {
            content: '';
            position: absolute;
            bottom: -4px;
            left: 0;
            width: 0;
            height: 2px;
            background: var(--accent);
            transition: var(--transition);
        }

        .nav-links a:hover::after {
            width: 100%;
        }

        .nav-actions {
            display: flex;
            gap: 1.2rem;
            align-items: center;
        }

        .icon-btn {
            width: 40px;
            height: 40px;
            border-radius: 50%;
            display: grid;
            place-items: center;
            background: var(--surface);
            border: 1px solid var(--border);
            transition: var(--transition);
            position: relative;
            color: var(--accent);
        }

        .icon-btn:hover {
            background: var(--accent);
            border-color: var(--accent);
            transform: scale(1.05);
            color: var(--bg);
        }

        .cart-count {
            position: absolute;
            top: -5px;
            right: -5px;
            background: var(--accent-secondary);
            color: white;
            font-size: 0.7rem;
            width: 18px;
            height: 18px;
            border-radius: 50%;
            display: grid;
            place-items: center;
            font-weight: 700;
        }

        .mobile-menu-btn {
            display: none;
        }

        .hero {
            position: relative;
            height: 70vh;
            min-height: 400px;
            background: linear-gradient(135deg, rgba(0, 0, 0, 0.9), rgba(0, 212, 170, 0.3)), url('https://images.unsplash.com/photo-1556906781-9a412961c28c?w=1600&q=80') center/cover no-repeat;
            display: flex;
            align-items: center;
            justify-content: center;
            text-align: center;
            padding: 2rem;
        }

        .hero-content {
            max-width: 800px;
            animation: fadeUp 1s ease;
        }

        .hero h1 {
            font-size: clamp(2rem, 5vw, 3.5rem);
            font-weight: 800;
            line-height: 1.1;
            margin-bottom: 1rem;
            color: var(--accent);
            text-shadow: 0 0 20px rgba(0, 212, 170, 0.5);
        }

        .hero p {
            font-size: 1.1rem;
            color: var(--text-muted);
            margin-bottom: 2rem;
            max-width: 600px;
            margin-inline: auto;
            font-weight: 600;
        }

        .btn {
            display: inline-flex;
            align-items: center;
            gap: 0.5rem;
            padding: 0.9rem 1.8rem;
            border-radius: var(--radius);
            font-weight: 600;
            transition: var(--transition);
            letter-spacing: 0.5px;
        }

        .btn-primary {
            background: linear-gradient(135deg, var(--accent), var(--accent-secondary));
            color: var(--bg);
        }

        .btn-primary:hover {
            transform: translateY(-2px);
            box-shadow: 0 10px 20px rgba(0, 212, 170, 0.4);
        }

        .btn-outline {
            border: 2px solid var(--accent);
            background: transparent;
            color: var(--accent);
        }

        .btn-outline:hover {
            background: var(--accent);
            color: var(--bg);
        }

        .section {
            padding: 3rem 5%;
            max-width: 1400px;
            margin: 0 auto;
        }

        .section-header {
            text-align: center;
            margin-bottom: 2.5rem;
        }

        .section-header h2 {
            font-size: 2.2rem;
            font-weight: 700;
            margin-bottom: 0.5rem;
            color: var(--accent);
        }

        .filters {
            display: flex;
            justify-content: center;
            gap: 0.6rem;
            flex-wrap: wrap;
            margin-bottom: 2rem;
        }

        .filter-btn {
            padding: 0.5rem 1rem;
            border-radius: 50px;
            font-weight: 500;
            background: var(--surface);
            border: 1px solid var(--border);
            transition: var(--transition);
            color: var(--text);
            font-size: 0.9rem;
        }

        .filter-btn:hover,
        .filter-btn.active {
            background: var(--accent);
            border-color: var(--accent);
            color: var(--bg);
        }

        .products-grid {
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(240px, 1fr));
            gap: 1.5rem;
        }

        .product-card {
            background: var(--surface);
            border-radius: var(--radius);
            overflow: hidden;
            border: 1px solid var(--border);
            transition: var(--transition);
            position: relative;
        }

        .product-card:hover {
            transform: translateY(-5px);
            box-shadow: 0 15px 30px var(--shadow);
            border-color: var(--accent);
        }

        .product-img {
            position: relative;
            height: 280px;
            overflow: hidden;
            background: var(--surface-light);
        }

        .product-img img {
            width: 100%;
            height: 100%;
            object-fit: cover;
            transition: transform 0.6s;
        }

        .product-card:hover .product-img img {
            transform: scale(1.05);
        }

        .product-badge {
            position: absolute;
            top: 10px;
            left: 10px;
            background: var(--accent);
            color: var(--bg);
            padding: 0.25rem 0.7rem;
            border-radius: 20px;
            font-size: 0.7rem;
            font-weight: 700;
        }

        .quick-view-btn {
            position: absolute;
            bottom: -45px;
            left: 50%;
            transform: translateX(-50%);
            background: var(--accent);
            color: var(--bg);
            padding: 0.6rem 1.2rem;
            border-radius: var(--radius);
            font-weight: 600;
            transition: var(--transition);
            white-space: nowrap;
            opacity: 0;
            font-size: 0.85rem;
        }

        .product-card:hover .quick-view-btn {
            bottom: 12px;
            opacity: 1;
        }

        .product-info {
            padding: 1rem;
        }

        .product-brand {
            color: var(--accent-secondary);
            font-size: 0.7rem;
            text-transform: uppercase;
            letter-spacing: 1px;
            margin-bottom: 0.2rem;
            font-weight: 600;
        }

        .product-name {
            font-weight: 600;
            font-size: 0.95rem;
            margin-bottom: 0.3rem;
            min-height: 38px;
        }

        .product-price {
            font-weight: 700;
            font-size: 1.2rem;
            color: var(--accent);
        }

        .product-price small {
            font-size: 0.75rem;
            color: var(--text-muted);
            font-weight: 400;
            margin-left: 4px;
        }

        .modal-overlay {
            position: fixed;
            inset: 0;
            background: rgba(0, 0, 0, 0.9);
            z-index: 2000;
            display: flex;
            align-items: center;
            justify-content: center;
            padding: 1rem;
            opacity: 0;
            visibility: hidden;
            transition: var(--transition);
        }

        .modal-overlay.active {
            opacity: 1;
            visibility: visible;
        }

        .modal-content {
            background: var(--surface);
            border-radius: var(--radius);
            max-width: 850px;
            width: 100%;
            display: grid;
            grid-template-columns: 1fr 1fr;
            overflow: hidden;
            border: 2px solid var(--accent);
            transform: scale(0.95);
            transition: var(--transition);
            max-height: 90vh;
            overflow-y: auto;
        }

        .modal-overlay.active .modal-content {
            transform: scale(1);
        }

        .modal-img {
            height: 450px;
        }

        .modal-img img {
            width: 100%;
            height: 100%;
            object-fit: cover;
        }

        .modal-details {
            padding: 1.5rem;
            display: flex;
            flex-direction: column;
            justify-content: center;
        }

        .modal-close {
            position: absolute;
            top: 15px;
            right: 15px;
            font-size: 1.5rem;
            color: var(--text-muted);
            cursor: pointer;
            background: var(--surface);
            width: 35px;
            height: 35px;
            border-radius: 50%;
            display: grid;
            place-items: center;
            border: 1px solid var(--border);
        }

        .modal-close:hover {
            color: var(--accent);
            border-color: var(--accent);
            transform: rotate(90deg);
        }

        .size-selector {
            display: flex;
            gap: 0.4rem;
            margin: 0.8rem 0;
            flex-wrap: wrap;
        }

        .size-btn {
            width: 38px;
            height: 38px;
            border: 1px solid var(--border);
            border-radius: 8px;
            display: grid;
            place-items: center;
            font-weight: 600;
            transition: var(--transition);
            background: var(--bg);
            color: var(--text);
        }

        .size-btn:hover,
        .size-btn.selected {
            background: var(--accent);
            border-color: var(--accent);
            color: var(--bg);
        }

        .quantity-control {
            display: flex;
            align-items: center;
            gap: 0.8rem;
            margin-bottom: 1.2rem;
        }

        .qty-btn {
            width: 30px;
            height: 30px;
            border: 1px solid var(--border);
            border-radius: 6px;
            font-size: 1.1rem;
            background: var(--bg);
            color: var(--accent);
        }

        .qty-btn:hover {
            background: var(--accent);
            color: var(--bg);
        }

        .cart-drawer {
            position: fixed;
            top: 0;
            right: -380px;
            width: 360px;
            height: 100vh;
            background: var(--surface);
            z-index: 2000;
            border-left: 2px solid var(--accent);
            display: flex;
            flex-direction: column;
            transition: var(--transition);
            box-shadow: -10px 0 30px rgba(0, 0, 0, 0.5);
        }

        .cart-drawer.active {
            right: 0;
        }

        .cart-header {
            padding: 1.2rem;
            border-bottom: 1px solid var(--border);
            display: flex;
            justify-content: space-between;
            align-items: center;
        }

        .cart-items {
            flex: 1;
            overflow-y: auto;
            padding: 0.8rem;
        }

        .cart-item {
            display: flex;
            gap: 0.8rem;
            padding: 0.8rem 0;
            border-bottom: 1px solid var(--border);
        }

        .cart-item-img {
            width: 70px;
            height: 70px;
            border-radius: 8px;
            overflow: hidden;
            flex-shrink: 0;
            border: 1px solid var(--border);
        }

        .cart-item-img img {
            width: 100%;
            height: 100%;
            object-fit: cover;
        }

        .cart-item-info {
            flex: 1;
        }

        .cart-item-name {
            font-weight: 600;
            margin-bottom: 0.15rem;
            font-size: 0.9rem;
        }

        .cart-item-meta {
            font-size: 0.8rem;
            color: var(--text-muted);
        }

        .cart-item-price {
            font-weight: 700;
            color: var(--accent);
            margin-top: 0.2rem;
            font-size: 0.95rem;
        }

        .remove-item {
            color: #ff4757;
            font-size: 0.75rem;
            cursor: pointer;
            margin-top: 0.4rem;
            display: inline-block;
        }

        .cart-footer {
            padding: 1.2rem;
            border-top: 1px solid var(--border);
            background: var(--bg);
        }

        .cart-total {
            display: flex;
            justify-content: space-between;
            font-size: 1.1rem;
            font-weight: 700;
            margin-bottom: 0.8rem;
            color: var(--accent);
        }

        .checkout-btn {
            width: 100%;
            padding: 0.9rem;
            background: linear-gradient(135deg, var(--accent), var(--accent-secondary));
            color: var(--bg);
            border-radius: var(--radius);
            font-weight: 700;
            transition: var(--transition);
            border: none;
        }

        .checkout-btn:hover {
            transform: translateY(-2px);
            box-shadow: 0 5px 15px rgba(0, 212, 170, 0.4);
        }

        .checkout-modal-content {
            max-width: 550px;
            width: 100%;
            max-height: 85vh;
            overflow-y: auto;
            background: var(--surface);
            border-radius: var(--radius);
            padding: 1.5rem;
            position: relative;
            border: 2px solid var(--accent);
            margin: 1rem;
        }

        .checkout-modal-content h2 {
            margin-bottom: 1rem;
            font-weight: 700;
            color: var(--accent);
            font-size: 1.5rem;
        }

        .checkout-summary {
            background: var(--surface-light);
            padding: 0.8rem;
            border-radius: var(--radius);
            margin-bottom: 1rem;
            border: 1px solid var(--border);
        }

        .checkout-form {
            display: flex;
            flex-direction: column;
            gap: 0.7rem;
        }

        .checkout-form input,
        .checkout-form textarea {
            width: 100%;
            padding: 0.7rem;
            border-radius: 8px;
            border: 1px solid var(--border);
            background: var(--bg);
            color: var(--text);
            font-family: inherit;
            font-size: 0.9rem;
        }

        .checkout-form input:focus,
        .checkout-form textarea:focus {
            outline: none;
            border-color: var(--accent);
            box-shadow: 0 0 0 3px rgba(0, 212, 170, 0.2);
        }

        .checkout-form fieldset {
            border: 1px solid var(--border);
            padding: 0.8rem;
            border-radius: var(--radius);
            margin: 0;
        }

        .checkout-form legend {
            font-weight: 600;
            padding: 0 0.4rem;
            color: var(--accent);
            font-size: 0.9rem;
        }

        .checkout-form label {
            font-weight: 500;
            cursor: pointer;
            display: flex;
            align-items: center;
            gap: 0.4rem;
            font-size: 0.85rem;
            margin: 0.3rem 0;
        }

        .checkout-form button[type="submit"] {
            margin-top: 0.8rem;
            width: 100%;
            padding: 0.9rem;
            background: linear-gradient(135deg, var(--accent), var(--accent-secondary));
            color: var(--bg);
            border: none;
            border-radius: var(--radius);
            font-weight: 700;
            font-size: 1rem;
            cursor: pointer;
        }

        .checkout-form button[type="submit"]:disabled {
            opacity: 0.6;
            cursor: not-allowed;
        }

        .newsletter {
            background: var(--surface);
            padding: 3rem 5%;
            text-align: center;
            border-top: 1px solid var(--border);
            border-bottom: 1px solid var(--border);
        }

        .newsletter-form {
            max-width: 450px;
            margin: 1.2rem auto 0;
            display: flex;
            gap: 0.5rem;
        }

        .newsletter-input {
            flex: 1;
            padding: 0.9rem;
            border-radius: var(--radius);
            border: 1px solid var(--border);
            background: var(--bg);
            color: var(--text);
        }

        .newsletter-input:focus {
            outline: none;
            border-color: var(--accent);
        }

        footer {
            padding: 2rem 5%;
            text-align: center;
            color: var(--text-muted);
            border-top: 1px solid var(--border);
            font-size: 0.9rem;
        }

        @keyframes fadeUp {
            from {
                opacity: 0;
                transform: translateY(30px);
            }

            to {
                opacity: 1;
                transform: translateY(0);
            }
        }

        .fade-in {
            opacity: 0;
            transform: translateY(20px);
            transition: var(--transition);
        }

        .fade-in.visible {
            opacity: 1;
            transform: translateY(0);
        }

        @media (max-width: 900px) {
            .modal-content {
                grid-template-columns: 1fr;
                max-height: 95vh;
            }

            .modal-img {
                height: 250px;
            }

            .cart-drawer {
                width: 100%;
                right: -100%;
            }

            .checkout-modal-content {
                margin: 0.5rem;
                padding: 1rem;
            }
        }

        @media (max-width: 768px) {
            .nav-links {
                display: none;
            }

            .mobile-menu-btn {
                display: block;
            }

            .hero {
                height: 50vh;
                min-height: 300px;
            }

            .products-grid {
                grid-template-columns: repeat(auto-fill, minmax(200px, 1fr));
            }

            .hero h1 {
                font-size: 1.8rem;
            }

            .section-header h2 {
                font-size: 1.6rem;
            }
        }
    </style>
</head>

<body>
    <header>
        <div class="nav-container">
            <a href="#" class="logo">AA<span>URBAN</span> 🇳</a>
            <ul class="nav-links">
                <li><a href="#inicio">Inicio</a></li>
                <li><a href="#coleccion">Catálogo</a></li>
                <li><a href="#novedades">Ofertas</a></li>
                <li><a href="#contacto">Contacto</a></li>
            </ul>
            <div class="nav-actions">
                <button class="icon-btn" aria-label="Buscar">🔍</button>
                <button class="icon-btn" id="cart-btn" aria-label="Carrito">🛒 <span
                        class="cart-count">0</span></button>
                <button class="icon-btn mobile-menu-btn" id="menu-toggle" aria-label="Menú">☰</button>
            </div>
        </div>
    </header>

    <main>
        <section id="inicio" class="hero">
            <div class="hero-content">
                <h1>Copias Premium<br>Calidad Garantizada</h1>
                <p>VENDEMOS COPIAS PERO DE LAS CARAS. SI NO TE GUSTA, COMPRE EN EL MERCADO. 💯</p>
                <div style="display: flex; gap: 1rem; justify-content: center; flex-wrap: wrap;">
                    <a href="#coleccion" class="btn btn-primary">Ver Catálogo</a>
                    <a href="#novedades" class="btn btn-outline">Ofertas Especiales</a>
                </div>
            </div>
        </section>

        <section id="coleccion" class="section">
            <div class="section-header">
                <h2>Catálogo AA URBAN</h2>
                <p style="color: var(--text-muted);">Las mejores copias del mercado nicaragüense</p>
            </div>
            <div class="filters">
                <button class="filter-btn active" data-filter="all">Todo</button>
                <button class="filter-btn" data-filter="zapatos">👟 Zapatos</button>
                <button class="filter-btn" data-filter="camisas">👕 Camisas</button>
                <button class="filter-btn" data-filter="pantalones">👖 Pantalones</button>
                <button class="filter-btn" data-filter="accesorios">🎒 Accesorios</button>
            </div>
            <div class="products-grid" id="products-container"></div>
        </section>

        <section class="newsletter" id="novedades">
            <h2 style="color: var(--accent); margin-bottom: 0.5rem;">🔥 Únete al Club AA</h2>
            <p style="color: var(--text-muted);">Recibe ofertas exclusivas y lanzamientos.</p>
            <form class="newsletter-form" onsubmit="event.preventDefault(); alert('¡Gracias por suscribirte! 🎉');">
                <input type="email" class="newsletter-input" placeholder="tu@email.com" required>
                <button type="submit" class="btn btn-primary">Suscribirse</button>
            </form>
        </section>
    </main>

    <footer id="contacto">
        <p>© 2026 AA URBAN Nicaragua | Copias de alta calidad</p>
        <p style="margin-top: 0.5rem;">🚚 Envíos a todo el país • 🔄 Cambios en 7 días • 💬 WhatsApp: +505 8888-9999</p>
        <p style="margin-top: 0.3rem; color: var(--accent);">Precios en Córdobas (NIO) • Si no te gusta, compre en el
            mercado</p>
    </footer>

    <!-- Quick View Modal -->
    <div id="quick-view-modal" class="modal-overlay">
        <div class="modal-content">
            <button class="modal-close" id="modal-close">&times;</button>
            <div class="modal-img"><img id="modal-img" src="" alt="Vista rápida"></div>
            <div class="modal-details">
                <span id="modal-brand" class="product-brand"></span>
                <h3 id="modal-name" style="font-size: 1.5rem; margin: 0.4rem 0; color: var(--accent);"></h3>
                <p id="modal-price"
                    style="font-size: 1.4rem; color: var(--accent); font-weight: 700; margin-bottom: 0.8rem;"></p>
                <p style="color: var(--text-muted); margin-bottom: 0.8rem; font-size: 0.9rem;">Copia premium calidad
                    AAA. Envío rápido a todo Nicaragua.</p>
                <div>
                    <p style="font-weight: 600; margin-bottom: 0.4rem; color: var(--text);">Talla:</p>
                    <div class="size-selector" id="size-selector"></div>
                </div>
                <div class="quantity-control">
                    <button class="qty-btn" id="qty-minus">−</button>
                    <span id="qty-value" style="font-weight: 600; min-width: 30px; text-align: center;">1</span>
                    <button class="qty-btn" id="qty-plus">+</button>
                </div>
                <button class="btn btn-primary" id="add-to-cart-btn" style="margin-top: 0.8rem; width: 100%;">Agregar -
                    <span id="modal-price-btn"></span></button>
            </div>
        </div>
    </div>

    <!-- Cart Drawer -->
    <div id="cart-drawer" class="cart-drawer">
        <div class="cart-header">
            <h3 style="color: var(--accent);">Tu Carrito 🛒</h3><button id="close-cart"
                style="font-size: 1.5rem; color: var(--text-muted);">&times;</button>
        </div>
        <div class="cart-items" id="cart-items">
            <p style="text-align: center; color: var(--text-muted); padding: 2rem;">Tu carrito está vacío</p>
        </div>
        <div class="cart-footer">
            <div class="cart-total"><span>Total:</span> <span id="cart-total-price">C$0</span></div>
            <button class="checkout-btn">Finalizar Compra</button>
        </div>
    </div>

    <!-- Checkout Modal -->
    <div id="checkout-modal" class="modal-overlay">
        <div class="checkout-modal-content">
            <button class="modal-close" id="checkout-close" style="top: 10px; right: 10px;">&times;</button>
            <h2>Finalizar Compra 🛍️</h2>
            <div id="checkout-summary"></div>
            <form id="checkout-form" class="checkout-form">
                <input type="text" id="cust-name" placeholder="Nombre completo *" required>
                <input type="tel" id="cust-phone" placeholder="Teléfono (+505) *" required>
                <input type="email" id="cust-email" placeholder="Correo electrónico *" required>
                <textarea id="cust-address" placeholder="Dirección completa (departamento, municipio) *" rows="2"
                    required></textarea>
                <fieldset>
                    <legend>Método de pago</legend>
                    <label><input type="radio" name="payment" value="transferencia" checked> Transferencia
                        bancaria</label>
                    <label><input type="radio" name="payment" value="contraentrega"> Contra entrega (Efectivo)</label>
                    <label><input type="radio" name="payment" value="giro"> Giro postal</label>
                </fieldset>
                <button type="submit" id="confirm-pay-btn">Confirmar Pedido</button>
            </form>
        </div>
    </div>

    <script>
        // ✅ FOTOS REALES DE PRODUCTOS - Imágenes verificadas de Unsplash
        const products = [
            // 👟 ZAPATOS - Fotos reales de sneakers
            { id: 1, name: "Air Force 1 White", brand: "Nike", category: "zapatos", price: 1899, badge: "Más Vendido", img: "https://images.unsplash.com/photo-1549298916-b41d501d3772?w=600&q=80", sizes: ["7", "8", "9", "10", "11"] },
            { id: 2, name: "Ultraboost Running", brand: "Adidas", category: "zapatos", price: 1799, badge: "Nuevo", img: "https://images.unsplash.com/photo-1551107696-a4b0c5a0d9a2?w=600&q=80", sizes: ["7", "8", "9", "10", "11", "12"] },
            { id: 3, name: "Suede Classic", brand: "Puma", category: "zapatos", price: 1299, badge: "", img: "https://images.unsplash.com/photo-1608231387042-66d1773070a5?w=600&q=80", sizes: ["8", "9", "10", "11"] },
            { id: 4, name: "Old Skool Black", brand: "Vans", category: "zapatos", price: 1199, badge: "Oferta", img: "https://images.unsplash.com/photo-1525966222134-fcfa99b8ae77?w=600&q=80", sizes: ["7", "8", "9", "10", "11"] },
            { id: 5, name: "574 Grey", brand: "New Balance", category: "zapatos", price: 1499, badge: "", img: "https://images.unsplash.com/photo-1539185441755-769473a23570?w=600&q=80", sizes: ["8", "9", "10", "11", "12"] },
            { id: 6, name: "Court Vision", brand: "Nike", category: "zapatos", price: 1399, badge: "", img: "https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=600&q=80", sizes: ["7", "8", "9", "10"] },
            { id: 7, name: "Grand Court", brand: "Adidas", category: "zapatos", price: 999, badge: "Económico", img: "https://images.unsplash.com/photo-1514989940723-e8e51635b782?w=600&q=80", sizes: ["8", "9", "10", "11"] },
            { id: 8, name: "RS-X", brand: "Puma", category: "zapatos", price: 1599, badge: "", img: "https://images.unsplash.com/photo-1600185365926-3a2ce3cdb9eb?w=600&q=80", sizes: ["7", "8", "9", "10", "11"] },
            { id: 9, name: "Classic Leather", brand: "Reebok", category: "zapatos", price: 1099, badge: "", img: "https://images.unsplash.com/photo-1543163521-1bf539c55dd2?w=600&q=80", sizes: ["8", "9", "10", "11"] },
            { id: 10, name: "Sk8-Hi", brand: "Vans", category: "zapatos", price: 1449, badge: "Edición Limitada", img: "https://images.unsplash.com/photo-1518002171953-a080ee817e1f?w=600&q=80", sizes: ["8", "9", "10", "11"] },
            { id: 11, name: "Dunk Low", brand: "Nike", category: "zapatos", price: 1699, badge: "Popular", img: "https://images.unsplash.com/photo-1560769629-975ec94e6a86?w=600&q=80", sizes: ["7", "8", "9", "10", "11"] },
            { id: 12, name: "Stan Smith", brand: "Adidas", category: "zapatos", price: 1249, badge: "Eco", img: "https://images.unsplash.com/photo-1587563871167-1ee9c731aefb?w=600&q=80", sizes: ["8", "9", "10", "11", "12"] },

            // 👕 CAMISAS - Fotos reales de playeras
            { id: 13, name: "Sportswear Essential", brand: "Nike", category: "camisas", price: 349, badge: "Más Vendido", img: "https://images.unsplash.com/photo-1521572163474-6864f9cf17ab?w=600&q=80", sizes: ["S", "M", "L", "XL", "XXL"] },
            { id: 14, name: "Trefoil Tee", brand: "Adidas", category: "camisas", price: 329, badge: "", img: "https://images.unsplash.com/photo-1583743814966-8936f5b7be1a?w=600&q=80", sizes: ["S", "M", "L", "XL"] },
            { id: 15, name: "Essential Logo", brand: "Puma", category: "camisas", price: 299, badge: "Oferta", img: "https://images.unsplash.com/photo-1529374255404-311a2a4f1fd9?w=600&q=80", sizes: ["M", "L", "XL", "XXL"] },
            { id: 16, name: "Classic V-Neck", brand: "H&M", category: "camisas", price: 199, badge: "Económico", img: "https://images.unsplash.com/photo-1503342217505-b0a15ec3261c?w=600&q=80", sizes: ["S", "M", "L", "XL"] },
            { id: 17, name: "Dri-FIT Training", brand: "Nike", category: "camisas", price: 449, badge: "Nuevo", img: "https://images.unsplash.com/photo-1581655353564-df123a1eb820?w=600&q=80", sizes: ["S", "M", "L", "XL"] },
            { id: 18, name: "Aeroready", brand: "Adidas", category: "camisas", price: 399, badge: "", img: "https://images.unsplash.com/photo-1503342394128-c104d54dba01?w=600&q=80", sizes: ["M", "L", "XL", "XXL"] },
            { id: 19, name: "Graphic Print", brand: "Puma", category: "camisas", price: 379, badge: "", img: "https://images.unsplash.com/photo-1562157873-818bc0726f68?w=600&q=80", sizes: ["S", "M", "L", "XL"] },
            { id: 20, name: "Polo Classic", brand: "Reebok", category: "camisas", price: 499, badge: "Premium", img: "https://images.unsplash.com/photo-1556821840-3a63f95609a7?w=600&q=80", sizes: ["M", "L", "XL"] },
            { id: 21, name: "Cotton Crew", brand: "Uniqlo", category: "camisas", price: 249, badge: "", img: "https://images.unsplash.com/photo-1576566588028-4147f3842f27?w=600&q=80", sizes: ["S", "M", "L", "XL", "XXL"] },
            { id: 22, name: "Club Fleece", brand: "Nike", category: "camisas", price: 549, badge: "", img: "https://images.unsplash.com/photo-1581655353564-df123a1eb820?w=600&q=80", sizes: ["M", "L", "XL"] },
            { id: 23, name: "Badge Sport", brand: "Adidas", category: "camisas", price: 359, badge: "Popular", img: "https://images.unsplash.com/photo-1503341504253-dff4815485f1?w=600&q=80", sizes: ["S", "M", "L", "XL"] },
            { id: 24, name: "Active Dry", brand: "Puma", category: "camisas", price: 429, badge: "Transpirable", img: "https://images.unsplash.com/photo-1582552938357-32b906df40cb?w=600&q=80", sizes: ["M", "L", "XL", "XXL"] },

            // 👖 PANTALONES - Fotos reales de pants
            { id: 25, name: "Tech Fleece Joggers", brand: "Nike", category: "pantalones", price: 899, badge: "Más Vendido", img: "https://images.unsplash.com/photo-1473966968600-fa801b869a1a?w=600&q=80", sizes: ["S", "M", "L", "XL"] },
            { id: 26, name: "Tiro 23 Pants", brand: "Adidas", category: "pantalones", price: 799, badge: "", img: "https://images.unsplash.com/photo-1542272604-787c3835535d?w=600&q=80", sizes: ["S", "M", "L", "XL", "XXL"] },
            { id: 27, name: "Essential Sweat", brand: "Puma", category: "pantalones", price: 649, badge: "Oferta", img: "https://images.unsplash.com/photo-1552374196-1ab2a1c593e8?w=600&q=80", sizes: ["M", "L", "XL"] },
            { id: 28, name: "Slim Chino Navy", brand: "H&M", category: "pantalones", price: 599, badge: "Económico", img: "https://images.unsplash.com/photo-1512436991641-6745cdb1723f?w=600&q=80", sizes: ["30", "32", "34", "36"] },
            { id: 29, name: "Dri-FIT Shorts", brand: "Nike", category: "pantalones", price: 549, badge: "Verano", img: "https://images.unsplash.com/photo-1591195853828-11db59a44f6b?w=600&q=80", sizes: ["S", "M", "L", "XL"] },
            { id: 30, name: "3-Stripes Track", brand: "Adidas", category: "pantalones", price: 749, badge: "Clásico", img: "https://images.unsplash.com/photo-1517438476312-10d79c077509?w=600&q=80", sizes: ["S", "M", "L", "XL"] },
            { id: 31, name: "Active Woven", brand: "Puma", category: "pantalones", price: 699, badge: "", img: "https://images.unsplash.com/photo-1624378439575-d8705ad7ae80?w=600&q=80", sizes: ["30", "32", "34", "36"] },
            { id: 32, name: "Cargo Khaki", brand: "Reebok", category: "pantalones", price: 849, badge: "", img: "https://images.unsplash.com/photo-1541099649105-f69ad21f3246?w=600&q=80", sizes: ["30", "32", "34", "36", "38"] },
            { id: 33, name: "Slim Denim", brand: "Levi's", category: "pantalones", price: 999, badge: "Premium", img: "https://images.unsplash.com/photo-1542272454315-4c01d7abdf4a?w=600&q=80", sizes: ["30", "32", "34", "36"] },
            { id: 34, name: "Hybrid Pants", brand: "Nike", category: "pantalones", price: 779, badge: "", img: "https://images.unsplash.com/photo-1552902865-b72c031ac5ea?w=600&q=80", sizes: ["S", "M", "L", "XL"] },
            { id: 35, name: "Primegreen", brand: "Adidas", category: "pantalones", price: 679, badge: "Eco", img: "https://images.unsplash.com/photo-1617137968427-85924c800a22?w=600&q=80", sizes: ["M", "L", "XL"] },
            { id: 36, name: "Training Shorts", brand: "Puma", category: "pantalones", price: 499, badge: "Verano", img: "https://images.unsplash.com/photo-1594938298603-c8148c4dae35?w=600&q=80", sizes: ["S", "M", "L", "XL"] },

            // 🎒 ACCESORIOS - Fotos reales
            { id: 37, name: "Heritage86 Cap", brand: "Nike", category: "accesorios", price: 299, badge: "Más Vendido", img: "https://images.unsplash.com/photo-1588850561407-ed78c282e89b?w=600&q=80", sizes: ["Única"] },
            { id: 38, name: "Trefoil Cap", brand: "Adidas", category: "accesorios", price: 279, badge: "", img: "https://images.unsplash.com/photo-1514327605112-b887c0e61c0a?w=600&q=80", sizes: ["Única"] },
            { id: 39, name: "Essential Backpack", brand: "Puma", category: "accesorios", price: 399, badge: "Oferta", img: "https://images.unsplash.com/photo-1553062407-98eeb64c6a62?w=600&q=80", sizes: ["Única"] },
            { id: 40, name: "Sport Waistbag", brand: "Nike", category: "accesorios", price: 349, badge: "Práctico", img: "https://images.unsplash.com/photo-1547949003-9792a18a2601?w=600&q=80", sizes: ["Única"] },
            { id: 41, name: "Socks 3-Pack", brand: "Adidas", category: "accesorios", price: 199, badge: "Económico", img: "https://images.unsplash.com/photo-1586350977771-b3b0abd50c82?w=600&q=80", sizes: ["Única"] },
            { id: 42, name: "Leather Belt", brand: "H&M", category: "accesorios", price: 249, badge: "", img: "https://images.unsplash.com/photo-1624222247344-550fb60583dc?w=600&q=80", sizes: ["M", "L", "XL"] },
            { id: 43, name: "Performance Gloves", brand: "Puma", category: "accesorios", price: 179, badge: "Invierno", img: "https://images.unsplash.com/photo-1515955656352-a1fa3ffcd111?w=600&q=80", sizes: ["S", "M", "L"] },
            { id: 44, name: "Sport Sunglasses", brand: "Reebok", category: "accesorios", price: 329, badge: "UV", img: "https://images.unsplash.com/photo-1572635196237-14b3f281503f?w=600&q=80", sizes: ["Única"] },
            { id: 45, name: "Tech Beanie", brand: "Nike", category: "accesorios", price: 229, badge: "", img: "https://images.unsplash.com/photo-1576871337622-98d48d1cf531?w=600&q=80", sizes: ["Única"] },
            { id: 46, name: "Crossbody Mini", brand: "Adidas", category: "accesorios", price: 379, badge: "Nuevo", img: "https://images.unsplash.com/photo-1548036328-c9fa89d128fa?w=600&q=80", sizes: ["Única"] },
            { id: 47, name: "Cat Wallet", brand: "Puma", category: "accesorios", price: 149, badge: "Económico", img: "https://images.unsplash.com/photo-1611591437281-460bfbe1220a?w=600&q=80", sizes: ["Única"] },
            { id: 48, name: "Travel Duffel", brand: "Nike", category: "accesorios", price: 599, badge: "Espacioso", img: "https://images.unsplash.com/photo-1491637639811-60e2756cc1c7?w=600&q=80", sizes: ["Única"] }
        ];

        let cart = JSON.parse(localStorage.getItem('aaUrbanCart')) || [];
        let currentProduct = null, selectedSize = null, quantity = 1;

        const productsContainer = document.getElementById('products-container');
        const cartBtn = document.getElementById('cart-btn'), cartDrawer = document.getElementById('cart-drawer');
        const closeCartBtn = document.getElementById('close-cart'), cartItemsEl = document.getElementById('cart-items');
        const cartTotalEl = document.getElementById('cart-total-price'), cartCountEl = document.querySelector('.cart-count');
        const modal = document.getElementById('quick-view-modal'), modalClose = document.getElementById('modal-close');
        const sizeSelector = document.getElementById('size-selector'), qtyMinus = document.getElementById('qty-minus');
        const qtyPlus = document.getElementById('qty-plus'), qtyValue = document.getElementById('qty-value');
        const addToCartBtn = document.getElementById('add-to-cart-btn');
        const checkoutModal = document.getElementById('checkout-modal'), checkoutClose = document.getElementById('checkout-close');
        const checkoutForm = document.getElementById('checkout-form'), checkoutSummary = document.getElementById('checkout-summary');
        const confirmPayBtn = document.getElementById('confirm-pay-btn');

        const formatPrice = (p) => `C$${p.toLocaleString('es-NI')}`;

        function renderProducts(filter = 'all') {
            productsContainer.innerHTML = '';
            const filtered = filter === 'all' ? products : products.filter(p => p.category === filter);
            filtered.forEach((p, i) => {
                const card = document.createElement('div');
                card.className = 'product-card fade-in';
                card.innerHTML = `<div class="product-img"><img src="${p.img}" alt="${p.brand} ${p.name}" loading="lazy"><${p.badge ? `span class="product-badge">${p.badge}</span>` : ''}<button class="quick-view-btn" data-id="${p.id}">Vista Rápida 👁</button></div><div class="product-info"><div class="product-brand">${p.brand}</div><div class="product-name">${p.name}</div><div class="product-price">${formatPrice(p.price)} <small>NIO</small></div></div>`;
                productsContainer.appendChild(card);
                setTimeout(() => card.classList.add('visible'), 30 * i);
            });
            document.querySelectorAll('.quick-view-btn').forEach(btn => btn.addEventListener('click', () => openQuickView(parseInt(btn.dataset.id))));
        }

        document.querySelectorAll('.filter-btn').forEach(btn => btn.addEventListener('click', () => {
            document.querySelectorAll('.filter-btn').forEach(b => b.classList.remove('active'));
            btn.classList.add('active'); renderProducts(btn.dataset.filter);
        }));

        function openQuickView(id) {
            currentProduct = products.find(p => p.id === id); if (!currentProduct) return;
            document.getElementById('modal-img').src = currentProduct.img;
            document.getElementById('modal-brand').textContent = currentProduct.brand;
            document.getElementById('modal-name').textContent = currentProduct.name;
            document.getElementById('modal-price').textContent = formatPrice(currentProduct.price);
            document.getElementById('modal-price-btn').textContent = formatPrice(currentProduct.price);
            sizeSelector.innerHTML = ''; currentProduct.sizes.forEach(s => {
                const btn = document.createElement('button'); btn.className = 'size-btn'; btn.textContent = s;
                btn.addEventListener('click', () => { document.querySelectorAll('.size-btn').forEach(b => b.classList.remove('selected')); btn.classList.add('selected'); selectedSize = s; });
                sizeSelector.appendChild(btn);
            });
            selectedSize = null; quantity = 1; qtyValue.textContent = quantity;
            modal.classList.add('active'); document.body.style.overflow = 'hidden';
        }

        function closeModal() { modal.classList.remove('active'); document.body.style.overflow = 'auto'; }
        modalClose.addEventListener('click', closeModal);
        modal.addEventListener('click', e => { if (e.target === modal) closeModal(); });
        qtyMinus.addEventListener('click', () => { if (quantity > 1) { quantity--; qtyValue.textContent = quantity; } });
        qtyPlus.addEventListener('click', () => { if (quantity < 20) { quantity++; qtyValue.textContent = quantity; } });

        addToCartBtn.addEventListener('click', () => {
            if (!selectedSize) { alert('⚠️ Selecciona una talla'); return; }
            const item = { id: currentProduct.id, name: currentProduct.name, brand: currentProduct.brand, price: currentProduct.price, size: selectedSize, qty: quantity, img: currentProduct.img, category: currentProduct.category };
            const existing = cart.find(c => c.id === item.id && c.size === item.size);
            if (existing) existing.qty += item.qty; else cart.push(item);
            saveCart(); updateCartUI(); closeModal(); cartDrawer.classList.add('active');
            addToCartBtn.textContent = '¡Agregado! ✓'; setTimeout(() => addToCartBtn.innerHTML = `Agregar - <span id="modal-price-btn">${formatPrice(currentProduct.price)}</span>`, 1500);
        });

        function saveCart() { localStorage.setItem('aaUrbanCart', JSON.stringify(cart)); }

        function updateCartUI() {
            cartCountEl.textContent = cart.reduce((s, i) => s + i.qty, 0); cartItemsEl.innerHTML = ''; let total = 0;
            if (cart.length === 0) cartItemsEl.innerHTML = '<p style="text-align:center;color:var(--text-muted);padding:2rem;">Tu carrito está vacío 🛒</p>';
            else cart.forEach((item, idx) => {
                const sub = item.price * item.qty; total += sub;
                const el = document.createElement('div'); el.className = 'cart-item';
                el.innerHTML = `<div class="cart-item-img"><img src="${item.img}"></div><div class="cart-item-info"><div class="cart-item-name">${item.brand} ${item.name}</div><div class="cart-item-meta">Talla: ${item.size} | Cant: ${item.qty}</div><div class="cart-item-price">${formatPrice(sub)}</div><span class="remove-item" data-index="${idx}">🗑 Eliminar</span></div>`;
                cartItemsEl.appendChild(el);
            });
            cartTotalEl.textContent = formatPrice(total);
        }

        cartBtn.addEventListener('click', () => cartDrawer.classList.add('active'));
        closeCartBtn.addEventListener('click', () => cartDrawer.classList.remove('active'));
        cartItemsEl.addEventListener('click', e => { if (e.target.classList.contains('remove-item')) { cart.splice(parseInt(e.target.dataset.index), 1); saveCart(); updateCartUI(); } });

        document.querySelector('.checkout-btn').addEventListener('click', () => {
            if (cart.length === 0) { alert('⚠️ Tu carrito está vacío.'); return; }
            renderCheckoutSummary(); checkoutModal.classList.add('active'); document.body.style.overflow = 'hidden'; cartDrawer.classList.remove('active');
        });
        checkoutClose.addEventListener('click', () => { checkoutModal.classList.remove('active'); document.body.style.overflow = 'auto'; });
        checkoutModal.addEventListener('click', e => { if (e.target === checkoutModal) { checkoutModal.classList.remove('active'); document.body.style.overflow = 'auto'; } });

        function renderCheckoutSummary() {
            let html = '<h3 style="margin-bottom:0.6rem;font-weight:600;color:var(--accent);font-size:1rem;">📋 Resumen</h3>'; let total = 0;
            cart.forEach(item => {
                const sub = item.price * item.qty; total += sub;
                html += `<div style="display:flex;justify-content:space-between;margin:0.3rem 0;font-size:0.85rem;"><span>${item.qty}x ${item.name} <small style="color:var(--text-muted)">(${item.size})</small></span><span style="font-weight:600;">${formatPrice(sub)}</span></div>`;
            });
            html += `<hr style="border:0;border-top:1px solid var(--border);margin:0.6rem 0;"><div style="display:flex;justify-content:space-between;font-weight:700;font-size:1.1rem;color:var(--accent);"><span>Total:</span><span>${formatPrice(total)}</span></div>`;
            checkoutSummary.innerHTML = html;
        }

        checkoutForm.addEventListener('submit', e => {
            e.preventDefault();
            const name = document.getElementById('cust-name').value.trim(), phone = document.getElementById('cust-phone').value.trim(), email = document.getElementById('cust-email').value.trim(), address = document.getElementById('cust-address').value.trim(), payment = document.querySelector('input[name="payment"]:checked').value;
            if (!name || !phone || !email || !address) { alert('⚠️ Completa todos los campos.'); return; }
            confirmPayBtn.disabled = true; confirmPayBtn.textContent = 'Procesando... ⏳';
            setTimeout(() => {
                const orderId = 'AA-' + Date.now().toString().slice(-6), totalFinal = cart.reduce((s, i) => s + i.price * i.qty, 0);
                let msg = `✅ ¡Pedido Confirmado!\n\n📦 Orden: ${orderId}\n👤 ${name}\n📞 ${phone}\n💰 ${formatPrice(totalFinal)}\n💳 ${payment}\n\n📧 Confirmación: ${email}\n📍 Entrega: 2-5 días\n\n🔥 AA URBAN - Copias Premium`;
                if (payment === 'transferencia') msg += `\n\n🏦 Transferencia:\nBanco: BANPRO/BAC\nCuenta: 123-456-7890\nTitular: AA URBAN\n📲 WhatsApp: +505 8888-9999`;
                else if (payment === 'contraentrega') msg += `\n\n💵 Pago en efectivo al recibir.`;
                else msg += `\n\n📮 Giro postal disponible.`;
                alert(msg); cart = []; saveCart(); updateCartUI(); checkoutForm.reset(); confirmPayBtn.disabled = false; confirmPayBtn.textContent = 'Confirmar Pedido'; checkoutModal.classList.remove('active'); document.body.style.overflow = 'auto';
            }, 1500);
        });

        const observer = new IntersectionObserver(entries => entries.forEach(e => e.isIntersecting && e.target.classList.add('visible')), { threshold: 0.1 });
        document.querySelectorAll('.fade-in').forEach(el => observer.observe(el));
        const menuToggle = document.getElementById('menu-toggle'), navLinks = document.querySelector('.nav-links');
        if (menuToggle) menuToggle.addEventListener('click', () => { const h = navLinks.style.display === 'flex'; navLinks.style.display = h ? 'none' : 'flex'; navLinks.style.flexDirection = 'column'; navLinks.style.position = 'absolute'; navLinks.style.top = '70px'; navLinks.style.right = '5%'; navLinks.style.background = 'var(--surface)'; navLinks.style.padding = '1rem'; navLinks.style.borderRadius = 'var(--radius)'; navLinks.style.border = '1px solid var(--border)'; });

        document.addEventListener('DOMContentLoaded', () => { renderProducts(); updateCartUI(); });
    </script>
</body>

</html>
"""

with open('index.html', 'w') as f:
    f.write(html_content)
