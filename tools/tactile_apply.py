import io, os

BASE = r"D:\Horizon\src"

def rw(path, pairs):
    full = os.path.join(BASE, path)
    with io.open(full, "r", encoding="utf-8") as f:
        t = f.read()
    for old, new in pairs:
        if old in t:
            t = t.replace(old, new, 1)
        else:
            print("MISS:", path, "|", old[:70].replace("\n", "\\n"))
    with io.open(full, "w", encoding="utf-8", newline="") as f:
        f.write(t)
    print("edited:", path)

# ---------- A) 全局按压/涟漪 ----------
p = os.path.join(BASE, "theme", "m3.css")
with io.open(p, "r", encoding="utf-8") as f:
    css = f.read()
if "hz-ripple" not in css:
    css += """

/* 即时物理反馈：按压缩放 + 触点涟漪 */
.tap, .tap-soft, .ripple {
  -webkit-tap-highlight-color: transparent;
  touch-action: manipulation;
}
.tap {
  transition: transform .12s cubic-bezier(.2, .8, .25, 1), filter .12s ease;
  will-change: transform;
}
.tap:active { transform: scale(.955); filter: brightness(.94); }

.tap-soft {
  transition: transform .14s cubic-bezier(.2, .8, .25, 1), background-color .14s ease;
}
.tap-soft:active { transform: scale(.988); }

.ripple { position: relative; overflow: hidden; }
.ripple::after {
  content: '';
  position: absolute;
  left: 50%;
  top: 50%;
  width: 14px;
  height: 14px;
  margin: -7px 0 0 -7px;
  border-radius: 50%;
  background: radial-gradient(circle, rgba(255, 255, 255, .34), rgba(255, 255, 255, 0) 70%);
  opacity: 0;
  transform: scale(0);
  pointer-events: none;
}
.ripple:active::after { animation: hz-ripple .45s ease-out; }
@keyframes hz-ripple {
  0% { opacity: .55; transform: scale(0); }
  100% { opacity: 0; transform: scale(16); }
}

/* 气泡按下去有轻微“压陷” */
.bubble:active { transform: scale(.985); transition: transform .1s ease; }

@media (prefers-reduced-motion: reduce) {
  .tap:active, .tap-soft:active, .bubble:active { transform: none; }
  .ripple:active::after { animation: none; }
}
"""
    with io.open(p, "w", encoding="utf-8", newline="") as f:
        f.write(css)
    print("m3.css tactile")

# ---------- B) TabsPage ----------
rw("views/TabsPage.vue", [
    ("import { IonTabs, IonTabBar, IonTabButton, IonIcon, IonLabel, useIonRouter } from '@ionic/vue';",
     "import { IonTabs, IonTabBar, IonTabButton, IonIcon, IonLabel, useIonRouter } from '@ionic/vue';\nimport { impact, tap } from '@/lib/tactile';"),
    ('<ion-tab-button tab="chats" href="/tabs/chats">', '<ion-tab-button tab="chats" href="/tabs/chats" class="tap-soft">'),
    ('<ion-tab-button tab="friends" href="/tabs/friends">', '<ion-tab-button tab="friends" href="/tabs/friends" class="tap-soft">'),
    ('<ion-tab-button tab="me" href="/tabs/me">', '<ion-tab-button tab="me" href="/tabs/me" class="tap-soft">'),
])

# ---------- C) ChatPage ----------
rw("views/ChatPage.vue", [
    ("import { friendlySendError } from '@/lib/errors';",
     "import { friendlySendError } from '@/lib/errors';\nimport { impact, longPress, success, tap } from '@/lib/tactile';"),
    ("async function send(): Promise<void> {", "async function send(): Promise<void> {\n  void impact('light');"),
    ("async function toggleRecord(): Promise<void> {", "async function toggleRecord(): Promise<void> {\n  void impact('medium');"),
    ("    navigator.vibrate?.(12);", "    void longPress();"),
    ('<button class="cbtn" :class="{ open: drawerOpen }" type="button" aria-label="更多功能" @click="drawerOpen = !drawerOpen">',
     '<button class="cbtn tap" :class="{ open: drawerOpen }" type="button" aria-label="更多功能" @click="drawerOpen = !drawerOpen">'),
    ('<button\n          class="cbtn"\n          :class="{ rec: recording }"',
     '<button\n          class="cbtn tap"\n          :class="{ rec: recording }"'),
    ('<ion-button class="send" :class="{ active: (text ?? \'\').trim().length > 0 }"',
     '<ion-button class="send tap" :class="{ active: (text ?? \'\').trim().length > 0 }"'),
])

# ---------- D) ChatsPage ----------
rw("views/ChatsPage.vue", [
    ("import { friendlyRpcError } from '@/lib/errors';",
     "import { friendlyRpcError } from '@/lib/errors';\nimport { impact, success, tap } from '@/lib/tactile';"),
    ('<ion-item v-for="c in sortedChats" :key="c.id" button :detail="false" lines="none" class="row" @click="openChat(c.id)">',
     '<ion-item v-for="c in sortedChats" :key="c.id" button :detail="false" lines="none" class="row tap-soft" @click="openChat(c.id)">'),
    ("function openChat(id: string): void {", "function openChat(id: string): void {\n  void tap();"),
    ("function openPlus(ev: Event): void {", "function openPlus(ev: Event): void {\n  void impact('light');"),
])

# ---------- E) MePage ----------
rw("views/MePage.vue", [
    ("import { db } from '@/lib/supabase';",
     "import { db } from '@/lib/supabase';\nimport { impact, success, tap, warn } from '@/lib/tactile';"),
    ('<div class="acts">', '<div class="acts">'),
    ('.acts button {', '.acts button.tap-soft {'),
    ("async function onToggle(ev: CustomEvent): Promise<void> {", "async function onToggle(ev: CustomEvent): Promise<void> {\n  void tap();"),
    ("async function onToggleIdSearch(ev: CustomEvent): Promise<void> {", "async function onToggleIdSearch(ev: CustomEvent): Promise<void> {\n  void tap();"),
    ("  session.username = name;\n  void showToast('用户名已更新');", "  session.username = name;\n  void success();\n  void showToast('用户名已更新');"),
])
