# AlishanEarn2
Alishan Earn Telegram Mini App

<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Alishan Earn</title>
<script src="https://telegram.org/js/telegram-web-app.js"></script>
<style>
*{box-sizing:border-box}
body{
 margin:0;background:#090909;color:#fff;
 font-family:Arial,sans-serif;padding:18px 15px 90px;
}
header{text-align:center;padding:15px}
.logo{font-size:30px;font-weight:900;color:#ffc928}
.sub{color:#999;font-size:13px;margin-top:5px}
.balance{
 background:linear-gradient(135deg,#29200a,#111);
 border:1px solid #bd8c17;border-radius:20px;
 padding:24px;text-align:center;margin:15px 0;
}
.balance small{color:#c9a94d}
.amount{font-size:38px;font-weight:bold;color:#ffd447;margin:12px}
button{
 background:#f5bd25;color:#17120a;border:0;
 border-radius:12px;padding:13px 17px;
 font-weight:bold;font-size:15px;cursor:pointer;
}
button:active{transform:scale(.97)}
.card{
 background:#171717;border:1px solid #333;
 border-radius:16px;padding:17px;margin:12px 0;
}
.card h3{margin:0 0 8px;color:#ffd447}
.muted{color:#aaa;font-size:13px}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.grid .card{margin:0}
.nav{
 position:fixed;bottom:0;left:0;right:0;
 background:#111;border-top:1px solid #333;
 display:flex;justify-content:space-around;padding:12px 2px;
}
.nav button{
 background:transparent;color:#aaa;padding:8px 5px;
 font-size:12px;
}
.nav button.active{color:#ffd447}
.page{display:none}
.page.active{display:block}
.task{display:flex;justify-content:space-between;align-items:center;gap:10px}
.task button{font-size:12px;padding:10px}
#toast{
 position:fixed;top:15px;left:50%;transform:translateX(-50%);
 background:#29200a;border:1px solid #d5a526;
 padding:12px 18px;border-radius:12px;display:none;z-index:5;
}
</style>
</head>
<body>
<div id="toast"></div>

<header>
 <div class="logo">👑 ALISHAN EARN</div>
 <div class="sub">PLAY • EARN • LEVEL UP</div>
</header>

<section id="home" class="page active">
 <div class="balance">
  <small>ТВОЙ БАЛАНС</small>
  <div class="amount">🪙 <span id="coins">0</span></div>
  <div class="muted">Alishan Coins</div>
 </div>

 <div class="grid">
  <div class="card">
   <h3>🎁 Бонус дня</h3>
   <p class="muted">Получай монеты каждый день</p>
   <button onclick="dailyBonus()">Забрать +50</button>
  </div>
  <div class="card">
   <h3>🎮 Кликер</h3>
   <p class="muted">Нажимай и зарабатывай</p>
   <button onclick="clickGame()">+10 монет</button>
  </div>
 </div>

 <div class="card">
  <h3>⚡ Твой уровень</h3>
  <div id="level">Новичок — уровень 1</div>
  <p class="muted">Зарабатывай монеты, чтобы повышать уровень.</p>
 </div>
</section>

<section id="tasks" class="page">
 <h2>📋 Задания</h2>
 <div class="card task">
  <div><h3>🎮 Игровой кликер</h3><div class="muted">Нажми кнопку и получи монеты</div></div>
  <button onclick="clickGame()">Играть</button>
 </div>
 <div class="card task">
  <div><h3>🎁 Ежедневный бонус</h3><div class="muted">Забери награду дня</div></div>
  <button onclick="dailyBonus()">Забрать</button>
 </div>
 <div class="card">
  <h3>🚧 Скоро появятся новые задания</h3>
  <p class="muted">Подписки, игровые испытания и другие активности.</p>
 </div>
</section>

<section id="friends" class="page">
 <h2>👥 Друзья</h2>
 <div class="card">
  <h3>Приглашай друзей!</h3>
  <p class="muted">В будущей версии за приглашения можно будет получать бонусы.</p>
  <button onclick="shareLink()">📨 Поделиться ссылкой</button>
  <p class="muted" id="reftext">Реферальная ссылка появится при запуске через Telegram.</p>
 </div>
</section>

<section id="leaders" class="page">
 <h2>🏆 Рейтинг</h2>
 <div class="card">
  <h3>🥇 1. Alishan</h3>
  <p class="muted">Демонстрационный рейтинг</p>
 </div>
 <div class="card">
  <h3>🥈 2. Player 2</h3>
  <p class="muted">Демонстрационный игрок</p>
 </div>
 <div class="card">
  <h3>🥉 3. Player 3</h3>
  <p class="muted">Демонстрационный игрок</p>
 </div>
 <p class="muted">Настоящий рейтинг появится после подключения сервера.</p>
</section>

<section id="profile" class="page">
 <h2>👤 Профиль</h2>
 <div class="card">
  <h3 id="username">Игрок</h3>
  <p class="muted">Проект Alishan Earn</p>
  <p>Баланс: 🪙 <b id="profilecoins">0</b></p>
  <p id="profilelevel">Уровень: 1</p>
 </div>
 <div class="card">
  <h3>ℹ️ О проекте</h3>
  <p class="muted">Alishan Earn — игровая система виртуальных монет.</p>
 </div>
</section>

<nav class="nav">
 <button class="active" onclick="showPage('home',this)">🏠<br>Главная</button>
 <button onclick="showPage('tasks',this)">📋<br>Задания</button>
 <button onclick="showPage('friends',this)">👥<br>Друзья</button>
 <button onclick="showPage('leaders',this)">🏆<br>Топ</button>
 <button onclick="showPage('profile',this)">👤<br>Профиль</button>
</nav>

<script>
const tg=window.Telegram?.WebApp;
if(tg){tg.ready();tg.expand();}

let coins=Number(localStorage.getItem("ae_coins")||0);
let lastBonus=localStorage.getItem("ae_bonus")||"";

function save(){
 localStorage.setItem("ae_coins",coins);
 update();
}
function update(){
 document.getElementById("coins").textContent=coins;
 document.getElementById("profilecoins").textContent=coins;
 let level=Math.floor(coins/500)+1;
 document.getElementById("level").textContent=
  "Уровень "+level+" — "+(level===1?"Новичок":"Игрок");
 document.getElementById("profilelevel").textContent="Уровень: "+level;
}
function toast(message){
 let el=document.getElementById("toast");
 el.textContent=message;el.style.display="block";
 setTimeout(()=>el.style.display="none",2000);
}
function clickGame(){
 coins+=10;save();toast("+10 виртуальных монет!");
}
function dailyBonus(){
 let today=new Date().toDateString();
 if(lastBonus===today){toast("Бонус уже получен сегодня!");return;}
 coins+=50;lastBonus=today;
 localStorage.setItem("ae_bonus",today);
 save();toast("Ты получил +50 монет!");
}
function showPage(id,btn){
 document.querySelectorAll(".page").forEach(p=>p.classList.remove("active"));
 document.getElementById(id).classList.add("active");
 document.querySelectorAll(".nav button").forEach(b=>b.classList.remove("active"));
 btn.classList.add("active");
}
function shareLink(){
 let user=tg?.initDataUnsafe?.user;
 let bot="AlishanEarnBot";
 let link="https://t.me/"+bot+"?start="+(user?.id||"demo");
 if(navigator.clipboard){
  navigator.clipboard.writeText(link).then(()=>toast("Ссылка скопирована!"))
  .catch(()=>toast(link));
 }else{toast("Открой проект через Telegram для ссылки");}
}
let user=tg?.initDataUnsafe?.user;
if(user){
 document.getElementById("username").textContent=
 user.first_name||"Игрок";
}
update();
</script>
</body>
</html>
