<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no, viewport-fit=cover">
    <title>Type telegram</title>
    <link href="https://fonts.googleapis.com/css2?family=Roboto:wght@400;500;700&display=swap" rel="stylesheet">
    <style>
        :root {
            --bg: #0e1621; --header: #17212b; --search: #242f3d;
            --text: #ffffff; --subtext: #7f91a4; --accent: #5eb5f7;
            --msg-out: #2b5278; --msg-in: #182533; --gold: #ffd700;
            --divider: #101921; --green: #4dcd5e; --purple: #9b59b6;
        }
        * { box-sizing: border-box; margin: 0; padding: 0; font-family: 'Roboto', sans-serif; -webkit-tap-highlight-color: transparent; }
        body { background-color: var(--bg); color: var(--text); height: 100vh; display: flex; flex-direction: column; overflow: hidden; user-select: none; position: relative; }

        /* ГЛАВНЫЙ ЭКРАН */
        #main-screen { display: flex; flex-direction: column; height: 100vh; }
        .header { background-color: var(--header); padding: 10px 16px; display: flex; justify-content: space-between; align-items: center; height: 56px; flex-shrink: 0; }
        .header-title { font-size: 20px; font-weight: 500; }
        .header-stars { color: var(--gold); font-size: 14px; font-weight: 500; background: rgba(255, 215, 0, 0.1); padding: 4px 10px; border-radius: 12px; }
        .premium-badge { font-size: 10px; background: linear-gradient(45deg, #ffd700, #ffaa00); color: black; padding: 2px 6px; border-radius: 4px; margin-left: 6px; font-weight: bold; vertical-align: middle; }

        .search-container { padding: 0 16px 8px 16px; background-color: var(--header); flex-shrink: 0; }
        .search-bar { background-color: var(--search); border-radius: 8px; padding: 8px 12px; display: flex; align-items: center; color: var(--subtext); }
        .search-bar input { background: transparent; border: none; color: white; outline: none; margin-left: 10px; width: 100%; font-size: 16px; }

        .main-content { flex: 1; overflow-y: auto; }
        .chat-item { display: flex; padding: 10px 16px; cursor: pointer; transition: background 0.1s; }
        .chat-item:active { background-color: var(--search); }
        .avatar { width: 54px; height: 54px; border-radius: 50%; display: flex; justify-content: center; align-items: center; font-size: 20px; font-weight: 500; color: white; margin-right: 12px; flex-shrink: 0; }
        .chat-content { flex: 1; display: flex; flex-direction: column; justify-content: center; border-bottom: 1px solid var(--divider); padding-bottom: 10px; }
        .chat-top { display: flex; justify-content: space-between; align-items: baseline; margin-bottom: 4px; }
        .chat-name { font-size: 16px; font-weight: 500; }
        .chat-time { font-size: 12px; color: var(--subtext); }
        .chat-bottom { display: flex; justify-content: space-between; align-items: center; }
        .chat-last { font-size: 14px; color: var(--subtext); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; max-width: 220px; }

        .bottom-nav { background-color: var(--header); display: flex; padding: 8px 0 12px 0; border-top: 1px solid var(--divider); flex-shrink: 0; }
        .nav-btn { flex: 1; background: none; border: none; display: flex; flex-direction: column; align-items: center; color: var(--subtext); cursor: pointer; }
        .nav-btn.active { color: var(--accent); }
        .nav-btn svg { width: 24px; height: 24px; margin-bottom: 4px; fill: currentColor; }
        .nav-btn span { font-size: 11px; font-weight: 500; }

        /* МАГАЗИН */
        .shop-screen { display: none; padding: 16px; flex: 1; overflow-y: auto; background-color: var(--bg); }
        .shop-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 16px; }
        .shop-title { font-size: 20px; font-weight: 500; }
        .shop-balance { color: var(--gold); font-weight: bold; font-size: 16px; }
        
        .gift-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; }
        .gift-card { background-color: var(--header); border-radius: 16px; padding: 16px 12px; display: flex; flex-direction: column; align-items: center; position: relative; text-align: center; border: 1px solid transparent; }
        
        .gift-img { width: 80px; height: 80px; object-fit: contain; margin-bottom: 8px; filter: drop-shadow(0 10px 10px rgba(0,0,0,0.6)); animation: float 3s ease-in-out infinite; }
        @keyframes float { 0% { transform: translateY(0px) rotate(0deg); } 50% { transform: translateY(-5px) rotate(2deg); } 100% { transform: translateY(0px) rotate(0deg); } }
        
        .gift-name { font-size: 15px; font-weight: 500; margin-bottom: 2px; }
        .gift-sub { font-size: 12px; color: var(--subtext); margin-bottom: 8px; }
        .gift-price { color: var(--gold); font-size: 14px; font-weight: bold; margin-bottom: 12px; }
        .buy-btn { background-color: var(--accent); color: white; border: none; padding: 8px 0; border-radius: 10px; font-weight: 500; width: 100%; cursor: pointer; font-size: 14px; }
        .buy-btn:active { background-color: #3f6da3; }

        .gift-card.nft { border: 1px solid var(--purple); background: linear-gradient(180deg, #17212b 0%, #241c33 100%); }
        .nft-badge { position: absolute; top: 8px; right: 8px; background: linear-gradient(45deg, #9b59b6, #8e44ad); color: white; font-size: 9px; font-weight: bold; padding: 3px 6px; border-radius: 4px; text-transform: uppercase; }
        .gift-card.nft .gift-price { color: #d7bde2; }
        .gift-card.nft .buy-btn { background-color: var(--purple); }
        .gift-card.nft .gift-img { filter: drop-shadow(0 0 15px var(--purple)); }

        .gift-card.gold { border: 1px solid var(--gold); background: linear-gradient(180deg, #17212b 0%, #2e2714 100%); }
        .gold-badge { position: absolute; top: 8px; right: 8px; background: linear-gradient(45deg, #ffd700, #ffaa00); color: black; font-size: 9px; font-weight: bold; padding: 3px 6px; border-radius: 4px; text-transform: uppercase; }
        .gift-card.gold .gift-price { color: #ffeb3b; }
        .gift-card.gold .buy-btn { background-color: #d4af37; }
        .gift-card.gold .gift-img { filter: drop-shadow(0 0 15px gold); }

        /* ЭКРАН ЧАТА */
        .chat-screen { position: fixed; top: 0; left: 0; width: 100%; height: 100%; background-color: var(--bg); z-index: 50; display: none; flex-direction: column; }
        .chat-header { background-color: var(--header); height: 56px; display: flex; align-items: center; padding: 0 8px; border-bottom: 1px solid var(--divider); flex-shrink: 0; }
        .chat-back-btn { background: none; border: none; color: var(--accent); padding: 8px; cursor: pointer; }
        .chat-back-btn svg { width: 24px; height: 24px; fill: currentColor; }
        .chat-header-info { display: flex; flex-direction: column; margin-left: 4px; }
        .chat-header-name { font-weight: 500; font-size: 16px; }
        .chat-header-status { font-size: 13px; color: var(--subtext); }
        
        .messages-area { flex: 1; overflow-y: auto; padding: 16px; display: flex; flex-direction: column; }
        .msg { max-width: 75%; padding: 6px 10px; border-radius: 12px; margin-bottom: 6px; font-size: 15px; line-height: 1.3; position: relative; word-wrap: break-word; }
        .msg.my { align-self: flex-end; background-color: var(--msg-out); border-bottom-right-radius: 4px; }
        .msg.their { align-self: flex-start; background-color: var(--msg-in); border-bottom-left-radius: 4px; }
        .msg-time { font-size: 11px; color: rgba(255,255,255,0.6); float: right; margin: 4px 0 0 8px; }

        .chat-input-area { background-color: var(--header); padding: 8px; display: flex; align-items: flex-end; flex-shrink: 0; }
        .chat-input-area input { flex: 1; background-color: var(--msg-in); border: none; border-radius: 20px; padding: 12px 16px; color: white; outline: none; font-size: 15px; }
        .send-btn { background: var(--accent); border: none; width: 44px; height: 44px; border-radius: 50%; display: flex; justify-content: center; align-items: center; margin-left: 8px; cursor: pointer; }
        .send-btn svg { width: 20px; height: 20px; fill: white; margin-left: 2px; }

        /* АНИМАЦИЯ ПОКУПКИ */
        #gift-overlay { position: fixed; top: 0; left: 0; width: 100%; height: 100%; background: rgba(0,0,0,0.85); z-index: 999; display: none; justify-content: center; align-items: center; flex-direction: column; }
        #gift-animation-img { width: 150px; height: 150px; object-fit: contain; animation: pop 0.6s ease-out forwards; filter: drop-shadow(0 10px 20px rgba(0,0,0,0.8)); }
        .gift-text { color: white; font-size: 24px; font-weight: bold; margin-top: 20px; opacity: 0; animation: fadeIn 0.5s 0.3s forwards; text-shadow: 0 2px 5px rgba(0,0,0,0.5); }
        @keyframes pop { 0% { transform: scale(0); opacity: 0; } 50% { transform: scale(1.2); opacity: 1; } 100% { transform: scale(1); opacity: 1; } }
        @keyframes fadeIn { from { opacity: 0; transform: translateY(10px); } to { opacity: 1; transform: translateY(0); } }

        /* Поиск и Каналы */
        .search-results { display: none; }
        .channel-item .avatar { border-radius: 12px; background: linear-gradient(45deg, #2b5278, #1e3a5f); }
        .create-channel-btn { display: block; width: 100%; padding: 15px; background-color: var(--header); border: none; color: var(--accent); font-size: 16px; font-weight: 500; text-align: center; cursor: pointer; border-top: 1px solid var(--divider); }
    </style>
</head>
<body>

    <div id="gift-overlay">
        <img id="gift-animation-img" src="" alt="gift">
        <div class="gift-text" id="gift-text">Подарок куплен!</div>
    </div>

    <!-- ГЛАВНЫЙ ЭКРАН (СРАЗУ ОТКРЫВАЕТСЯ) -->
    <div id="main-screen">
        <div class="header">
            <span class="header-title">Type telegram <span class="premium-badge">PREMIUM</span></span>
            <span class="header-stars" id="balance">⭐ 30 000 000</span>
        </div>
        
        <div class="search-container">
            <div class="search-bar">
                <svg viewBox="0 0 24 24"><path d="M15.5 14h-.79l-.28-.27C15.41 12.59 16 11.11 16 9.5 16 5.91 13.09 3 9.5 3S3 5.91 3 9.5 5.91 16 9.5 16c1.61 0 3.09-.59 4.23-1.57l.27.28v.79l5 4.99L20.49 19l-4.99-5zm-6 0C7.01 14 5 11.99 5 9.5S7.01 5 9.5 5 14 7.01 14 9.5 11.99 14 9.5 14z"/></svg>
                <input type="text" id="search-input" placeholder="Поиск людей и каналов..." oninput="filterSearch()">
            </div>
        </div>

        <div class="main-content" id="chats-list">
            <div class="chat-item" onclick="openChat('Анна', 'был(а) недавно')">
                <div class="avatar" style="background: #e91e63;">А</div>
                <div class="chat-content">
                    <div class="chat-top"><span class="chat-name">Анна</span><span class="chat-time">14:20</span></div>
                    <div class="chat-bottom"><span class="chat-last">Привет! Как дела?</span></div>
                </div>
            </div>
            <div class="chat-item" onclick="openChat('Борис', 'был(а) в 12:30')">
                <div class="avatar" style="background: #4caf50;">Б</div>
                <div class="chat-content">
                    <div class="chat-top"><span class="chat-name">Борис</span><span class="chat-time">12:15</span></div>
                    <div class="chat-bottom"><span class="chat-last">Скинь код пожалуйста</span></div>
                </div>
            </div>
            <div class="chat-item" onclick="openChat('Виктор', 'онлайн')">
                <div class="avatar" style="background: #ff9800;">В</div>
                <div class="chat-content">
                    <div class="chat-top"><span class="chat-name">Виктор</span><span class="chat-time">11:05</span></div>
                    <div class="chat-bottom"><span class="chat-last">Встречаемся в 18:00</span></div>
                </div>
            </div>
        </div>

        <div class="main-content hidden" id="channels-list">
            <div class="chat-item channel-item" onclick="openChat('Новости IT', '1 234 подписчика', true)">
                <div class="avatar">📢</div>
                <div class="chat-content">
                    <div class="chat-top"><span class="chat-name">Новости IT</span><span class="chat-time">12:00</span></div>
                    <div class="chat-bottom"><span class="chat-last">Вышел новый iPhone!</span></div>
                </div>
            </div>
            <div class="chat-item channel-item" onclick="openChat('Мемы', '5 678 подписчиков', true)">
                <div class="avatar">😂</div>
                <div class="chat-content">
                    <div class="chat-top"><span class="chat-name">Мемы</span><span class="chat-time">10:30</span></div>
                    <div class="chat-bottom"><span class="chat-last">Смешная картинка дня</span></div>
                </div>
            </div>
            <button class="create-channel-btn" onclick="createChannel()">+ Создать канал</button>
        </div>

        <div class="main-content hidden" id="search-results">
            <!-- Сюда будут выводиться результаты поиска -->
        </div>
    </div>

    <div id="shop-screen" class="shop-screen">
        <div class="shop-header">
            <div class="shop-title">Подарки</div>
            <div class="shop-balance" id="shop-balance">⭐ 30 000 000</div>
        </div>
        <div class="gift-grid">
            <div class="gift-card">
                <img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Smilies/Frog.png" class="gift-img" alt="Пепе">
                <div class="gift-name">Пепе</div><div class="gift-sub">Обычный</div><div class="gift-price">15 000 ⭐</div>
                <button class="buy-btn" onclick="buyGift('Пепе', 15000, 'https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Smilies/Frog.png')">Купить</button>
            </div>
            <div class="gift-card gold">
                <div class="gold-badge">GOLD</div>
                <img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Smilies/Frog.png" class="gift-img" style="filter: sepia(1) saturate(5) hue-rotate(5deg) drop-shadow(0 0 10px gold);" alt="Золотой Пепе">
                <div class="gift-name">Пепе</div><div class="gift-sub">Золотой</div><div class="gift-price">500 000 ⭐</div>
                <button class="buy-btn" onclick="buyGift('Пепе (Золотой)', 500000, 'https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Smilies/Frog.png')">Купить</button>
            </div>
            <div class="gift-card nft">
                <div class="nft-badge">NFT</div>
                <img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Smilies/Frog.png" class="gift-img" style="filter: hue-rotate(270deg) drop-shadow(0 0 10px purple);" alt="NFT Пепе">
                <div class="gift-name">Plush Pepe</div><div class="gift-sub">Коллекционный</div><div class="gift-price">2 500 000 ⭐</div>
                <button class="buy-btn" onclick="buyGift('Plush Pepe', 2500000, 'https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Smilies/Frog.png')">Купить</button>
            </div>
            <div class="gift-card nft">
                <div class="nft-badge">NFT</div>
                <img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Smilies/Frog.png" class="gift-img" style="filter: grayscale(1) brightness(1.5) drop-shadow(0 0 15px cyan);" alt="Платиновый Пепе">
                <div class="gift-name">Пепе Платиновый</div><div class="gift-sub">Ультра Редкий</div><div class="gift-price">10 000 000 ⭐</div>
                <button class="buy-btn" onclick="buyGift('Пепе Платиновый', 10000000, 'https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Smilies/Frog.png')">Купить</button>
            </div>
            <div class="gift-card"><img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Animals/Bear%20Face.png" class="gift-img" alt="Мишка"><div class="gift-name">Мишка</div><div class="gift-sub">Классика</div><div class="gift-price">15 ⭐</div><button class="buy-btn" onclick="buyGift('Мишка', 15, 'https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Animals/Bear%20Face.png')">Купить</button></div>
            <div class="gift-card"><img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Smilies/Red%20Heart.png" class="gift-img" alt="Сердце"><div class="gift-name">Сердце</div><div class="gift-sub">Романтика</div><div class="gift-price">15 ⭐</div><button class="buy-btn" onclick="buyGift('Сердце', 15, 'https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Smilies/Red%20Heart.png')">Купить</button></div>
            <div class="gift-card"><img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Plants/Rose.png" class="gift-img" alt="Роза"><div class="gift-name">Роза</div><div class="gift-sub">Цветок</div><div class="gift-price">25 ⭐</div><button class="buy-btn" onclick="buyGift('Роза', 25, 'https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Plants/Rose.png')">Купить</button></div>
            <div class="gift-card"><img src="https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Food/Birthday%20Cake.png" class="gift-img" alt="Торт"><div class="gift-name">Торт</div><div class="gift-sub">Праздник</div><div class="gift-price">50 ⭐</div><button class="buy-btn" onclick="buyGift('Торт', 50, 'https://raw.githubusercontent.com/Tarikul-Islam-Anik/Animated-Fluent-Emojis/master/Emojis/Food/Birthday%20Cake.png')">Купить</button></div>
        </div>
    </div>

    <!-- НИЖНЕЕ МЕНЮ (СРАЗУ ВИДИМОЕ) -->
    <div class="bottom-nav" id="bottom-nav">
        <button class="nav-btn active" id="nav-chats" onclick="switchTab('chats')">
            <svg viewBox="0 0 24 24"><path d="M20 2H4c-1.1 0-2 .9-2 2v18l4-4h14c1.1 0 2-.9 2-2V4c0-1.1-.9-2-2-2z"/></svg>
            <span>Чаты</span>
        </button>
        <button class="nav-btn" id="nav-channels" onclick="switchTab('channels')">
            <svg viewBox="0 0 24 24"><path d="M21 6h-2v9H6v2c0 .55.45 1 1 1h11l4 4V7c0-.55-.45-1-1-1zm-4 6V3c0-.55-.45-1-1-1H3c-.55 0-1 .45-1 1v14l4-4h10c.55 0 1-.45 1-1z"/></svg>
            <span>Каналы</span>
        </button>
        <button class="nav-btn" id="nav-shop" onclick="switchTab('shop')">
            <svg viewBox="0 0 24 24"><path d="M20 6h-2.18c.11-.31.18-.65.18-1 0-1.66-1.34-3-3-3-1.05 0-1.96.54-2.5 1.35l-.5.67-.5-.68C10.96 2.54 10.05 2 9 2 7.34 2 6 3.34 6 5c0 .35.07.69.18 1H4c-1.11 0-1.99.89-1.99 2L2 19c0 1.11.89 2 2 2h16c1.11 0 2-.89 2-2V8c0-1.11-.89-2-2-2zm-5-2c.55 0 1 .45 1 1s-.45 1-1 1-1-.45-1-1 .45-1 1-1zM9 4c.55 0 1 .45 1 1s-.45 1-1 1-1-.45-1-1 .45-1 1-1zm11 15H4v-2h16v2zm0-5H4V8h5.08L7 10.83 8.62 12 11 8.76l1-1.36 1 1.36L15.38 12 17 10.83 14.92 8H20v6z"/></svg>
            <span>Подарки</span>
        </button>
    </div>

    <div id="chat-screen" class="chat-screen">
        <div class="chat-header">
            <button class="chat-back-btn" onclick="closeChat()">
                <svg viewBox="0 0 24 24"><path d="M20 11H7.83l5.59-5.59L12 4l-8 8 8 8 1.41-1.41L7.83 13H20v-2z"/></svg>
            </button>
            <div class="chat-header-info">
                <span class="chat-header-name" id="chat-title">Имя</span>
                <span class="chat-header-status" id="chat-status">Статус</spa
