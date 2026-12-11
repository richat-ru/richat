// Node.js 18+, зависимостей нет
const r = await fetch("https://cabinet.richat.ru/api/v1/chat/completions", {
  method: "POST",
  headers: { "Authorization": `Bearer ${process.env.RICHAT_API_KEY}`, "Content-Type": "application/json" },
  body: JSON.stringify({ model: "anthropic/claude-haiku-5.5", messages: [{ role: "user", content: "Привет" }] }),
});
console.log((await r.json()).choices[0].message.content);
