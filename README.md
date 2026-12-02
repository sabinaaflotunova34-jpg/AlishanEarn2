<!doctype html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no">
<meta name="theme-color" content="#090909">
<title>Alishan Earn</title>
<style>
:root{--bg:#090909;--panel:#151515;--panel2:#1d190f;--gold:#f4ca68;--gold2:#b88a32;--muted:#a99d83;--line:#49391d;--white:#fff8e8}
*{box-sizing:border-box}body{margin:0;background:radial-gradient(ellipse at top,#241b0b 0,#090909 42%);color:var(--white);font-family:Inter,system-ui,Arial,sans-serif;padding-bottom:92px}
.wrap{max-width:560px;margin:auto;padding:16px 15px 24px}.top{display:flex;align-items:center;justify-content:space-between;margin:5px 0 18px}
.brand{display:flex;align-items:center;gap:10px}.crown{width:46px;height:46px;border-radius:15px;display:grid;place-items:center;background:linear-gradient(145deg,#49330e,#171208);border:1px solid #806027;font-size:25px;box-shadow:0 0 24px #b88a3222}
.brand b{display:block;letter-spacing:1.4px;color:var(--gold);font-size:17px}.brand small{color:#a88d55;letter-spacing:2px;font-size:9px}
.online{font-size:10px;color:#9be1a5;border:1px solid #285333;background:#102015;border-radius:30px;padding:7px 10px}
.balance{border:1px solid #85652c;border-radius:22px;padding:18px;background:linear-gradient(135deg,#30220b,#17130c 65%,#241b0c);box-shadow:0 12px 35px #0008;position:relative;overflow:hidden}
.balance:after{content:"✦";position:absolute;right:19px;top:9px;font-size:55px;color:#f4ca681c}
.eyebrow{color:#c7ad70;font-size:10px;letter-spacing:1.7px;font-weight:800}.amount{font-size:34px;font-weight:900;color:#ffdc83;margin:7px 0}.sub{font-size:11px;color:#b7a783}
.section-title{font-size:17px;margin:22px 0 11px;color:#f4d88f}
.hero{margin-top:16px;padding:18px;border:1px solid #6e5224;border-radius:23px;background:linear-gradient(145deg,#211909,#111);text-align:center;position:relative;overflow:hidden}
.pill{display:inline-block;border:1px solid #80612a;color:#f6d987;background:#32240d;border-radius:30px;padding:6px 10px;font-size:9px;font-weight:800;letter-spacing:1px}
.hero h2{font-size:22px;color:#f7d982;margin:12px 0 4px}.chest-art{font-size:64px;filter:drop-shadow(0 8px 14px #d49a2c44);margin:10px}
.muted{color:var(--muted);font-size:12px;line-height:1.5}
.btn{border:0;border-radius:14px;padding:13px 16px;font-weight:900;letter-spacing:.3px;background:linear-gradient(135deg,#ffe39a,#c18b2d);color:#211605;width:100%;font-size:13px;box-shadow:0 6px 18px #c18b2d25;cursor:pointer}
.btn.secondary{background:#211b10;color:#f3d58a;border:1px solid #725522;box-shadow:none}.btn:disabled{opacity:.45;cursor:not-allowed}
.grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}.tile,.card{background:linear-gradient(145deg,#1c1c1c,#111);border:1px solid #39301e;border-radius:17px;padding:14px}
.tile{cursor:pointer;min-height:98px}.tile .ico{font-size:25px}.tile b{display:block;margin:6px 0 3px;font-size:13px}.tile small{color:var(--muted);font-size:10px}
.card{margin:10px 0}.row{display:flex;justify-content:space-between;align-items:center;gap:10px}.price{color:#f5d37b;font-weight:900}
.case{background:linear-gradient(145deg,#211a0e,#121212);border:1px solid #57431f;border-radius:19px;padding:15px;margin:11px 0}
.casehead{display:flex;align-items:center;gap:12px}.caseico{font-size:42px}.case h3{margin:0 0 4px;color:#f6d989}.case p{margin:0;color:var(--muted);font-size:11px}
.rewardlist{display:flex;flex-wrap:wrap;gap:7px;margin:12px 0}.reward{border:1px solid #49391d;border-radius:10px;padding:7px 9px;background:#100f0c;font-size:11px}
.nav{position:fixed;z-index:5;bottom:0;left:0;right:0;padding:9px max(8px,env(safe-area-inset-right)) calc(9px + env(safe-area-inset-bottom));background:#0b0b0bf2;border-top:1px solid #4b3a1d;backdrop-filter:blur(14px)}
.navinner{max-width:560px;margin:auto;display:grid;grid-template-columns:repeat(5,1fr);gap:3px}
.nav button{background:transparent;border:0;color:#9f9787;border-radius:12px;padding:7px 1px;font-size:10px;cursor:pointer}
.nav button span{display:block;font-size:20px;margin-bottom:3px}.nav button.active{background:#33260f;color:#ffdc83}
.page{display:none}.page.active{display:block}.notice{border:1px solid #5d4a27;background:#211b10;color:#d9c28c;padding:11px;border-radius:13px;font-size:11px;line-height:1.45;margin:12px 0}
input{width:100%;background:#0d0d0d;border:1px solid #514020;border-radius:12px;padding:12px;color:white;margin:8px 0}
.item{display:flex;align-items:center;justify-content:space-between;gap:8px;padding:11px 0;border-bottom:1px solid #302818}.item:last-child{border:0}
.smallbtn{background:#30240f;color:#f6d889;border:1px solid #745722;border-radius:10px;padding:8px 10px;font-weight:800}
.toast{position:fixed;top:14px;left:50%;transform:translateX(-50%);background:#28200f;border:1px solid #8c6b2d;color:#ffe29a;padding:10px 14px;border-radius:12px;z-index:10;display:none;font-size:12px;max-width:90%;text-align:center}
</style>
</head>
<body>
<div class="toast" id="toast"></div>
<main class="wrap">
<header class="top"><div class="brand"><div class="crown">👑</div><div><b>ALISHAN EARN</b><small>PREMIUM REWARDS</small></div></div><div class="online">● ONLINE</div></header>
<div class="balance"><div class="eyebrow">ТВОЙ БАЛАНС</div><div class="amount"><span id="coins">842</span> 🪙</div><div class="sub"><span id="stars">0</span> ⭐ игровых звёзд · виртуальная валюта</div></div>

<section class="page active" id="home">
<div class="hero"><span class="pill">WELCOME TO ALISHAN EARN</span><div class="chest-art">🎁</div><h2>Твои награды ждут!</h2><div class="muted">Играй, выполняй задания и собирай коллекционные подарки.</div><button class="btn" style="margin-top:15px" onclick="showPage('cases')">СМОТРЕТЬ КЕЙСЫ</button></div>
<h3 class="section-title">Быстрый доступ</h3>
<div class="grid">
<div class="tile" onclick="showPage('tasks')"><div class="ico">📋</div><b>Задания</b><small>Получи Coins</small></div>
<div class="tile" onclick="showPage('games')"><div class="ico">🎮</div><b>Мини-игры</b><small>Викторины и загадки</small></div>
<div class="tile" onclick="showPage('invite')"><div class="ico">👥</div><b>Пригласить</b><small>Зови друзей</small></div>
<div class="tile" onclick="showPage('shop')"><div class="ico">🛍️</div><b>Магазин</b><small>Коллекция и предметы</small></div>
<div class="tile" onclick="showPage('vip')"><div class="ico">💎</div><b>VIP</b><small>Особый раздел</small></div>
<div class="tile" onclick="showPage('stats')"><div class="ico">📊</div><b>Статистика</b><small>Твои достижения</small></div>
</div></section>

<section class="page" id="games"><h2 class="section-title">🎮 Мини-игры</h2><div class="card"><div class="item"><b>🌍 Угадай страну</b><span class="price">Скоро</span></div><div class="item"><b>🧠 Викторина</b><span class="price">Скоро</span></div><div class="item"><b>💡 Загадки</b><span class="price">Скоро</span></div><div class="item"><b>🔢 Математика</b><span class="price">Скоро</span></div></div><div class="notice">Игры и автоматическая выдача наград подключаются через сервер бота.</div></section>

<section class="page" id="cases"><h2 class="section-title">🎁 Кейсы</h2>
<div class="case"><div class="casehead"><div class="caseico">🧰</div><div><h3>Бомжик</h3><p>Обычный сундук: фиксированная награда 15 Coins.</p></div><div class="price">10 🪙</div></div><div class="rewardlist"><span class="reward">🪙 15 Coins гарантированно</span><span class="reward">🎁 Без случайных ставок</span></div><button class="btn secondary" onclick="buyBasic()">ОТКРЫТЬ ЗА 10 COINS</button><div class="muted" style="margin-top:8px">В этой версии сундук выдаёт фиксированную награду, чтобы не было случайной игры на баланс.</div></div>
<div class="case"><div class="casehead"><div class="caseico">🎁</div><div><h3>Дружеский</h3><p>Бесплатный сундук за 3 приглашённых друга.</p></div><div class="price">FREE</div></div><div class="rewardlist"><span class="reward">10–500 🪙</span><span class="reward">🧸 Мишка</span><span class="reward">❤️ Сердечко</span><span class="reward">🌹 Роза</span><span class="reward">🎂 Тортик</span></div><button class="btn" onclick="showPage('invite')">ПОЛУЧИТЬ ДРУЖЕСКИЙ</button><div class="muted" style="margin-top:8px">Повторное получение — через 24 часа. Награды в этой версии демонстрационные.</div></div>
</section>

<section class="page" id="invite"><h2 class="section-title">👥 Приглашения</h2><div class="card"><h3 style="color:var(--gold)">Дружеский сундук</h3><p class="muted">Пригласи 3 друзей по своей ссылке. Когда они действительно запустят бота, сервер сможет засчитать приглашения.</p><div class="amount" style="font-size:26px">0 / 3</div><button class="btn secondary" onclick="toast('Ссылка появится после подключения Telegram-бота и сервера.')">МОЯ ССЫЛКА</button><div class="notice">Пока сервер не подключён, приглашения и получение сундука не проверяются.</div></div></section>

<section class="page" id="tasks"><h2 class="section-title">📋 Задания</h2><div class="card"><div class="item"><div><b>Добавь @AlishanEarn в имя</b><div class="muted">Награда: 100 Coins · один раз</div></div><span>⏳</span></div><div class="item"><div><b>Добавь @AlishanEarn в описание</b><div class="muted">Награда: 100 Coins · один раз</div></div><span>⏳</span></div><div class="notice">Задания будут проверяться администратором после подключения backend. Автоматической проверки сейчас нет.</div></div></section>

<section class="page" id="shop"><h2 class="section-title">🛍️ Магазин и инвентарь</h2><div class="card"><h3 style="color:var(--gold)">Коллекционные подарки</h3><div id="inventory"><div class="muted">Пока подарков нет. Они появятся после получения из сундуков.</div></div></div><div class="card"><h3 style="color:var(--gold)">Продажа подарков</h3><div class="muted">Игровые звёзды — отдельная валюта, не Telegram Stars.</div><div class="item"><b>🌹 Роза</b><b>150 ⭐</b></div><div class="item"><b>🎂 Тортик</b><b>200 ⭐</b></div><div class="item"><b>🧸 Мишка</b><b>100 ⭐</b></div><div class="item"><b>❤️ Сердечко</b><b>75 ⭐</b></div></div></section>

<section class="page" id="vip"><h2 class="section-title">💎 VIP</h2><div class="card"><div style="font-size:42px">👑</div><h3 style="color:var(--gold)">VIP Alishan</h3><p class="muted">Особый статус и дополнительные возможности. Раздел будет активирован позже.</p></div></section>
<section class="page" id="stats"><h2 class="section-title">📊 Статистика</h2><div class="card"><div class="item"><span>Текущий баланс</span><b id="statcoins">842 🪙</b></div><div class="item"><span>Игровые звёзды</span><b id="statstars">0 ⭐</b></div><div class="item"><span>Коллекция</span><b id="statitems">0 подарков</b></div></div></section>
<section class="page" id="leaders"><h2 class="section-title">🏆 Лидеры</h2><div class="card"><p class="muted">Таблица лидеров появится после подключения общей базы данных. Сейчас нельзя достоверно показать балансы других игроков.</p></div></section>
<section class="page" id="profile"><h2 class="section-title">👤 Профиль</h2><div class="card" style="text-align:center"><div style="font-size:48px">👤</div><h3 style="color:var(--gold)">Игрок Alishan</h3><div class="muted">Профиль демонстрационный</div><p class="price" id="profilebalance">842 Coins</p></div></section>
</main>
<nav class="nav"><div class="navinner">
<button class="active" data-page="home" onclick="showPage('home')"><span>🏠</span>Главная</button>
<button data-page="games" onclick="showPage('games')"><span>🎮</span>Игры</button>
<button data-page="cases" onclick="showPage('cases')"><span>🎁</span>Кейсы</button>
<button data-page="leaders" onclick="showPage('leaders')"><span>🏆</span>Лидеры</button>
<button data-page="profile" onclick="showPage('profile')"><span>👤</span>Профиль</button>
</div></nav>
<script>
const $=id=>document.getElementById(id);
let coins=Number(localStorage.getItem('ae_demo_coins')||842);
let stars=Number(localStorage.getItem('ae_demo_stars')||0);
let inventory=JSON.parse(localStorage.getItem('ae_demo_inventory')||'[]');
function save(){localStorage.setItem('ae_demo_coins',coins);localStorage.setItem('ae_demo_stars',stars);localStorage.setItem('ae_demo_inventory',JSON.stringify(inventory));render()}
function render(){$('coins').textContent=coins.toLocaleString('ru-RU');$('stars').textContent=stars;$('statcoins').textContent=coins+' 🪙';$('statstars').textContent=stars+' ⭐';$('statitems').textContent=inventory.length+' подарков';$('profilebalance').textContent=coins+' Coins';$('inventory').innerHTML=inventory.length?inventory.map((x,i)=>`<div class="item"><b>${x.icon} ${x.name}</b><button class="smallbtn" onclick="sell(${i})">Продать · ${x.value} ⭐</button></div>`).join(''):'<div class="muted">Пока подарков нет.</div>'}
function toast(msg){let t=$('toast');t.textContent=msg;t.style.display='block';clearTimeout(window._toastTimer);window._toastTimer=setTimeout(()=>t.style.display='none',2600)}
function showPage(name){document.querySelectorAll('.page').forEach(p=>p.classList.remove('active'));$(name).classList.add('active');document.querySelectorAll('.nav button').forEach(b=>b.classList.toggle('active',b.dataset.page===name));window.scrollTo(0,0)}
function buyBasic(){if(coins<10){toast('Недостаточно Coins.');return}coins-=10;coins+=15;save();toast('Получено 15 Coins! Награда фиксированная, без случайного розыгрыша.')}
function sell(i){let item=inventory[i];stars+=item.value;inventory.splice(i,1);save();toast('Подарок продан за '+item.value+' игровых ⭐')}
render();
</script>
</body></html>
