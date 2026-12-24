from browser import document, html, window  # type: ignore
box = document['chatBox']
to_user = document['toUser']
msg_input = document['msgInput']
messages = document['chatMessages']
error_el = document['chatError']
emoji_panel = document['emojiPanel']

EMOJIS = [
    '😃','😀','😄','😁','😆','🥹','😂','🤣',
    '😊','😇','🙂','😉','😍','🥰','😘','😚',
    '😎','🤩','🥳','😏','😒','😢','😭','😡',
    '😓','🤗','🙌','👍','👎','👏','🙏','💪',
    '🔥','❤️','💔','🎉','♟️','👑','🏆','🎯',
    '✅','❌','⭐','💯','👀','😮','🤝','😅',
]


def add_emoji_button(emoji):
    span = html.SPAN(emoji)

    def pick(ev):
        msg_input.value += emoji
        msg_input.focus()

    span.bind('click', pick)
    emoji_panel <= span


for emoji in EMOJIS:
    add_emoji_button(emoji)


def toggle_emoji(ev):
    ev.stopPropagation()
    emoji_panel.classList.toggle('open')


def close_emoji_outside(ev):
    if not ev.target.closest('#emojiPanel'):
        emoji_panel.classList.remove('open')


def toggle_chat(ev):
    box.classList.toggle('collapsed')


def close_chat(ev):
    ev.stopPropagation()
    box.classList.add('closed')


def add_msg(text, cls, who=None):
    empty = document.select_one('#chatEmpty')
    if empty:
        empty.remove()

    bubble = html.DIV(Class='msg ' + cls)
    if who:
        name = html.SMALL()
        name.textContent = who
        bubble <= name
    bubble <= document.createTextNode(text)
    messages <= bubble

    time_el = html.DIV(Class='msg-time ' + cls)
    time_el.textContent = window.Date.new().toLocaleTimeString(
        [], {'hour': 'numeric', 'minute': '2-digit', 'hour12': True})
    messages <= time_el
    messages.scrollTop = messages.scrollHeight


def send(ev=None):
    to = to_user.value.strip()
    text = msg_input.value.strip()
    if not to:
        error_el.style.display = 'block'
        to_user.focus()
        return
    error_el.style.display = 'none'
    if not text:
        return
    add_msg(text, 'me')
    msg_input.value = ''


def on_key(ev):
    if ev.key == 'Enter':
        send()


document['emojiBtn'].bind('click', toggle_emoji)
document.bind('click', close_emoji_outside)
document['chatHeader'].bind('click', toggle_chat)
document['chatClose'].bind('click', close_chat)
document['sendBtn'].bind('click', send)
msg_input.bind('keydown', on_key)