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
            --divider: #101921; --purple: #9b59b6; --badge-bg: #2b5278;
            --card-bg: #1c2733; --button-bg: #232e3c;
        }
        * { box-sizing: border-box; margin: 0; padding: 0; font-family: 'Roboto', sans-serif; -webkit-tap-highlight-color: transparent; }
        body { background-color: var(--bg); color: var(--text); height: 100vh; display: flex; flex-direction: column; overflow: hidden; user-select: none; position: relative; }

        /* ГЛАВНЫЙ ЭКРАН */
        #main-screen { display: flex; flex-direction: column; height: 100vh; }
        .header { background-color: var(--header); padding: 10px 16px; display: flex; flex-direction: column; gap: 10px; flex-shrink: 0; }
        .top-row { display: flex; justify-content: space-between; align-items: center; }
        .header-title { font-size: 20px; font-weight: 500; }
        .search-bar { background-color: var(--search); border-radius: 10px; padding: 10px 14px; display: flex; align-items: center; color: var(--subtext); }
        .search-bar svg { width: 20px; height: 20px; fill: var(--subtext); margin-right: 10px; }
        .search-bar input { background: transparent; border: none; color: white; outline: none; width: 100%; font-size: 16px; }
        
        .main-content { flex: 1; overflow-y: auto; }
        .chat-item { display: flex; padding: 10px 16px; cursor: pointer; transition: background 0.1s; align-items: center; }
        .chat-item:active { background-color: var(--search); }
        .avatar { width: 54px; height: 54px; border-radius: 50%; display: flex; justify-content: center; align-items: center; font-size: 20px; font-weight: 500; color: white; margin-right: 12px; flex-shrink: 0; }
        .chat-content { flex: 1; display: flex; flex-direction: column; justify-content: center; border-bottom: 1px solid var(--divider); padding-bottom: 10px; }
        .chat-top { display: flex; justify-content: space-between; align-items: baseline; margin-bottom: 4px; }
        .chat-name { font-size: 16px; font-weight: 500; }
        .chat-time { font-size: 12px; color: var(--subtext); }
        .chat-bottom { display: flex; justify-content: space-between; align-items: center; }
        .chat-last { font-size: 14px; color: var(--subtext); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; max-width: 220px; }

        /* НИЖНЕЕ МЕНЮ */
        .bottom-nav { background-color: var(--header); display: flex; padding: 8px 0 12px 0; border-top: 1px solid var(--divider); flex-shrink: 0; }
        .nav-btn { flex: 1; background: none; border: none; display: flex; flex-direction: column; align-items: center; color: var(--subtext); cursor: pointer; position: relative; }
        .nav-btn.active { color: var(--accent); }
        .nav-btn svg { width: 26px; height: 26px; margin-bottom: 4px; fill: currentColor; }
        .nav-btn span { font-size: 11px; font-weight: 500; }
        .nav-badge { position: absolute; top: -2px; right: 15px; background: var(--accent); color: white; font-size: 10px; font-weight: bold; padding: 2px 6px; border-radius: 10px; }

        /* ЭКРАН ПРОФИЛЯ */
        .profile-screen { display: none; flex-direction: column; height: 100vh; background-color: var(--bg); overflow-y: auto; padding-bottom: 70px; }
        .profile-header { display: flex; justify-content: space-between; padding: 10px 16px; background-color: transparent; }
        .profile-header-icon { background-color: rgba(255,255,255,0.1); border-radius: 50%; width: 40px; height: 40px; display: flex; justify-content: center; align-items: center; color: white; cursor: pointer; }
        
        .profile-top { display: flex; flex-direction: column; align-items: center; margin-top: 10px; }
        .profile-avatar { width: 120px; height: 120px; border-radius: 50%; background: #333; display: flex; justify-content: center; align-items: center; font-size: 40px; margin-bottom: 15px; border: 2px solid var(--accent); cursor: pointer; overflow: hidden; }
        .profile-avatar img { width: 100%; height: 100%; object-fit: cover; }
        .profile-name { font-size: 24px; font-weight: 500; margin-bottom: 5px; }
        .profile-status { color: var(--accent); font-size: 14px; display: flex; align-items: center; gap: 5px; margin-bottom: 20px; }
        
        .profile-actions { display: flex; gap: 10px; padding: 0 16px; margin-bottom: 20px; justify-content: center; }
        .action-btn { background-color: var(--button-bg); color: var(--text); border: none; border-radius: 12px; padding: 10px 15px; display: flex; flex-direction: column; align-items: center; gap: 5px; font-size: 12px; cursor: pointer; flex: 1; }
        .action-btn svg { width: 24px; height: 24px; fill: currentColor; }

        .info-card { background-color: var(--card-bg); border-radius: 12px; margin: 0 16px 20px 16px; padding: 0 16px; }
        .info-row { padding: 12px 0; border-bottom: 1px solid rgba(255,255,255,0.05); display: flex; justify-content: space-between; align-items: center; cursor: pointer; }
        .info-row:last-child { border-bottom: none; }
        .info-value { font-size: 16px; color: var(--text); margin-bottom: 2px; }
        .info-label { font-size: 12px; color: var(--subtext); }
        
        .profile-tabs { display: flex; border-bottom: 1px solid var(--divider); margin: 0 16px; }
        .profile-tab { flex: 1; text-align: center; padding: 12px 0; color: var(--subtext); font-weight: 500; cursor: pointer; border-bottom: 2px solid transparent; }
        .profile-tab.active { color: var(--accent); border-bottom-color: var(--accent); }

        /* МАГАЗИН ПОДАРКОВ */
        .gift-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; padding: 16px; }
        .gift-card { background-color: var(--card-bg); border-radius: 16px; padding: 16px 12px; display: flex; flex-direction: column; align-items: center; position: relative; text-align: center; border: 1px solid transparent; }
        .gift-img { width: 80px; height: 80px; object-fit: contain; margin-bottom: 8px; filter: drop-shadow(0 10px 10px rgba(0,0,0,0.6)); animation: float 3s ease-in-out infinite; }
        @keyframes float { 0% { transform: translateY(0px) rotate(0deg); } 50% { transform: translateY(-5px) rotate(2deg); } 100% { transform: translateY(0px) rotate(0deg); } }
        .gift-name { font-size: 15px; font-weight: 500; margin-bottom: 2px; }
        .gift-sub { font-size: 12px; color: var(--subtext); margin-bottom: 8px; }
        .gift-price { color: var(--gold); font-size: 14px; font-weight: bold; margin-bottom: 12px; }
        .buy-btn { background-color: var(--accent); color: white; border: none; padding: 8px 0; border-radius: 10px; font-weight: 500; width: 100%; cursor: pointer; font-size: 14px; }
        
        .gift-card.nft { border: 1px solid var(--purple); background: linear-gradient(180deg, #17212b 0%, #241c33 100%); }
        .nft-badge { position: absolute; top: 8px; right: 8px; background: linear-gradient(45deg, #9b59b6, #8e44ad); color: white; font-size: 9px; font-weight: bold; padding: 3px 6px; border-radius: 4px; text-transform: uppercase; }
        .gift-card.gold { border: 1px solid var(--gold); background: linear-gradient(180deg, #17212b 0%, #2e2714 100%); }
        .gold-badge { position: absolute; top: 8px; right: 8px; background: linear-gradient(45deg, #ffd700, #ffaa00); color: black; font-size: 9px; font-weight: bold; padding: 3px 6px; border-radius: 4px; text-transform: uppercase; }

        /* ЭКРАН РЕДАКТИРОВАНИЯ АККАУНТА */
        .account-screen { display: none; flex-direction: column; height: 100vh; background-color: var(--bg); overflow-y: auto; }
        .account-header { background-color: var(--header); padding: 10px 16px; display: flex; align-items: center; gap: 15px; }
        .account-header-title { font-size: 20px; font-weight: 500; }
        
        .account-section { background-color: var(--card-bg); border-radius: 12px; margin: 16px; padding: 0 16px; }
        .account-row { padding: 15px 0; border-bottom: 1px solid rgba(255,255,255,0.05); }
        .account-row:last-child { border-bottom: none; }
        .account-label { font-size: 14px; color: var(--accent); margin-bottom: 5px; }
        .account-input { background: transparent; border: none; color: var(--text); font-size: 16px; outline: none; width: 100%; border-bottom: 1px solid var(--divider); padding-bottom: 5px; }
        .account-input:focus { border-bottom-color: var(--accent); }
        
        .account-hint { font-size: 14px; color: var(--subtext); padding: 0 16px 16px 16px; }
        
        .account-info-row { display: flex; align-items: center; gap: 15px; padding: 15px 16px; border-bottom: 1px solid var(--divider); cursor: pointer; }
        .account-info-row:last-child { border-bottom: none; }
        .account-icon { width: 40px; height: 40px; border-radius: 50%; display: flex; justify-content: center; align-items: center; font-size: 20px; color: white; }
        .account-info-text { flex: 1; }
        .account-info-value { font-size: 16px; color: var(--text); }
        .account-info-label { font-size: 13px; color: var(--subtext); }
        .account-info-edit { color: var(--subtext); font-size: 20px; }

        /* ЭКРАН ЧАТА */
        .chat-screen { position: fixed; top: 0; left: 0; width: 100%; height: 100%; background-color: var(--bg); z-index: 50; display: none; flex-direction: column; }
        .chat-header { background-color: var(--header); height: 56px; display: flex; align-items: center; padding: 0 8px; border-bottom: 1px solid var(--divider); flex-shrink: 0; }
        .chat-back-btn { background: none; border: none; color: var(--accent); padding: 8px; cursor: pointer; }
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

        /* Анимация покупки */
        #gift-overlay { position: fixed; top: 0; left: 0; width: 100%; height: 100%; background: rgba(0,0,0,0.85); z-index: 999; display: none; justify-content: center; align-items: center; flex-direction: column; }
        #gift-animation-img { width: 150px; height: 150px; object-fit: contain; animation: pop 0.6s ease-out forwards; filter: drop-shadow(0 10px 20px rgba(0,0,0,0.8)); }
        .gift-text { color: white; font-size: 24px; font-weight: bold; margin-top: 20px; opacity: 0; animation: fadeIn 0.5s 0.3s forwards; }
        @keyframes pop { 0% { transform: scale(0); opacity: 0; } 50% { transform: scale(1.2); opacity: 1; } 100% { transform: scale(1); opacity: 1; } }
        @keyframes fadeIn { from { opacity: 0; transform: translateY(10px); } to { opacity: 1; transform: translateY(0); } }

        .hidden { display: none !important; }
    </style>
</head>
<body>

    <div id="gift-overlay">
        <img id="gift-animation-img" src="" alt="gift">
        <div class="gift-text" id="gift-text">Подарок куплен!</div>
    </div>

    <!-- ГЛАВНЫЙ ЭКРАН -->
    <div id="main-screen">
        <div class="header">
            <div class="top-row">
                <span class="header-title">Type telegram</span>
                <span style="font-size: 20px; color: var(--subtext);">⋮</span>
            </div>
            <div class="search-bar">
                <svg viewBox="0 0 24 24"><path d="M15.5 14h-.79l-.28-.27C15.41 12.59 16 11.11 16 9.5 16 5.91 13.09 3 9.5 3S3 5.91 3 9.5 5.91 16 9.5 16c1.61 0 3.09-.59 4.23-1.57l.27.28v.79l5 4.99L20.49 19l-4.99-5zm-6 0C7.01 14 5 11.99 5 9.5S7.01 5 9.5 5 14 7.01 14 9.5 11.99 14 9.5 14z"/></svg>
                <input type="text" placeholder="Поиск чатов">
            </div>
        </div>

        <div class="main-content" id="chats-list">
            <div class="chat-item" onclick="openChat('Тест-чат', 'ваш личный чат')">
                <div class="avatar" style="background-color: #5eb5f7;">📝</div>
                <div class="chat-content">
                    <div class="chat-top"><span class="chat-name">Тест-чат</span><span class="chat-time">только что</span></div>
                    <div class="chat-bottom"><span class="chat-last">Напиши сюда что-нибудь...</span></div>
                </div>
            </div>
            <div class="chat-item" onclick="openChat('Анна', 'был(а) недавно')">
                <div class="avatar" style="background-color: #e91e63;">А</div>
                <div class="chat-content">
                    <div class="chat-top"><span class="chat-name">Анна</span><span class="chat-time">14:20</span></div>
                    <div class="chat-bottom"><span class="chat-last">Привет! Как дела?</span></div>
                </div>
            </div>
        </div>
    </div>

    <!-- ЭКРАН ПРОФИЛЯ -->
    <div id="profile-screen" class="profile-screen">
        <div class="profile-header">
            <div class="profile-header-icon">⬚</div>
            <div class="profile-header-icon">⋮</div>
        </div>
        
        <div class="profile-top">
            <div class="profile-avatar" id="avatar-display" onclick="openAccount()">
                🕵️‍♂️
            </div>
            <div class="profile-name" id="name-display">Fox_Fiasco</div>
            <div class="profile-status">🛡️ в сети</div>
        </div>

        <div class="profile-actions">
            <button class="action-btn" onclick="openAccount()">
                <svg viewBox="0 0 24 24"><path d="M12 12c2.21 0 4-1.79 4-4s-1.79-4-4-4-4 1.79-4 4 1.79 4 4 4zm0 2c-2.67 0-8 1.34-8 4v2h16v-2c0-2.66-5.33-4-8-4z"/></svg>
                Выбрать фото
            </button>
            <button class="action-btn" onclick="openAccount()">
                <svg viewBox="0 0 24 24"><path d="M3 17.25V21h3.75L17.81 9.94l-3.75-3.75L3 17.25zM20.71 7.04c.39-.39.39-1.02 0-1.41l-2.34-2.34c-.39-.39-1.02-.39-1.41 0l-1.83 1.83 3.75 3.75 1.83-1.83z"/></svg>
                Изменить
            </button>
        </div>

        <div class="info-card">
            <div class="info-row" onclick="openAccount()">
                <div>
                    <div class="info-value" id="phone-display">+7 (904) 132-62-43</div>
                    <div class="info-label">Телефон</div>
                </div>
                <span style="color: var(--subtext);">✎</span>
            </div>
            <div class="info-row" onclick="openAccount()">
                <div>
                    <div class="info-value" id="username-display">@Fox_Fiasco</div>
                    <div class="info-label">Имя пользователя</div>
                </div>
                <span style="color: var(--subtext);">✎</span>
            </div>
            <div class="info-row" onclick="openAccount()">
                <div>
                    <div class="info-value" id="birthday-display">31 дек. 1877</div>
                    <div class="info-label">День рождения</div>
                </div>
                <span style="color: var(--subtext);">✎</span>
            </div>
        </div>

        <div class="profile-tabs">
            <div class="profile-tab active" id="tab-pubs" onclick="switchProfileTab('pubs')">Публикации</div>
            <div class="profile-tab" id="tab-gifts" onclick="switchProfileTab('gifts')">Подарки</div>
        </div>

        <div id="content-pubs" style="padding: 40px; text-align: center; color: var(--subtext);">
            Нет публикаций
        </div>

        <div id="content-gifts" class="hidden">
            <div style="padding: 16px 16px 0; font-size: 16px; color: var(--gold);">Ваш баланс: <span id="balance-display">⭐ 30 000 000</span></div>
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
            </div>
        </div>
    </div>

    <!-- ЭКРАН АККАУНТА (РЕДАКТИРОВАНИЕ) -->
    <div id="account-screen" class="account-screen">
        <div class="account-header">
            <div class="profile-header-icon" onclick="closeAccount()">←</div>
            <div class="account-header-title">Аккаунт</div>
        </div>

        <!-- Имя и Фамилия -->
        <div class="account-section">
            <div class="account-row">
                <div class="account-label">Ваше имя</div>
                <input type="text" id="edit-name" class="account-input" placeholder="Имя">
            </div>
            <div class="account-row">
                <div class="account-label">Фамилия</div>
                <input type="text" id="edit-surname" class="account-input" placeholder="Фамилия">
            </div>
        </div>

        <!-- О себе -->
        <div class="account-section">
            <div class="account-row">
                <div class="account-label">О себе</div>
                <input type="text" id="edit-bio" class="account-input" placeholder="Напишите немного о себе." maxlength="70">
            </div>
        </div>
        <div class="account-hint">Напишите немного о себе.</div>

        <!-- Информация о вас -->
        <div class="account-section" style="padding: 0;">
            <div style="padding: 15px 16px 5px 16px; color: var(--accent); font-size: 14px; font-weight: 500;"
