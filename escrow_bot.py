import os
import uuid
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

# ✅ SAFE: Token from Environment Variable
TOKEN = 8545294574:AAGygZP6kkJG-4tg-qu-hgRgUYmM49XKNWE("BOT_TOKEN")

# ✅ Your Admin ID (as requested)
ADMIN_ID = -7247645931

UPI_ID = "ryzenxheree@ptyes"

deals = {}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🔐 Escrow Bot Active\n\n"
        "/newdeal amount @seller\n"
        "/status deal_id\n"
        "/release deal_id"
    )

async def newdeal(update: Update, context: ContextTypes.DEFAULT_TYPE):
    buyer = update.effective_user.username

    if not buyer:
        await update.message.reply_text("❌ Username set koro first.")
        return

    try:
        amount = context.args[0]
        seller = context.args[1]
    except:
        await update.message.reply_text("❌ Usage: /newdeal amount @seller")
        return

    deal_id = str(uuid.uuid4())[:8]

    deals[deal_id] = {
        "buyer": buyer,
        "seller": seller,
        "amount": amount,
        "paid": False,
        "released": False
    }

    await update.message.reply_text(
        f"✅ Deal Created\n\n"
        f"🆔 Deal ID: {deal_id}\n"
        f"💰 Amount: ₹{amount}\n"
        f"👤 Seller: {seller}\n\n"
        f"📲 Pay via UPI:\n{UPI_ID}\n\n"
        f"📸 Send payment screenshot to Admin"
    )

async def confirm(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != ADMIN_ID:
        return

    deal_id = context.args[0]

    if deal_id not in deals:
        await update.message.reply_text("❌ Invalid Deal ID")
        return

    deals[deal_id]["paid"] = True
    await update.message.reply_text(f"✅ Payment confirmed for Deal {deal_id}")

async def release(update: Update, context: ContextTypes.DEFAULT_TYPE):
    deal_id = context.args[0]

    if deal_id not in deals:
        await update.message.reply_text("❌ Invalid Deal ID")
        return

    deals[deal_id]["released"] = True
    await update.message.reply_text(
        f"🔓 Buyer requested release for Deal {deal_id}\n"
        f"⏳ Admin will send payment."
    )

async def send(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != ADMIN_ID:
        return

    deal_id = context.args[0]

    if deal_id not in deals:
        await update.message.reply_text("❌ Invalid Deal ID")
        return

    await update.message.reply_text(f"💸 Payment sent for Deal {deal_id}")

async def status(update: Update, context: ContextTypes.DEFAULT_TYPE):
    deal_id = context.args[0]

    if deal_id in deals:
        await update.message.reply_text(str(deals[deal_id]))
    else:
        await update.message.reply_text("❌ Deal not found")

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("newdeal", newdeal))
app.add_handler(CommandHandler("confirm", confirm))
app.add_handler(CommandHandler("release", release))
app.add_handler(CommandHandler("send", send))
app.add_handler(CommandHandler("status", status))

app.run_polling()
