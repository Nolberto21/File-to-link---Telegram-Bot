"""Comandos para detener las tareas activas del usuario."""
from pyrogram import filters

from state import _cancel_user_tasks


def register_cancel_command(app):
    @app.on_message(filters.command(["cancel", "cancelar"]))
    async def cancel_cmd(client, message):
        user_id = message.from_user.id
        cancelled = _cancel_user_tasks(user_id)
        if cancelled:
            await message.reply_text(
                f"🛑 Solicité cancelar {cancelled} tarea(s) tuya(s) de descarga/subida.\n"
                "La sincronización `/sync` no se desactiva."
            )
        else:
            await message.reply_text("ℹ️ No tienes descargas ni subidas activas para cancelar.")
