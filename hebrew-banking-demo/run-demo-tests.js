const { bankDemoTurn } = require("./cognigy-code-node.js");

function redactSensitive(text) {
  return String(text).replace(/^(1234|ALICE-4821|BEN-7719|CARLA-6195|DAVID-3084|EMMA-9442)$/i, "[passkey redacted]");
}

function runConversation(name, utterances, channel = "text") {
  const context = {};
  const transcript = [];
  for (const text of utterances) {
    const outputs = [];
    const input = channel === "voice"
      ? { payload: { speech: { alternatives: [{ transcript: text }] }, channel: "voice" } }
      : { text, channel: "webchat" };
    bankDemoTurn({ input, context, actions: { output: (message) => outputs.push(message) } });
    transcript.push({ user: text, bot: outputs });
  }
  console.log(`\n=== ${name} ===`);
  for (const turn of transcript) {
    console.log(`USER: ${redactSensitive(turn.user)}`);
    console.log(`BOT: ${turn.bot.join(" | ").replace(/\n/g, " / ")}`);
  }
  return transcript;
}

runConversation("Demo 1 Basic Balance", ["מה היתרה שלי?", "036255388", "1234"]);
runConversation("Demo 2 Shufersal Search", ["תראה לי עסקאות עם שופרסל", "036255388", "1234"]);
runConversation("Demo 3 Booking Card Search", ["היה לי חיוב מבוקינג?", "200000016", "BEN-7719"]);
runConversation("Demo 4 Checking To Savings", ["תעביר 500 שקל מהעו״ש לחיסכון", "036255388", "1234", "כן"]);
runConversation("Demo 5 Mortgage Payment", ["אני רוצה לשלם 2000 שקל למשכנתא", "200000032", "DAVID-3084", "1", "כן"]);
runConversation("Demo 6 Multi Account", ["מה היתרה שלי?", "200000016", "BEN-7719"]);
runConversation("Demo 7 Joint Accounts", ["מה היתרה שלי?", "200000032", "DAVID-3084"]);
runConversation("Demo 8 Phone Update", ["אני רוצה לעדכן את מספר הטלפון שלי", "036255388", "1234", "0501234567", "כן"]);
runConversation("Demo 9 Credit Limit", ["אני רוצה להגדיל את מסגרת האשראי", "200000016", "BEN-7719", "25000"]);
runConversation("Demo 10 Unsupported", ["אני רוצה לפתוח חשבון חדש", "036255388", "1234"]);
runConversation("Voice Summary", ["תראה לי עסקאות עם שופרסל", "036255388", "1234"], "voice");
