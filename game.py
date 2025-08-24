<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>Кликер Telegram</title>
<style>
  body { text-align: center; font-family: Arial; margin-top: 50px; background: #f0f0f0; }
  button { font-size: 24px; padding: 20px 40px; margin: 20px; cursor: pointer; }
  #balance { font-size: 28px; margin: 20px; color: #333; }
</style>
</head>
<body>
<h1>💰 Кликер Telegram 💰</h1>
<p id="balance">Баланс: 0 монет</p>
<button id="clickBtn">Нажми меня!</button>
<button id="saveBtn">💾 Сохранить прогресс</button>

<script>
let balance = 0;

// Элемент баланса
const balanceEl = document.getElementById("balance");
const clickBtn = document.getElementById("clickBtn");
const saveBtn = document.getElementById("saveBtn");

// Клик по кнопке
clickBtn.onclick = () => {
    balance++;
    balanceEl.innerText = "Баланс: " + balance + " монет";

    // Отправка данных обратно в бота через Telegram WebApp API
    if(window.Telegram && window.Telegram.WebApp) {
        window.Telegram.WebApp.sendData(JSON.stringify({balance: balance}));
    }
};

// Кнопка сохранить прогресс (можно расширить под сервер)
saveBtn.onclick = () => {
    alert("Прогресс сохранён: " + balance + " монет");
    if(window.Telegram && window.Telegram.WebApp) {
        window.Telegram.WebApp.sendData(JSON.stringify({balance: balance, action: "save"}));
    }
};
</script>
</body>
</html>